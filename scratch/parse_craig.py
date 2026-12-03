# scratch/parse_craig.py
import re
import json
import urllib.request
import os

with open('scratch/gatopreto_craig.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Title and meta
m_title = re.search(r'<title>(.*?)</title>', html, re.DOTALL | re.IGNORECASE)
if m_title:
    print("Page Title:", m_title.group(1).strip())

for prop in ['og:title', 'og:description', 'og:image']:
    m = re.search(rf'<meta[^>]*property=[\"\']{prop}[\"\'][^>]*content=[\"\'](.*?)[\"\']', html, re.IGNORECASE)
    if m:
        print(f"{prop}: {m.group(1)}")

# 2. Variant info for 56013506642246
for m in re.finditer(r'56013506642246', html):
    start = max(0, m.start() - 200)
    end = min(len(html), m.end() + 300)
    print("\n--- Variant 56013506642246 Context ---")
    print(html[start:end])
    break

# 3. Find all images
imgs = set(re.findall(r'//gatopreto\.com/cdn/shop/files/[^\"\'<>\s]+\.(?:jpg|png|webp)', html))
print(f"\nFound {len(imgs)} images:")
for img in sorted(imgs):
    fname = os.path.basename(img.split('?')[0])
    if any(k in fname.lower() for k in ['craig', 'pufe', '333', '209', 'medidas', 'dimens']):
        print(f"  {fname} -> {img}")
        out_path = os.path.join('scratch', fname)
        if not os.path.exists(out_path):
            try:
                req = urllib.request.Request('https:' + img, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req) as resp, open(out_path, 'wb') as out:
                    out.write(resp.read())
                print(f"    Downloaded {out_path} ({os.path.getsize(out_path)} bytes)")
            except Exception as e:
                print(f"    Error: {e}")

# 4. Search for dimensions and specs in text
print("\n--- Text specs ---")
for line in html.splitlines():
    if any(k in line.lower() for k in ['333', '209', '93', 'dimens', 'altura', 'largura', 'profundidade', 'pufe', 'craig', 'verde']):
        clean = re.sub(r'<[^>]+>', ' ', line).strip()
        clean = ' '.join(clean.split())
        if clean and len(clean) < 160 and any(c.isdigit() for c in clean):
            print("  ", clean[:120])
