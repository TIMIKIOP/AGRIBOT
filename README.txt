⭐ AGRIBOT – AI Powered Smart Farming Assistant
🌾 Crop Recommendation • 🌦️ Weather Analysis • 🧪 Soil/Lab Locator • 📰 Agriculture News • 🩻 Leaf Disease Detection (MobileNet + ResNet)
🚀 Overview

Agribot is an AI-powered web dashboard designed to assist farmers with crop decisions, soil analysis, disease detection, weather prediction, and agricultural news — all in one place.

It combines Machine Learning, Deep Learning, Flask APIs, and a fully responsive HTML/CSS/JS frontend.

📌 Major Features
🧠 1. Crop Recommendation (Random Forest Model)

Input: N, P, K, pH

Output: Best crop to grow + Prediction confidence

Trained on 600+ unique rows for realistic accuracy

Model: RandomForestClassifier

Saved as: crop_model.pkl

🌱 2. Leaf Disease Detection (CNN + Transfer Learning)

Models used:
✔ MobileNetV2
✔ ResNet50V2

Trained on custom dataset (Healthy, Leaf Spot, Rust)

Preprocessing using OpenCV

Output:

Disease name

Confidence

Suggestion (Remedy)

🌦️ 3. Weather Analysis API

Live weather fetched from OpenWeatherMap API (Backend Flask wrapper).

Displays:

Temperature

Humidity

Condition

🧪 4. Labs & Soil Testing Center Locator

Uses OpenCage GeoCoding API

Generates:

Latitude, Longitude

Nearest lab map links

"Search on Google Maps" shortcuts

📰 5. Live Agriculture News

Using NewsData.io API

Fetches 8 latest farming & agriculture news

Displays title, source & "Read More" links

🗺️ 6. Farmer Dashboard (Custom UI)

Shows:

Farmer name

Land size

Loan info

City / Address

Lab links

Weather widget

Recommended crop section

Language selector (English, Hindi, Tamil, Telugu)

🧩 Tech Stack
🔧 Backend

Python

Flask

TensorFlow / Keras

Scikit-learn

OpenCV

Numpy / Pandas

Pickle models

🎨 Frontend

HTML5

CSS3

JavaScript (Vanilla JS)

Responsive green-themed UI

🌐 APIs Used
Feature	API
Weather	OpenWeather (via Flask wrapper)
GeoCoding	OpenCage API
Agriculture News	NewsData.io
Labs Locator	Google Maps search links
📁 Project Structure
AGRIBOT/
│── backend/
│    ├── crop_api.py
│    ├── disease_api.py
│    ├── weather_api.py
│    ├── labs_api.py
│    ├── news_api.py
│    ├── models/
│    │     ├── mobilenet_leaf_model.h5
│    │     ├── resnet_leaf_model.h5
│    │     ├── crop_model.pkl
│    │     └── crop_labels.pkl
│    └── data/
│          ├── crop_data.csv
│          └── leaf_dataset/
│
│── dashboard.html
│── index.html
│── css/style.css
│── js/app.js
│── README.md

▶️ How to Run the Project
1️⃣ Start Backend APIs (4 Terminals)

Each API runs separately:

cd backend
python weather_api.py
python labs_api.py
python news_api.py
python disease_api.py
python crop_api.py

2️⃣ Start Frontend
cd AGRIBOT
python -m http.server 5500


Then open:
👉 http://localhost:5500/dashboard.html

📊 Machine Learning / Deep Learning Summary
🌾 Crop Recommendation (ML)

Model: RandomForestClassifier

Inputs: N, P, K, pH

Output: Crop with confidence = probability from model.predict_proba()

🍃 Disease Detection (DL)

Models: MobileNetV2 + ResNet50V2

Technique: Transfer Learning

Steps:

Image resized → normalized

CNN extracts features

Softmax gives probability

Highest probability = prediction

🔒 Security Note

All API keys have been safely removed from the repository using .gitignore.

🧑‍💻 Developed By

Utkarsh Thori (TIMIKIOP)
B.Tech CSE | AI/ML | Backend Developer
