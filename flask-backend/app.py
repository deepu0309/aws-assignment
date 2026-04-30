from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return {"message": "Backend Running"}

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")

    return jsonify({
        "status": "success",
        "message": f"Received {name} with email {email}"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
