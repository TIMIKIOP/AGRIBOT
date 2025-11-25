# compare_models.py
import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.metrics import classification_report, confusion_matrix

BASE = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE, "data", "test")
MODEL_DIR = os.path.join(BASE, "models")

mobilenet_path = os.path.join(MODEL_DIR, "mobilenet_leaf_model.h5")
resnet_path = os.path.join(MODEL_DIR, "resnet_leaf_model.h5")

# ✅ Load both models
print("📦 Loading trained models...")
mobilenet = tf.keras.models.load_model(mobilenet_path)
resnet = tf.keras.models.load_model(resnet_path)

# ✅ Create a test data generator
IMG_SIZE = (224, 224)
BATCH = 16

test_gen = ImageDataGenerator(rescale=1./255).flow_from_directory(
    DATA_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH,
    class_mode='categorical',
    shuffle=False
)

# ✅ Evaluate both models
print("\n🔍 Evaluating MobileNetV2...")
mob_loss, mob_acc = mobilenet.evaluate(test_gen, verbose=1)
print(f"MobileNetV2 Accuracy: {mob_acc:.4f}")

print("\n🔍 Evaluating ResNet50V2...")
res_loss, res_acc = resnet.evaluate(test_gen, verbose=1)
print(f"ResNet50V2 Accuracy: {res_acc:.4f}")

# ✅ Predict both for comparison
print("\n📊 Generating predictions...")
mob_pred = mobilenet.predict(test_gen)
res_pred = resnet.predict(test_gen)

y_true = test_gen.classes  # <-- correct: already an array of integers (0,1,2)
mob_classes = np.argmax(mob_pred, axis=1)
res_classes = np.argmax(res_pred, axis=1)
# ✅ Reports
target_names = list(test_gen.class_indices.keys())

mob_report = classification_report(y_true, mob_classes, target_names=target_names)
res_report = classification_report(y_true, res_classes, target_names=target_names)

print("\n=== 📘 MOBILE-NET REPORT ===")
print(mob_report)

print("\n=== 📗 RES-NET REPORT ===")
print(res_report)

# ✅ Compare accuracy and choose best
print("\n🏁 FINAL CONCLUSION:")
if mob_acc > res_acc:
    print(f"✅ MobileNetV2 performed better ({mob_acc*100:.2f}% vs {res_acc*100:.2f}%) — it’s lighter and faster.")
else:
    print(f"✅ ResNet50V2 performed better ({res_acc*100:.2f}% vs {mob_acc*100:.2f}%) — it captures deeper features better.")

print("\n📄 Reports saved as 'comparison_report.txt' in backend folder.")

# Save comparison report
with open(os.path.join(BASE, "comparison_report.txt"), "w") as f:
    f.write("=== MOBILE-NET REPORT ===\n")
    f.write(mob_report + "\n\n")
    f.write(f"Accuracy: {mob_acc*100:.2f}%\n\n")
    f.write("=== RES-NET REPORT ===\n")
    f.write(res_report + "\n\n")
    f.write(f"Accuracy: {res_acc*100:.2f}%\n\n")
    f.write("=== FINAL CONCLUSION ===\n")
    if mob_acc > res_acc:
        f.write(f"MobileNetV2 performed better ({mob_acc*100:.2f}% vs {res_acc*100:.2f}%) — ideal for real-time prediction.\n")
    else:
        f.write(f"ResNet50V2 performed better ({res_acc*100:.2f}% vs {mob_acc*100:.2f}%) — better for deeper feature learning.\n")
