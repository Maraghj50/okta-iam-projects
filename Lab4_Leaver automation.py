# Lab 4 Deactivate and delete user (Leaver Automation)
import requests
from dotenv import load_dotenv
import os

load_dotenv()
OKTA_DOMAIN = os.getenv("OKTA_DOMAIN")
API_TOKEN = os.getenv("OKTA_API_TOKEN")

headers = {
    "Authorization": f"SSWS {API_TOKEN}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

# Step 1: find Taylor's user ID
search_url = f"https://{OKTA_DOMAIN}/api/v1/users?q=Taylor"
response = requests.get(search_url, headers=headers)
users = response.json()

if not users:
    print("User not found.")
else:
    user = users[0]
    user_id = user["id"]
    user_name = f"{user['profile']['firstName']} {user['profile']['lastName']}"
    print(f"Found user: {user_name} (id: {user_id}) | Status: {user['status']}")

    # Step 2: deactivate
    deactivate_url = f"https://{OKTA_DOMAIN}/api/v1/users/{user_id}/lifecycle/deactivate"
    deactivate_response = requests.post(deactivate_url, headers=headers)
    print("Deactivate status code:", deactivate_response.status_code)

    # Step 3: delete (only works after deactivation)
    if deactivate_response.status_code == 200:
        delete_url = f"https://{OKTA_DOMAIN}/api/v1/users/{user_id}"
        delete_response = requests.delete(delete_url, headers=headers)
        print("Delete status code:", delete_response.status_code)
    else:
        print("Deactivation failed — skipping delete.")
