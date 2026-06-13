from flask import Flask, jsonify
import socket

app = Flask(__name__)

GROUP_NAME = "Group 1"
COLOR_CODE = "#3498DB"  # Blue


@app.route("/color", methods=["GET"])
def get_color():
    return jsonify({
        "group": GROUP_NAME,
        "color": COLOR_CODE,
        "container_id": socket.gethostname()
    })


@app.route("/health", methods=["GET"])
def health():
    return "OK", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
