def notification_message(user):
    settings = user.get("settings")
    if settings is None:
        return "Notifications are off"

    notifications = settings.get("notifications", False)
    if notifications:
        return "Notifications are on"
    else:
        return "Notifications are off"


profile = {"username": "amina", "settings": {"notifications": True}}
print(notification_message(profile))
