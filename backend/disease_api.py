from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
from PIL import Image
import json
import os

app = Flask(__name__)
CORS(app)

# === Paths ===
BASE_DIR = os.path.dirname(__file__)
MODEL_PATH_MOBILENET = os.path.join(BASE_DIR, "models", "mobilenet_leaf_model.h5")
MODEL_PATH_RESNET = os.path.join(BASE_DIR, "models", "resnet_leaf_model.h5")
LABELS_PATH = os.path.join(BASE_DIR, "models", "labels.json")

# === Load models and labels ===
print("🧠 Loading both models into memory...")
mobilenet = tf.keras.models.load_model(MODEL_PATH_MOBILENET)
resnet = tf.keras.models.load_model(MODEL_PATH_RESNET)
with open(LABELS_PATH, "r") as f:
    labels = json.load(f)
label_map = {int(k): v for k, v in labels.items()}

IMG_SIZE = (224, 224)

def preprocess_image(img):
    img = img.resize(IMG_SIZE)
    arr = np.array(img).astype("float32") / 255.0
    arr = np.expand_dims(arr, 0)
    return arr

@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    img = Image.open(file.stream).convert("RGB")
    arr = preprocess_image(img)

    # Predict using both models
    pred_mob = mobilenet.predict(arr)[0]
    pred_res = resnet.predict(arr)[0]

    idx_mob = int(np.argmax(pred_mob))
    idx_res = int(np.argmax(pred_res))

    conf_mob = float(np.max(pred_mob))
    conf_res = float(np.max(pred_res))

    disease_mob = label_map[idx_mob]
    disease_res = label_map[idx_res]

    # Choose best model based on confidence
    if conf_res >= conf_mob:
        chosen = "ResNet50V2"
        disease = disease_res
        confidence = conf_res
    else:
        chosen = "MobileNetV2"
        disease = disease_mob
        confidence = conf_mob

    # Suggestions
    suggestions = {
        "Healthy": "✅ No disease detected. Keep watering regularly.",
        "Leaf_Spot": "⚠️ Leaf Spot detected — use Neem oil spray.",
        "Rust": "⚠️ Rust detected — use fungicide and remove infected leaves."
    }

    result = {
        "status": "success",
        "disease": disease,
        "confidence": round(confidence, 3),
        "model_used": chosen,
        "suggestion": suggestions.get(disease, "No suggestion available.")
    }

    print(f"🧾 Prediction: {result}")
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
