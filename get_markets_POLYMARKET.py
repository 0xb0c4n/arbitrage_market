import requests
import json 
import datetime
from ast import literal_eval

url = "https://gamma-api.polymarket.com/markets?limit=1000&closed=false"
resp = requests.get(url)
series_data = resp.json()
struct = []

# Timestamp actuel (format ISO avec microsecondes et Z)
now = datetime.datetime.now(datetime.timezone.utc)
timestamp = now.isoformat(timespec='microseconds').replace('+00:00', 'Z')

for elt in series_data:
    try:
        # Parse outcomes et outcomePrices
        outcomes = literal_eval(elt["outcomes"]) if isinstance(elt["outcomes"], str) else elt["outcomes"]
        prices = literal_eval(elt["outcomePrices"]) if isinstance(elt.get("outcomePrices", []), str) else elt.get("outcomePrices", [])

        if 'endDate' in elt and elt['endDate'] >= timestamp and prices and len(prices) == len(outcomes):
            market = {
                'question': elt.get("question", ""),
                'outcome': {outcomes[i]: float(prices[i]) for i in range(len(outcomes))},
                'endDate': elt["endDate"]
            }
            struct.append(market)
    except Exception as e:
        print(f"Erreur dans le parsing du marché: {elt.get('question')}\n{e}")

# Sauvegarde du résultat
with open("file.txt", 'w', encoding='utf-8') as f:
    json.dump(struct, f, indent=2)
