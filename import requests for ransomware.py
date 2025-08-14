import requests

url = "http://127.0.0.1:5000/predict"

data = {"features": [0.5, 1.2, 3.4, 2.1, 0.8, 1.5, 3.3, 2.2, 0.7, 1.8, 
                     0.6, 2.4, 3.1, 0.9, 1.3, 2.7, 3.6, 1.1, 2.5, 0.4]}


response = requests.post(url, json=data)
print(response.json())  # Expecting {"prediction": 0} or {"prediction": 1}
