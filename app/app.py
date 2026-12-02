from flask import Flask, jsonify

app = Flask(__name__)
VERSION = "1.1.0-eliseev"


@app.get("/")
def index():
    return jsonify(application="devops-ci-app", version=VERSION, student="Eliseev")


@app.get("/health")
def health():
    return jsonify(status="ok"), 200
