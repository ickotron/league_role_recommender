from riot_api import get_champion_data

# basic mapping of tags to likely roles
ROLE_TAGS = {
    "top": ["Fighter", "Tank"],
    "jungle": ["Assassin", "Tank", "Fighter"],
    "mid": ["Mage", "Assassin"],
    "adc": ["Marksman"],
    "support": ["Support", "Mage", "Tank"]
}

def recommend_champions(role, champions_data):
    """
    Suggests 3 champions for the chosen role
    using Riot's live Data Dragon champion.json.
    """

    print(f"\n📡 Fetching champion data for {role.capitalize()} lane...")

    if not champions_data:
        print("⚠️ Could not fetch champion data. Using static fallback list.")
        fallback_recommendations(role, champions_data)
        return

    tags_for_role = ROLE_TAGS.get(role, [])
    if not tags_for_role:
        print("❌ Unknown role!")
        return

    # Filter champs whose primary tags match that lane
    filtered = [
        (name, data.get("tags", []))
        for name, data in champions_data.items()
        if any(tag in tags_for_role for tag in data.get("tags", []))
    ]

    if not filtered:
        print("❌ No champions found for that role in Data Dragon.")
        fallback_recommendations(role, champions_data)
        return

    # Just pick first 3 alphabetically for now
    filtered.sort(key=lambda x: x[0])
    top3 = filtered[:3]

    print(f"\n🔥 Suggested champions for {role.capitalize()} lane:")
    for name, tags in top3:
        print(f" - {name}: ({', '.join(tags)})")


def fallback_recommendations(role, champions_data):
    """Static fallback list if live data fetch fails."""
    role_champs = {
        "top": ["Darius", "Camille", "Garen"],
        "jungle": ["LeeSin", "KhaZix", "Evelynn"],
        "mid": ["Ahri", "Sylas", "Viktor"],
        "adc": ["Jinx", "Ezreal", "KaiSa"],
        "support": ["Nami", "Leona", "Thresh"]
    }

    print(f"\n🔥 Recommended champions for {role.capitalize()} lane (static):")
    for champ in role_champs.get(role, []):
        champ_info = champions_data.get(champ, {})
        title = champ_info.get("title", "Champion")
        print(f" - {champ}: {title.capitalize()}")
