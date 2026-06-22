#LAB 5 Onboarding
import requests
from dotenv import load_dotenv
import os

load_dotenv()
OKTA_DOMAIN = os.getenv("OKTA_DOMAIN")
API_TOKEN = os.getenv("OKTA_API_TOKEN")

HEADERS = {
    "Authorization": f"SSWS {API_TOKEN}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

# ── Function 1: Create a new user ──────────────────────────────────────────
def create_user(first_name, last_name, email):
    print(f"\n[1/3] Creating user: {first_name} {last_name}...")
    url = f"https://{OKTA_DOMAIN}/api/v1/users?activate=false"
    payload = {
        "profile": {
            "firstName": first_name,
            "lastName": last_name,
            "email": email,
            "login": email
        },
        "credentials": {
            "password": {"value": "TempPass123!"}
        }
    }
    response = requests.post(url, headers=HEADERS, json=payload)

    if response.status_code == 200:
        user = response.json()
        print(f"    ✓ User created! ID: {user['id']}")
        return user["id"]
    else:
        print(f"    ✗ Failed to create user: {response.json()['errorSummary']}")
        return None


# ── Function 2: Find a group by name ───────────────────────────────────────
def find_group(group_name):
    print(f"\n[2/3] Looking up group: {group_name}...")
    url = f"https://{OKTA_DOMAIN}/api/v1/groups?q={group_name}"
    response = requests.get(url, headers=HEADERS)
    groups = response.json()

    if groups:
        group = groups[0]
        print(f"    ✓ Found group! ID: {group['id']}")
        return group["id"]
    else:
        print(f"    ✗ No group found with name: {group_name}")
        return None


# ── Function 3: Add user to group ──────────────────────────────────────────
def add_user_to_group(user_id, group_id):
    print(f"\n[3/3] Adding user to group...")
    url = f"https://{OKTA_DOMAIN}/api/v1/groups/{group_id}/users/{user_id}"
    response = requests.put(url, headers=HEADERS)

    if response.status_code == 204:
        print(f"    ✓ User successfully added to group!")
        return True
    else:
        print(f"    ✗ Failed to add user to group: {response.status_code}")
        return False


# ── Main onboarding function ────────────────────────────────────────────────
def onboard_employee(first_name, last_name, email, group_name):
    print(f"\n{'='*50}")
    print(f"  Starting onboarding for {first_name} {last_name}")
    print(f"{'='*50}")

    # Step 1: create the user, get back their ID
    user_id = create_user(first_name, last_name, email)
    if not user_id:
        print("\n✗ Onboarding stopped — user creation failed.")
        return

    # Step 2: find the group, get back its ID
    group_id = find_group(group_name)
    if not group_id:
        print("\n✗ Onboarding stopped — group not found.")
        return

    # Step 3: connect the two
    success = add_user_to_group(user_id, group_id)

    # Final summary
    print(f"\n{'='*50}")
    if success:
        print(f"  ✓ Onboarding complete for {first_name} {last_name}!")
        print(f"    User ID : {user_id}")
        print(f"    Group ID: {group_id}")
        print(f"    Status  : STAGED (ready to activate)")
    else:
        print(f"  ✗ Onboarding incomplete — check errors above.")
    print(f"{'='*50}\n")


# ── Run it ──────────────────────────────────────────────────────────────────
onboard_employee(
    first_name="Diana",
    last_name="Prince",
    email="diana.prince@example.com",
    group_name="Avengers-Leadership"
)
