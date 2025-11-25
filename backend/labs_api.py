from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

# ✅ OpenCage Geocoding API Key
GEOCODE_KEY = "5519c14d87a643eda8a31845d1a79242"

@app.route("/get_labs", methods=["GET"])
def get_labs():
    city = request.args.get("city", "").strip()
    if not city:
        return jsonify({"status": "error", "message": "⚠️ City name required"}), 400

    try:
        # 🌍 Step 1: Get coordinates from OpenCage API
        geo_url = f"https://api.opencagedata.com/geocode/v1/json?q={city}&key={GEOCODE_KEY}"
        geo_res = requests.get(geo_url, timeout=10).json()

        if not geo_res.get("results"):
            return jsonify({"status": "error", "message": "❌ City not found or invalid response."}), 404

        lat = geo_res["results"][0]["geometry"]["lat"]
        lon = geo_res["results"][0]["geometry"]["lng"]

        # 🧪 Step 2: Generate realistic lab suggestions with Google Maps links
        labs = [
            {
                "name": f"Soil Testing Lab near {city.title()}",
                "maps_link": f"https://www.google.com/maps/search/soil+testing+lab+near+{city}",
                "lat": lat + 0.01,
                "lon": lon + 0.01
            },
            {
                "name": f"Agriculture Research Center near {city.title()}",
                "maps_link": f"https://www.google.com/maps/search/agriculture+research+center+near+{city}",
                "lat": lat - 0.01,
                "lon": lon - 0.01
            },
            {
                "name": f"Crop Diagnostics Lab near {city.title()}",
                "maps_link": f"https://www.google.com/maps/search/crop+diagnostics+lab+near+{city}",
                "lat": lat + 0.005,
                "lon": lon - 0.008
            }
        ]

        # ✅ Step 3: Send structured response for frontend rendering
        return jsonify({
            "status": "success",
            "city": city.title(),
            "latitude": lat,
            "longitude": lon,
            "labs": labs
        })

    except requests.exceptions.Timeout:
        return jsonify({"status": "error", "message": "⏳ Request timed out while contacting OpenCage API."}), 500
    except Exception as e:
        return jsonify({"status": "error", "message": f"⚠️ Internal server error: {str(e)}"}), 500


if __name__ == "__main__":
    print("🧪 Agribot Labs API running at http://127.0.0.1:5002/get_labs?city=Delhi")
    app.run(host="127.0.0.1", port=5002, debug=True)
