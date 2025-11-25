from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

API_KEY = "pub_67f1467f06ab4a95bccb1fd8c8b46dc1"

@app.route('/get_news', methods=['GET'])
def get_news():
    city = request.args.get('city', 'India').strip()
    query = f"agriculture OR farming OR crop OR subsidy OR {city}"

    url = f"https://newsdata.io/api/1/news?apikey={API_KEY}&q={query}&country=in&language=en"

    try:
        res = requests.get(url, timeout=10)
        res.raise_for_status()  # raises HTTPError if status != 200
        data = res.json()

        articles = []
        for item in data.get("results", [])[:8]:
            articles.append({
                "title": item.get("title", "Untitled"),
                "description": item.get("description", "No description available."),
                "link": item.get("link", "#"),
                "source": item.get("source_id", "Unknown Source")
            })

        if not articles:
            return jsonify({"status": "error", "message": f"No agriculture news found for {city}."}), 404

        return jsonify({"status": "success", "city": city.title(), "articles": articles})

    except requests.exceptions.Timeout:
        return jsonify({"status": "error", "message": "⏳ API request timed out."}), 500
    except requests.exceptions.RequestException as e:
        return jsonify({"status": "error", "message": f"Network error: {str(e)}"}), 500
    except Exception as e:
        return jsonify({"status": "error", "message": f"Unexpected error: {str(e)}"}), 500


if __name__ == '__main__':
    print("📰 Agribot News API running at http://127.0.0.1:5000/get_news?city=Delhi")
    app.run(host='127.0.0.1', port=5000, debug=True)
