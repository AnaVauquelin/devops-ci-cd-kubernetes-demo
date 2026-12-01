import os

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/ready")
def ready():
    return jsonify({"status": "ready"}), 200


@app.route("/api/v1/status")
def status():
    return jsonify({
        "service": "flask-api",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "environment": os.getenv("APP_ENV", "production")
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
