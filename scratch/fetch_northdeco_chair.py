# scratch/fetch_northdeco_chair.py
import urllib.request
import re
import json

url = 'https://northdeco.com/pt-pt/collections/sillas-tapizadas/products/silla-de-comedor-en-madera-tapizada-aura?variant=55629080068482'
req = urllib.request.Request(
    url,
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'}
)

try:
    with urllib.request.urlopen(req, timeout=12) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print(f"Fetched {len(html)} bytes.")
        with open('scratch/northdeco_aura.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Saved scratch/northdeco_aura.html")
except Exception as e:
    print("Error fetching Northdeco chair:", e)
