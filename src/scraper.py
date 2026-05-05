
import requests
import pandas as pd

API_KEY = "daf312070cbb34fa9ea9ea588dddef791f6a56f30d36397d5fff4cb4fb9b1956"


def fetch_india_business(city="Delhi", total_results=100):
    all_records = []

    for start in range(0, total_results, 20):
        params = {
            "engine": "google_maps",
            "q": f"restaurants in {city}",
            "api_key": API_KEY,
            "start": start
        }

        response = requests.get("https://serpapi.com/search.json", params=params)
        data = response.json()

        for place in data.get("local_results", []):
            place_id = place.get("place_id")

            all_records.append({
                "name": place.get("title"),
                "rating": place.get("rating"),
                "reviews": place.get("reviews"),
                "address": place.get("address"),
                "link": f"https://www.google.com/maps/place/?q=place_id:{place_id}" if place_id else None
            })

    return pd.DataFrame(all_records)
