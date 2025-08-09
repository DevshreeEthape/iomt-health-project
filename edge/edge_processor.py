from flask import Flask, request, jsonify
import boto3
import json
from datetime import datetime

app = Flask(__name__)

S3_BUCKET = "health-iomt-project"
S3_REGION = "us-east-1"

s3 = boto3.client('s3', region_name=S3_REGION)

@app.route("/process", methods=["POST"])
def process_data():
    data = request.json
    print(f"[Edge] Received: {data}")

    # Further processing
    data["risk_level"] = "high" if data["oxygen_level"] < 92 else "low"

    # Save to S3
    filename = f"results/{data['patient_id']}_{int(datetime.utcnow().timestamp())}.json"
    s3.put_object(Bucket=S3_BUCKET, Key=filename, Body=json.dumps(data))

    print(f"[Edge] Uploaded to S3: {filename}")
    return jsonify({"edge_status": "stored_in_s3"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
