from flask import Flask, jsonify
import os

def create_app():
    app = Flask(__name__)
    message = os.getenv("APP_MESSAGE", "Hello from DevOps Assignment!")

    @app.get("/")
    def home():
        return jsonify(message=message)

    @app.get("/health")
    def health():
        return jsonify(status="healthy"), 200

    return app
