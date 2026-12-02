def is_notified(user):
    settings = user.get("settings")
    if settings is None:
        return False
    return settings.get("notifications", False)


profile = {"username": "amina", "settings": {"notifications": True}}
print(is_notified(profile))
