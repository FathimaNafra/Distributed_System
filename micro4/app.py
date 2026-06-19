from flask import Flask, jsonify
import logging

app = Flask(__name__)

GROUP_NAME = "Group 3"
COLOR_CODE = "#2ECC71"

logging.basicConfig(
    filename="microservice.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

@app.route("/color", methods=["GET"])
def get_color():

    logging.info("GET /color request received from client")

    return jsonify({
        "group": GROUP_NAME,
        "color": COLOR_CODE
    })

@app.route("/health", methods=["GET"])
def health():

    logging.info("GET /health request received")

    return "OK", 200


if __name__ == "__main__":
    logging.info("Microservice started")
    app.run(host="0.0.0.0", port=5000)
