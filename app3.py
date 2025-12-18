from flask import Flask, jsonify
from datetime import datetime
import pytz
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "AceGPT time service is alive. Ask before time."
    })

@app.route("/ask-time")
def ask_time():
    return jsonify({
        "ask": "I need permission to fetch the current IST time. Approve?"
    })

@app.route("/get-time")
def get_time():
    ist = pytz.timezone("Asia/Kolkata")
    now = datetime.now(ist)
    return jsonify({
        "timestamp": now.strftime("[%d-%m-%Y | %H:%M IST]")
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
