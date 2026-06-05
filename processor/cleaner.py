import pandas as pd

def clean_value(value):
    if value is None or value == "":
        return "None"
    return value


def clean_number(value):
    if value is None or value == "":
        return 0
    try:
        return float(value)
    except:
        return 0


def clean_data(results):

    rows = []

    for r in results:
        rows.append({
            "place_id": clean_value(r.get("place_id")),
            "title": clean_value(r.get("title")),
            "address": clean_value(r.get("address")),
            "phone": clean_value(r.get("phone")),
            "website": clean_value(r.get("website")),
            "rating": clean_number(r.get("rating")),
            "reviews": int(clean_number(r.get("reviews")))
        })

    df = pd.DataFrame(rows)

    # better duplicate removal
    df.drop_duplicates(subset=["place_id", "title", "address"], inplace=True)

    return df