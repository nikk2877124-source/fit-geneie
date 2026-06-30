import json
import requests

BASE_URL = "http://127.0.0.1:8000"

health_res = requests.get(BASE_URL, timeout=20)
print("HEALTH_STATUS:", health_res.status_code)
print("HEALTH_JSON:", health_res.json())

URL = f"{BASE_URL}/api/chat"
payload = {"message": "How can I lose weight?"}

res = requests.post(
    URL,
    headers={"Content-Type": "application/json"},
    data=json.dumps(payload),
    timeout=60,
)

print("STATUS:", res.status_code)
try:
    print("JSON:", res.json())
except Exception:
    print("TEXT:", res.text)
