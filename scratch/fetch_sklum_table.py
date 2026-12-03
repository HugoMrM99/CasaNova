# scratch/fetch_sklum_table.py
import urllib.request
import re
import json

url = 'https://www.sklum.com/pt/comprar-mesas-de-jantar/221065-mesa-de-jantar-oval-extensivel-em-mdf-e-folha-de-freixo-nuveta.html?id_c=653791'
req = urllib.request.Request(
    url,
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'}
)

try:
    with urllib.request.urlopen(req, timeout=12) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print(f"Fetched {len(html)} bytes.")
        with open('scratch/sklum_table.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Saved scratch/sklum_table.html")
except Exception as e:
    print("Error fetching Sklum table:", e)
