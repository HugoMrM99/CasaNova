# scratch/fetch_midea_fridge.py
import urllib.request
import re
import json

url = 'https://www.midea.com/nl-en/refrigeration/american-fridge-freezers/instafit-slot-in-french-door.mdrf705bie70'
req = urllib.request.Request(
    url,
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'}
)

try:
    with urllib.request.urlopen(req, timeout=12) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print(f"Fetched {len(html)} bytes.")
        with open('scratch/midea_fridge.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Saved scratch/midea_fridge.html")
except Exception as e:
    print("Error fetching Midea fridge:", e)
