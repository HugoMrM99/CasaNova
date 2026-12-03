# scratch/parse_northdeco_chair.py
import sys
sys.stdout.reconfigure(encoding='utf-8')

import re
import json
import os
import urllib.request

with open('scratch/northdeco_aura.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Title
m_title = re.search(r'<title>(.*?)</title>', html, re.DOTALL | re.IGNORECASE)
if m_title:
    print("Page Title:", m_title.group(1).strip())

# Meta tags
for prop in ['og:title', 'og:description', 'og:image']:
    m = re.search(rf'<meta[^>]*property=[\"\']{prop}[\"\'][^>]*content=[\"\'](.*?)[\"\']', html, re.IGNORECASE)
    if not m:
        m = re.search(rf'<meta[^>]*content=[\"\'](.*?)[\"\'][^>]*property=[\"\']{prop}[\"\']', html, re.IGNORECASE)
    if m:
        print(f"{prop}: {m.group(1)}")

# Search for variant 55629080068482
for m in re.finditer(r'55629080068482', html):
    start = max(0, m.start() - 250)
    end = min(len(html), m.end() + 350)
    print("\n--- Variant 55629080068482 Context ---")
    print(html[start:end])
    break

# JSON-LD
scripts = re.findall(r'<script[^>]*type=[\"\']application/ld\+json[\"\'][^>]*>(.*?)</script>', html, re.DOTALL | re.IGNORECASE)
for s in scripts:
    try:
        data = json.loads(s.strip())
        if isinstance(data, dict) and data.get('@type') in ['Product', 'IndividualProduct', 'ProductGroup']:
            print("\n--- JSON-LD Object ---")
            print("Name:", data.get('name'))
            print("Description:", data.get('description'))
            print("Offers:", str(data.get('offers'))[:300])
    except:
        pass

# Search for dimensions / specs in text
print("\n--- Spec Lines ---")
for line in html.splitlines():
    clean = re.sub(r'<[^>]+>', ' ', line).strip()
    clean = ' '.join(clean.split())
    if any(k in clean.lower() for k in ['altura', 'largura', 'comprimento', 'profundidade', 'assento', 'cm', 'medidas', 'dimensões', 'dimensoes', 'aura', 'metal', 'madeira', 'tecido']):
        if len(clean) < 180 and len(clean) > 5 and any(c.isdigit() for c in clean):
            print("  ", clean[:140])

# Find images of Aura chair
imgs = set(re.findall(r'https://[^\"\'<>\s]+\.(?:jpg|png|webp)', html))
aura_imgs = [i for i in imgs if any(k in i.lower() for k in ['aura', 'silla', 'cadeira'])]
print(f"\nFound {len(aura_imgs)} chair images:")
for img in sorted(aura_imgs)[:10]:
    print("  ", img)
    fname = os.path.basename(img.split('?')[0])
    out_path = os.path.join('scratch', 'northdeco_' + fname)
    if not os.path.exists(out_path):
        try:
            req = urllib.request.Request(img, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as resp, open(out_path, 'wb') as out:
                out.write(resp.read())
            print(f"    Saved {out_path} ({os.path.getsize(out_path)} bytes)")
        except Exception as e:
            print("    Error downloading:", e)
