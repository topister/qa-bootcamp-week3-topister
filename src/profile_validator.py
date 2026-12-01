# Three test users, matching the TypeScript file.
user_with_notifications = {
    "id": 1,
    "username": "alice",
    "settings": {"notifications": True},
}

user_without_settings = {
    "id": 2,
    "username": "bob",
}

user_without_notifications = {
    "id": 3,
    "username": "charlie",
    "settings": {},
}


def is_notified(user):
    # .get("settings", {}) gives an empty dict if settings is missing,
    # so the next .get cannot crash.
    settings = user.get("settings", {})
    # Gives False if notifications is missing.
    return settings.get("notifications", False)


print(is_notified(user_with_notifications))
print(is_notified(user_without_settings))
print(is_notified(user_without_notifications))