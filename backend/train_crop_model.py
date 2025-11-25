import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
import os

# ✅ Load dataset
data_path = os.path.join(os.path.dirname(__file__), "crop_data.csv")
data = pd.read_csv(data_path)

# ✅ Automatically detect crop/label column
if 'Crop' in data.columns:
    target_col = 'Crop'
elif 'crop' in data.columns:
    target_col = 'crop'
elif 'label' in data.columns:
    target_col = 'label'
else:
    raise KeyError("❌ No crop/label column found in CSV!")

# ✅ Encode crop labels
le = LabelEncoder()
data['Crop_encoded'] = le.fit_transform(data[target_col])

# ✅ Features and target
if 'pH' in data.columns:
    data.rename(columns={'pH': 'ph'}, inplace=True)  # normalize column name

X = data[['N', 'P', 'K', 'ph']]
y = data['Crop_encoded']

# ✅ Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ✅ Train Random Forest model
model = RandomForestClassifier(n_estimators=120, random_state=42)
model.fit(X_train, y_train)

# ✅ Evaluate model
train_acc = model.score(X_train, y_train)
test_acc = model.score(X_test, y_test)

print("✅ Model trained successfully!")
print(f"📈 Training Accuracy: {train_acc:.3f}")
print(f"📊 Testing Accuracy: {test_acc:.3f}")

# ✅ Create models folder if not exists
models_dir = os.path.join(os.path.dirname(__file__), "models")
os.makedirs(models_dir, exist_ok=True)

# ✅ Save model and label encoder
model_path = os.path.join(models_dir, "crop_model.pkl")
enc_path = os.path.join(models_dir, "crop_labels.pkl")

with open(model_path, "wb") as f:
    pickle.dump(model, f)

with open(enc_path, "wb") as f:
    pickle.dump(le, f)

print(f"🌾 Model saved at: {model_path}")
print(f"🏷️ Label encoder saved at: {enc_path}")
