
API_KEYS = {
    "user1": "123456",
    "admin": "admin123"
}

def authenticate(api_key: str):
    return api_key in API_KEYS.values()
