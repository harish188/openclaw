import requests
import pandas as pd

# 🔑 Replace with your actual API key and Project ID
API_KEY = "4KDdrxYucQ6dGlJnuKaVwJye19dPEm54221"
PROJECT_ID = "YPF213"

# Base API endpoint
BASE_URL = f"https://api.userback.io/v1/projects/YPF213/feedback"

# Headers for authentication
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

all_feedback = []
page = 1
per_page = 50  # Userback default is usually 50

while True:
    # Request with pagination
    url = f"{BASE_URL}?page={page}&limit={per_page}"
    response = requests.get(url, headers=headers)

    print(f"Fetching page {page} → Status {response.status_code}")

    if response.status_code != 200:
        print("⚠️ Request failed!")
        print("Raw response:", response.text)
        break

    try:
        data = response.json()
    except Exception as e:
        print("⚠️ Error parsing JSON:", e)
        print("Raw response:", response.text)
        break

    feedback_items = data.get("data", [])

    if not feedback_items:
        print("✅ No more feedback found. Done!")
        break

    all_feedback.extend(feedback_items)
    page += 1

# Save to CSV if we got data
if all_feedback:
    df = pd.DataFrame(all_feedback)
    df.to_csv("userback_feedback.csv", index=False)
    print(f"✅ Exported {len(all_feedback)} feedback items to userback_feedback.csv")
else:
    print("⚠️ No feedback exported.")