from flask import Flask, jsonify
from google.cloud import bigquery

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Hello from Python wheel on Cloud Run!"})

@app.route("/data")
def data():
    client = bigquery.Client()
    query_job = client.query("SELECT 'BigQuery from wheel app' as msg")
    results = [row.msg for row in query_job]
    return jsonify({"result": results})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
