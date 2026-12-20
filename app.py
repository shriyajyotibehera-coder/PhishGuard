
from flask import Flask, render_template, request, jsonify, send_from_directory

from detector import analyze_url

app = Flask(__name__)


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Sitemap for Google Search
@app.route("/sitemap.xml")
def sitemap():
    return send_from_directory(
        app.root_path,
        "sitemap.xml",
        mimetype="application/xml"
    )


# URL scanning API
@app.route("/api/scan", methods=["POST"])
def scan_url():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request data."}), 400

    entered_url = data.get("url")

    if not isinstance(entered_url, str):
        return jsonify({"error": "Please provide a valid URL."}), 400

    try:
        result = analyze_url(entered_url)
        return jsonify(result), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


# Start Flask server locally
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=62557, debug=False)
