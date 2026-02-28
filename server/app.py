from flask import Flask, jsonify
from flask_cors import CORS
import json
import threading
from honeypot import start_honeypot

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Honeypot Running"

@app.route("/logs")
def get_logs():
    try:
        with open("attacks.json", "r") as f:
            data = json.load(f)
    except:
        data = []
    return jsonify(data)


if __name__ == "__main__":
    # start honeypot in background
    threading.Thread(target=start_honeypot, daemon=True).start()

    app.run(port=5000, debug=False, use_reloader=False)