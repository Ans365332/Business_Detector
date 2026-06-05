import requests
from config.config import SERPAPI_KEY

def get_businesses(postcode, category):

    url = "https://serpapi.com/search.json"

    params = {
        "engine": "google_maps",
        "q": f"{category} in {postcode}",
        "api_key": SERPAPI_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    print(data.get("local_results", [])[0])

    return data.get("local_results", [])