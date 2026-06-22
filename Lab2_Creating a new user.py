# LAB 2 Creating a new user in python
import requests
from dotenv import load_dotenv
import os

load_dotenv()
OKTA_DOMAIN = os.getenv("OKTA_DOMAIN")
API_TOKEN = os.getenv("OKTA_API_TOKEN")

url = f"https://{OKTA_DOMAIN}/api/v1/users?activate=true"
headers = {
    "Authorization": f"SSWS {API_TOKEN}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

new_user = {
    "profile": {
        "firstName": "Taylor",
        "lastName": "Script",
        "email": "taylor.script@example.com",
        "login": "taylor.script@example.com"
    },
    "credentials": {
        "password": {"value": "SuperSecret123!"}
    }
}

response = requests.post(url, headers=headers, json=new_user)
print("Status code:", response.status_code)
created_user = response.json()
print(created_user)
