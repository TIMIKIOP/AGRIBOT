from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import pickle
import os

app = Flask(__name__)
CORS(app)

BASE = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE, "models", "crop_model.pkl")
ENC_PATH = os.path.join(BASE, "models", "crop_labels.pkl")

# Load model and label encoder
model = pickle.load(open(MODEL_PATH, "rb"))
label_enc = pickle.load(open(ENC_PATH, "rb"))

@app.route("/recommend_crop", methods=["POST"])
def recommend_crop():
    try:
        data = request.get_json()
        N = float(data.get("N", 0))
        P = float(data.get("P", 0))
        K = float(data.get("K", 0))
        pH = float(data.get("pH", 7.0))

        arr = np.array([[N, P, K, pH]])
        pred_encoded = model.predict(arr)[0]
        pred_crop = label_enc.inverse_transform([pred_encoded])[0]

        confidence = np.max(model.predict_proba(arr))

        return jsonify({
            "status": "success",
            "recommended_crop": pred_crop,
            "confidence": round(float(confidence), 2)
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == "__main__":
    print("🌾 Crop Recommendation API running at http://127.0.0.1:5003/recommend_crop")
    app.run(host="127.0.0.1", port=5003, debug=True)
