from flask import Flask, jsonify

app = Flask(__name__)
VERSION = "5.0"


@app.route("/")
def home():
    return (
        "<h1>CI/CD Pipeline Demo</h1>"
        "<p> hi i am ahsan asif son of prof asif iqbal, sabzazar lahore, "
        "paksitan zindabad111</p>"
        f"<p>Version {VERSION} - deployed by Jenkins</p>"
    )


@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
