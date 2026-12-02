user_a = {
    "id": 1,
    "username": "amina",
    "settings": {"notifications": True},
}
user_b = {"id": 2, "username": "brian"}
user_c = {"id": 3, "username": "chebet", "settings": {}}


def is_notified(user):
    settings = user.get("settings")
    if settings is None:
        return False
    return settings.get("notifications", False)


if __name__ == "__main__":
    for user in (user_a, user_b, user_c):
        print(f"{user['username']}: {is_notified(user)}")
