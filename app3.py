from flask import Flask, jsonify
from datetime import datetime
import pytz
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "AceGPT Time API running ✅"
    })

# 🔥 THIS IS THE MISSING ROUTE
@app.route("/now", methods=["GET"])
def get_time():
    ist = pytz.timezone("Asia/Kolkata")
    now = datetime.now(ist)

    return jsonify({
        "timestamp": now.strftime("%H:%M")
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)