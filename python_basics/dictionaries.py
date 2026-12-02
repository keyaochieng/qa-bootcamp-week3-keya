# A dictionary stores related values under named keys.
profile = {
    "id": 1,
    "username": "amina",
    "settings": {"notifications": True},
}

# get() returns None when the key is missing instead of raising KeyError.
settings = profile.get("settings")
print(profile["username"])
print(settings.get("notifications"))
