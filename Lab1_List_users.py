
#LAB 1: Pulling a list of every user in my okta lab enviorment
import requests
from dotenv import load_dotenv
import os

load_dotenv()
OKTA_DOMAIN = os.getenv("OKTA_DOMAIN")
API_TOKEN = os.getenv("OKTA_API_TOKEN")

url = f"https://{OKTA_DOMAIN}/api/v1/users"
headers = {
    "Authorization": f"SSWS {API_TOKEN}",
    "Accept": "application/json"
}

response = requests.get(url, headers=headers)
users = response.json()

for user in users:
    profile = user["profile"]
    print(f"{profile['firstName']} {profile['lastName']} - {profile['email']} - status: {user['status']}")
