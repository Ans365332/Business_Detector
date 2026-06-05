import json

from scraper.serpapi_scraper import get_businesses
from processor.cleaner import clean_data
from processor.business_id import generate_business_id
from processor.detector import is_new_business
from database.db import save_business
from alerts.telegram_alert import send_alert
from google_sheets import save_to_sheet


def run_pipeline():

    with open("config/clients.json", "r") as file:
        clients = json.load(file)

    print("\n🚀 Business Detection Started...\n")

    for client in clients:

        print(f"🔎 Processing: {client['client']}")

        postcode = client["postcode"]
        category = client["category"]

        results = get_businesses(postcode, category)
        df = clean_data(results)

        new_businesses = []

        for _, row in df.iterrows():

            business_id = generate_business_id(
                row["place_id"],
                row["title"],
                postcode
            )

            if is_new_business(business_id):

                # Save to DATABASE
                save_business((
                    business_id,
                    row["place_id"],
                    row["title"],
                    row["address"],
                    row["phone"],
                    row["website"],
                    row["rating"],
                    row["reviews"],
                    postcode,
                    category
                ))

                # Save to GOOGLE SHEET
                save_to_sheet(
                    business_id,
                    row["title"],
                    row["address"],
                    row["phone"],
                    row["website"],
                    row["rating"],
                    row["reviews"],
                    postcode,
                    category
                )

                # Store for Telegram message
                new_businesses.append({
                    "title": row["title"],
                    "address": row["address"],
                    "phone": row["phone"],
                    "rating": row["rating"],
                    "category": category
                })

        # Telegram Alert
        if new_businesses:

            message = "🆕 New Businesses Found:\n\n"

            for b in new_businesses:
                message += f"""
🏢 {b['title']}
📍 {b['address']}
📞 {b['phone']}
⭐ Rating: {b['rating']}
🏷 Category: {b['category']}
----------------------
"""

            send_alert(message)
            print(message)

        else:
            print("✅ No new businesses")


if __name__ == "__main__":
    run_pipeline()