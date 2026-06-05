from flask import Flask, request, jsonify

from scraper.serpapi_scraper import get_businesses
from processor.cleaner import clean_data
from processor.business_id import generate_business_id
from processor.detector import is_new_business
from database.db import save_business
from alerts.telegram_alert import send_alert

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "API Running"})


@app.route("/search", methods=["POST"])
def search():

    data = request.get_json()

    postcode = data.get("postcode")
    category = data.get("category")
    client = data.get("client", "Unknown")

    if not postcode or not category:
        return jsonify({"error": "postcode & category required"}), 400

    results = get_businesses(postcode, category)
    df = clean_data(results)

    new_businesses = []

    for _, row in df.iterrows():

        bid = generate_business_id(
            row["place_id"],
            row["title"],
            postcode
        )

        if is_new_business(bid):

            save_business((
                bid,
                row["place_id"],
                row["title"],
                row["address"],
                postcode,
                category
            ))

            new_businesses.append(row["title"])

    if new_businesses:

        msg = f"{client}\n\nNew Businesses:\n" + "\n".join(new_businesses)

        send_alert(msg)

        return jsonify({
            "status": "success",
            "new_businesses": new_businesses
        })

    return jsonify({
        "status": "success",
        "message": "No new businesses found",
        "new_businesses": []
    })


if __name__ == "__main__":
    app.run(debug=True)