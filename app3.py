from flask import Flask, request, jsonify
from datetime import datetime
import pytz

app = Flask(__name__)

# Define timezone for India
IST = pytz.timezone("Asia/Kolkata")

def get_ist_time():
    """Return current time in IST formatted as [HH:MM | IST]."""
    now = datetime.now(IST)
    return now.strftime("[%H:%M | IST]")

@app.route("/", methods=["GET"])
def home():
    """Root endpoint just to test the server."""
    return jsonify({
        "message": "Ace Timestamp Reply API is live 🚀",
        "example_usage": "Send POST request to /respond with {'prompt': 'your message here'}"
    })

@app.route("/respond", methods=["POST"])
def respond():
    """Take a prompt, and return a response prefixed with a live timestamp."""
    data = request.get_json(force=True)
    prompt = data.get("prompt", "").strip()

    if not prompt:
        return jsonify({"error": "No prompt provided"}), 400

    # Get current IST timestamp
    timestamp = get_ist_time()

    # Dummy reply logic — in real use, you’d connect this to your GPT model
    response_text = f"{timestamp} Okay, I received your message: '{prompt}'."

    return jsonify({
        "timestamp": timestamp,
        "response": response_text
    })

if __name__ == "__main__":
    # host=0.0.0.0 so Render or LAN can access
    app.run(host="0.0.0.0", port=5000)

