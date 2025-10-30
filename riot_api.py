import requests
import json
import os

CHAMPION_DATA_URL = "https://ddragon.leagueoflegends.com/cdn/14.21.1/data/en_US/champion.json"
CACHE_FILE = "champions.json"


def get_champion_data():
    """Fetch champion data from Data Dragon, with local cache fallback."""
    try:
        response = requests.get(CHAMPION_DATA_URL)
        response.raise_for_status()
        data = response.json()["data"]

        # Save to local cache
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return data

    except requests.exceptions.RequestException:
        print("⚠️ Could not fetch from API. Trying local cache...")
        if os.path.exists(CACHE_FILE) and os.path.getsize(CACHE_FILE) > 0:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        print("❌ No local cache available.")
        return {}
