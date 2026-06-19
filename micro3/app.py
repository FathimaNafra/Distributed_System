from flask import Flask, jsonify

app = Flask(__name__)

GROUP_NAME = "Group 4"
COLOR_CODE = "#E67E22"

@app.route("/color", methods=["GET"])
def get_color():
    return jsonify({
        "group": GROUP_NAME,
        "color": COLOR_CODE
    })

@app.route("/health", methods=["GET"])
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
