import time
import requests

WEBHOOK_URL = "https://your-webhook-url-here.com"
MESSAGE = "Hello sir, this is an automated message!"

for i in range(1, 11):
    payload = {"content": f"{MESSAGE} ({i}/10)"}
    response = requests.post(WEBHOOK_URL, json=payload)

    if response.status_code == 204 or response.status_code == 200:
        print(f"Sent message {i}")
    else:
        print(f"Failed at {i}: Status {response.status_code}")

    # Add a delay to respect API rate limits (adjust as needed)
    time.sleep(1.5)