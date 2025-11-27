import requests

url = "http://127.0.0.1:8000/recommend"
data = {"interests": "Artificial Intelligence and Machine Learning", "count": 3}

response = requests.post(url, json=data)

print("Status code:", response.status_code)
print("Response text:", response.text)  # <- check what server is returning

try:
    print(response.json())
except Exception as e:
    print("JSON parse error:", e)
