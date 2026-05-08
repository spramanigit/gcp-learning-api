from flask import Flask, jsonify, request
from google.cloud import bigquery

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Hello from Python wheel on Cloud Run!"
    })

@app.route("/users")
def users():
    client = bigquery.Client()

    query = f"""
    SELECT name, age
    FROM `{client.project}.gcp_learning.users`
    ORDER BY age
    """

    rows = client.query(query)

    result = [
        {"name": row.name, "age": row.age}
        for row in rows
    ]

    return jsonify(result)

@app.route("/add-user", methods=["POST"])
def add_user():
    client = bigquery.Client()

    body = request.get_json()

    name = body.get("name")
    age = body.get("age")

    query = f"""
    INSERT INTO `{client.project}.gcp_learning.users`
    (name, age)
    VALUES ('{name}', {age})
    """

    client.query(query).result()

    return jsonify({
        "status": "success",
        "inserted": {
            "name": name,
            "age": age
        }
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
