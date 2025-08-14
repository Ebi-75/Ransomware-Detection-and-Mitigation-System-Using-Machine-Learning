import pickle
import numpy as np
from flask import Flask, request, jsonify

# Load the trained model
with open("ensemble_model.pkl", "rb") as model_file:
    model = pickle.load(model_file)

# Initialize Flask App
app = Flask(__name__)

@app.route("/")
def home():
    return "Ransomware Detection API is Running! 🚀"

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get JSON data
        data = request.get_json()
        features = np.array(data["features"]).reshape(1, -1)

        # Predict using the model
        prediction = model.predict(features)
        result = "⚠️ Ransomware Detected!" if prediction[0] == 1 else "✅ Safe File"

        return jsonify({"prediction": result})
    
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
