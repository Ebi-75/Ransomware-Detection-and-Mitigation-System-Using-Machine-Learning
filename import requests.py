import requests

url = "http://127.0.0.1:5000/predict"

# Replace with actual 20 feature values from your dataset
data = {"features": [0.1, 0.3, 0.2, 0.0, 0.05, 0.2, 0.1, 0.0, 0.03, 0.1,
                     0.2, 0.05, 0.0, 0.01, 0.03, 0.02, 0.01, 0.1, 0.0, 0.05]}


response = requests.post(url, json=data)
print(response.json())  # Expecting {"prediction": 0} or {"prediction": 1}
