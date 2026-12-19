"""MoneyWise — minimal static file server.

The app is a single index.html with no backend logic; all data lives in the
visitor's browser (localStorage). This server simply serves the files so the
app can be hosted on Render / Railway / PythonAnywhere or run locally.

Run:  python app.py   →  http://localhost:5000
"""
import os

from flask import Flask, send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder=None)


@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(BASE_DIR, path)


@app.errorhandler(404)
def not_found(_):
    return send_from_directory(BASE_DIR, "index.html"), 404


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
