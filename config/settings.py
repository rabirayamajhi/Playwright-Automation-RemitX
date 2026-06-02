# config/settings.py

import json

with open("config/config.json") as file:
    data = json.load(file)

URL = data["url"]
USERNAME = data["username"]
PASSWORD = data["password"]
ACCESS_CODE = data["access_code"]

# ADD THESE
BROWSER = data["browser"]
HEADLESS = data["headless"]
TIMEOUT = data["timeout"]