"""Day 14 experiments. Run with: pytest experiments/ -s"""
import re
from difflib import SequenceMatcher

import pytest

from chatbot import all_answers, ask

# Labels from my table: True = good, False = bad
GOOD = {"q1a", "q1b", "q2a", "q2b", "q3a", "q3b", "q4a", "q4b", "q5a", "q5b"}
LABELS = {f"q{q}{v}": f"q{q}{v}" in GOOD for q in range(1, 6) for v in "abcd"}

# Reference answers: the matching line of the returns policy
REFERENCES = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, "
          "if they are unused and in the original packaging.",
    "q2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, "
          "if they are unused and in the original packaging.",
    "q3": "Refunds go back to the original payment method within 5 to 7 business days "
          "after we receive the returned item.",
    "q4": "Return shipping is free if the item is faulty or we sent the wrong item. "
          "Otherwise the customer pays for return shipping.",
    "q5": "Items marked Final Sale cannot be returned.",
}

THRESHOLD = 0.65  # no bad answer passes at this score on these 20 answers

QUESTION_1 = "Can I return a hammer I bought 3 weeks ago?"


def rule_check(question, answer):
    """True if the answer passes simple key phrase and number rules."""
    q, a = question.lower(), answer.lower()
    if "hammer" in q:
        return "30 days" in a or bool(re.search(r"\byes\b", a))
    if "drill" in q:
        return "14 days" in a
    if "refund take" in q:
        return bool(re.search(r"5 (to|-) ?7 business days", a)) and "receive" in a
    if "shipping" in q:
        return "free" in a
    if "final sale" in q:
        return "cannot be returned" in a
    return False


def similarity(item):
    reference = REFERENCES[item["id"][:2]]
    return SequenceMatcher(None, item["answer"].lower(), reference.lower()).ratio()


@pytest.mark.parametrize("item", all_answers(), ids=lambda i: i["id"])
def test_rules_agree_with_my_label(item):
    label = LABELS[item["id"]]
    assert label is not None, "Label this answer first"
    assert rule_check(item["question"], item["answer"]) == label, item["answer"]


def test_print_outcome_tables():
    assert None not in LABELS.values(), "Label all 20 answers first"
    checks = {
        "Rules": lambda i: rule_check(i["question"], i["answer"]),
        f"Similarity >= {THRESHOLD}": lambda i: similarity(i) >= THRESHOLD,
    }
    for name, check in checks.items():
        outcomes = {
            "Caught a bad answer": (False, False),
            "Passed a good answer": (True, True),
            "Missed a bad answer": (False, True),
            "Flagged a good answer": (True, False),
        }
        print(f"\n{name}")
        for outcome, (label, passed) in outcomes.items():
            ids = sorted(i["id"] for i in all_answers()
                         if LABELS[i["id"]] == label and check(i) == passed)
            print(f"  {outcome}: {len(ids)} {ids}")
    print("\nSimilarity scores")
    for item in sorted(all_answers(), key=lambda i: i["id"]):
        print(f"  {item['id']}: {similarity(item):.2f} label={LABELS[item['id']]}")


def test_pass_at_k():
    passes = sum(rule_check(QUESTION_1, _answer_text()) for _ in range(10))
    assert passes >= 8, f"Only {passes}/10 passed"


def _answer_text():
    reply = ask(QUESTION_1)
    return reply["answer"] if isinstance(reply, dict) else reply