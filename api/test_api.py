
import requests

url = "http://127.0.0.1:5000/predict"

passager = {
    "pclass": 3,
    "sex": "male",
    "age": 25,
    "sibsp": 0,
    "parch": 0,
    "fare": 7.25,
    "embarked": "S"
}

response = requests.post(url, json=passager)

print("Code de réponse :", response.status_code)
print("Résultat :", response.json())
