from flask_cors import CORS
from flask import Flask, request, jsonify
import joblib
import pandas as pd
import os

# Creation de l'application Flask
app = Flask(__name__)
CORS(app)
# Chemin du modele entraine
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "..", "model", "titanic_model.pkl"
)

# Chargement du modele
model = joblib.load(MODEL_PATH)


# Route principale
@app.route("/")
def home():
    return "Bienvenue dans l'API Titanic !"


# Route pour effectuer une prediction
@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    # Preparation des donnees du passager
    passenger = pd.DataFrame([{
        "pclass": data["pclass"],
        "sex": data["sex"],
        "age": data["age"],
        "sibsp": data["sibsp"],
        "parch": data["parch"],
        "fare": data["fare"],
        "embarked": data["embarked"]
    }])

    # Prediction
    prediction = model.predict(passenger)[0]

    if prediction == 1:
        result = "Survivant"
    else:
        result = "Non-survivant"

    # Retourner le resultat
    return jsonify({
        "prediction": int(prediction),
        "result": result
    })


# Demarrage du serveur
if __name__ == "__main__":
    app.run(debug=True)
