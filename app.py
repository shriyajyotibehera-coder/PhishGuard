
from flask import Flask, render_template, request, jsonify

from detector import analyze_url


# Create Flask application
app = Flask(__name__)


# Homepage route
@app.route("/")
def home():

    return render_template("index.html")


# URL scanning API
@app.route("/api/scan", methods=["POST"])
def scan_url():

    # Receive JSON data
    data = request.get_json(silent=True)

    # Check request data
    if not isinstance(data, dict):

        return jsonify({
            "error": "Invalid request data."
        }), 400


    # Get URL from user
    entered_url = data.get("url")

    if not isinstance(entered_url, str):

        return jsonify({
            "error": "Please provide a valid URL."
        }), 400


    # Run URL detection
    try:

        result = analyze_url(entered_url)

        return jsonify(result), 200

    except ValueError as error:

        return jsonify({
            "error": str(error)
        }), 400


# Start Flask server
if __name__ == "__main__":

   app.run(host="127.0.0.1", port=62557, debug=False)
