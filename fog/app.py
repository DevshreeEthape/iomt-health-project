from flask import Flask, request, jsonify
import requests
import json
import os
from datetime import datetime

app = Flask(__name__)

# Replace with your EC2 public IP later
EDGE_URL = "http://<EC2_PUBLIC_IP>:5001/process"

@app.route("/data", methods=["POST"])
def receive_data():
    data = request.json
    print(f"[Fog] Received: {data}")

    # Preprocess: mark alerts
    data["status"] = "normal" if data["heart_rate"] < 100 else "alert"
    data["timestamp"] = datetime.utcnow().isoformat()

    # Save locally
    os.makedirs("processed_data", exist_ok=True)
    filename = f"processed_data/{data['patient_id']}_{int(datetime.utcnow().timestamp())}.json"
    with open(filename, "w") as f:
        json.dump(data, f)

    # Send to Edge
    try:
        res = requests.post(EDGE_URL, json=data)
        print(f"[Fog] Sent to Edge: {res.status_code}")
    except Exception as e:
        print("[Fog] Error sending to Edge:", e)

    return jsonify({"fog_status": "processed"}), 200

if __name__ == "__main__":
    app.run(port=5000, debug=True)
