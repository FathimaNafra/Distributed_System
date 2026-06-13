from flask import Flask, jsonify
import socket

# Create Flask application
app = Flask(__name__)

# Group details
GROUP_NAME = "Group 2"
COLOR_CODE = "#FFFF00"  # Yellow


@app.route("/color", methods=["GET"])
def get_color():
    """
    Returns the group name and color code.
    """
    return jsonify({
        "group": GROUP_NAME,
        "color": COLOR_CODE,
        "container_id": socket.gethostname()
    })


@app.route("/health", methods=["GET"])
def health():
    """
    Health check endpoint.
    """
    return "OK", 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )
