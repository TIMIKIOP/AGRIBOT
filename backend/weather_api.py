from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# ✅ OpenWeather API Key (you can replace with yours)
API_KEY = "4889a7659ddef9d6f9e32815f69dc1bd"

@app.route('/get_weather', methods=['GET'])
def get_weather():
    city = request.args.get('city', '').strip()
    if not city:
        return jsonify({"status": "error", "message": "City name required"}), 400

    try:
        # 🌦️ Call OpenWeather API
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            return jsonify({"status": "error", "message": data.get("message", "City not found")})

        weather_data = {
            "status": "success",
            "city": data["name"],
            "country": data["sys"]["country"],
            "temperature": round(data["main"]["temp"], 2),
            "humidity": data["main"]["humidity"],
            "condition": data["weather"][0]["description"].title()
        }

        return jsonify(weather_data)

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})


if __name__ == '__main__':
    print("☁️ Weather API running on http://127.0.0.1:5004/get_weather?city=Delhi")
    app.run(host='127.0.0.1', port=5004, debug=True)
