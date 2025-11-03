from flask import Flask, jsonify, send_from_directory, request
from flask_cors import CORS
from pathlib import Path
import os

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

BASE_DIR = Path(__file__).resolve().parent


@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "test_index.html")


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    host = os.getenv("CARPOOL_APP_HOST", "localhost")
    port = int(os.getenv("CARPOOL_APP_PORT", 7182))
    app.run(host=host, port=port)