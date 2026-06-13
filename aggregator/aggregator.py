from flask import Flask, render_template
import requests

app = Flask(__name__)

# URLs of student services (replace with real cloud URLs)
MICROSERVICE_URLS = [
    "http://15.206.90.164/group1/",
    "http://15.206.90.164/group2/"
]


@app.route("/")
def index():
    colors = []

    for url in MICROSERVICE_URLS:
        try:
            response = requests.get(url, timeout=2)
            data = response.json()
            colors.append(data)
        except Exception:
            colors.append({
                "group": "Service Down",
                "color": "#CCCCCC",
                "container_id":"N/A"
            })

    return render_template("index.html", colors=colors)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
