# scratch/fetch_craig_sofa.py
import urllib.request
import re
import json

url = 'https://gatopreto.com/products/sofa-vd-c-pufe-esq-333x209x93-144691819?variant=56013506642246'
req = urllib.request.Request(
    url,
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'}
)

try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print(f"Fetched {len(html)} bytes.")
        with open('scratch/gatopreto_craig.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Saved scratch/gatopreto_craig.html")
except Exception as e:
    print("Error fetching Craig sofa:", e)
