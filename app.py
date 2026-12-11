"""A minimal Flask JSON API. Add your routes below."""
import os
import platform
from datetime import datetime, timezone
from importlib.metadata import version

from flask import Flask, jsonify, request

app = Flask(__name__)
app.json.sort_keys = False


@app.get("/")
def index():
    return jsonify(
        message="Your Flask API is running.",
        endpoints={
            "GET /": "this overview",
            "GET /api/hello?name=you": "a greeting",
            "GET /health": "health check for the platform",
        },
        python=platform.python_version(),
        flask=version("flask"),
    )


@app.get("/api/hello")
def hello():
    name = request.args.get("name", "world").strip()[:64] or "world"
    return jsonify(
        greeting=f"Hello, {name}!",
        time=datetime.now(timezone.utc).isoformat(timespec="seconds"),
    )


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.errorhandler(404)
def not_found(_error):
    return jsonify(error="not found", path=request.path), 404


if __name__ == "__main__":
    # Local development: python app.py
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")), debug=True)
