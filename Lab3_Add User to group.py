# LAB 3 ADD user to a group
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

# Step 1: find a group's ID by searching its name
group_name = "Avengers-Leadership"  # <- change to a group that already exists in your org
search_url = f"https://{OKTA_DOMAIN}/api/v1/groups?q={group_name}"
group_response = requests.get(search_url, headers=headers)
groups = group_response.json()

if not groups:
    print("No group found with that name — check spelling or create one first.")
else:
    group_id = groups[0]["id"]
    print(f"Found group: {groups[0]['profile']['name']} (id: {group_id})")

    # Step 2: add the user to that group
    user_id = "00u14dn16w4wmaFVZ698"
    add_url = f"https://{OKTA_DOMAIN}/api/v1/groups/{group_id}/users/{user_id}"
    add_response = requests.put(add_url, headers=headers)
    print("Add-to-group status code:", add_response.status_code)
