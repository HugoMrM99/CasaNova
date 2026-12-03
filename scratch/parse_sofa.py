# scratch/parse_sofa.py
import re
import json

with open('scratch/gatopreto_sofa.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Title
m_title = re.search(r'<title>(.*?)</title>', html, re.DOTALL | re.IGNORECASE)
if m_title:
    print("Page Title:", m_title.group(1).strip())

# Meta og:title, og:description, og:image
for prop in ['og:title', 'og:description', 'og:image']:
    m = re.search(rf'<meta[^>]*property=[\"\']{prop}[\"\'][^>]*content=[\"\'](.*?)[\"\']', html, re.IGNORECASE)
    if not m:
        m = re.search(rf'<meta[^>]*content=[\"\'](.*?)[\"\'][^>]*property=[\"\']{prop}[\"\']', html, re.IGNORECASE)
    if m:
        print(f"{prop}: {m.group(1)}")

# Find all JSON-LD
scripts = re.findall(r'<script[^>]*type=[\"\']application/ld\+json[\"\'][^>]*>(.*?)</script>', html, re.DOTALL | re.IGNORECASE)
for s in scripts:
    try:
        data = json.loads(s.strip())
        if isinstance(data, dict):
            print("\n--- JSON-LD Object ---")
            print("Type:", data.get('@type'))
            print("Name:", data.get('name'))
            print("Description:", data.get('description'))
            print("Color:", data.get('color'))
            if 'offers' in data:
                print("Offers:", str(data['offers'])[:300])
    except:
        pass

# Search for product object in javascript
prod_matches = re.findall(r'var product\s*=\s*(\{.*?\});', html, re.DOTALL)
if prod_matches:
    try:
        pdata = json.loads(prod_matches[0])
        print("Shopify Product JSON title:", pdata.get('title'))
        print("Variants count:", len(pdata.get('variants', [])))
        for v in pdata.get('variants', []):
            if str(v.get('id')) == '57472641663302' or True:
                print(f"Variant {v.get('id')}: {v.get('title')} | {v.get('price')} | {v.get('options')}")
    except Exception as e:
        print("Error parsing var product:", e)

# Search specifically for variant 57472641663302 in the whole html
idx = html.find('57472641663302')
if idx != -1:
    print("\n--- Found 57472641663302 at index", idx, "---")
    snippet = html[max(0, idx-500): min(len(html), idx+1000)]
    print(snippet)
