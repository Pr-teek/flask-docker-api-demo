from flask import Flask, jsonify
import requests, os

app = Flask(__name__)

ADVICE_API = os.environ.get("ADVICE_API", "https://api.adviceslip.com/advice")

@app.get("/")
def index():
    return jsonify(
        message="Flask + Docker demo",
        hint="Go to /api/advice for a random advice"
    )

@app.get("/api/advice")
def get_advice():
    try:
        r = requests.get(ADVICE_API, timeout=5)
        r.raise_for_status()
        data = r.json()
        advice = data.get("slip", {}).get("advice") or data.get("fact") or "No advice found."
        return jsonify(success=True, advice=advice)
    except Exception as e:
        return jsonify(success=False, error=str(e)), 502

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=True)
