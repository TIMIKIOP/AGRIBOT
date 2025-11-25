# ensemble_predict.py
import os, json, numpy as np, tensorflow as tf
from PIL import Image

BASE = os.path.dirname(__file__)
m1 = tf.keras.models.load_model(os.path.join(BASE, "models", "mobilenet_leaf_model.h5"))
m2 = tf.keras.models.load_model(os.path.join(BASE, "models", "resnet_leaf_model.h5"))
with open(os.path.join(BASE, "models", "labels.json")) as f: labels = json.load(f)
label_map = {int(k):v for k,v in labels.items()}

def preprocess_image(path, size=(224,224)):
    img = Image.open(path).convert("RGB").resize(size)
    arr = np.array(img).astype("float32")/255.0
    return np.expand_dims(arr, 0)

def predict(path):
    arr = preprocess_image(path)
    p1 = m1.predict(arr)[0]
    p2 = m2.predict(arr)[0]
    avg = (p1 + p2) / 2.0
    idx = int(np.argmax(avg))
    return {"label": label_map[idx], "prob": float(avg[idx]), "mobilenet_top": float(np.max(p1)), "resnet_top": float(np.max(p2))}

if __name__ == "__main__":
    import sys
    path = sys.argv[1]
    print(predict(path))
