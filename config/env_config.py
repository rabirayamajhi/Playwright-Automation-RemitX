import os


ENV = os.getenv("ENV", "uat").lower()


dir
CONFIG = {
    "uat": {
        "base_url": "https://wadiuat.iremit.com.my",
        "username": "uat_username",
        "password": "uat_password",
        "access_code": "1234"
    },

    "sit": {
        "base_url": "https://wadisit.iremit.com.my",
        "username": "sit_username",
        "password": "sit_password",
        "access_code": "5678"
    },

    "prod": {
        "base_url": "https://wadi.iremit.com.my",
        "username": "prod_username",
        "password": "prod_password",
        "access_code": "9999"
    }
}


def get_config():
    if ENV not in CONFIG:
        raise ValueError(f"Invalid ENV: {ENV}. Use uat, sit, or prod")

    return CONFIG[ENV]