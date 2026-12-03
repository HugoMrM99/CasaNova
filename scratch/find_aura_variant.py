# scratch/find_aura_variant.py
import sys
sys.stdout.reconfigure(encoding='utf-8')
import re
import json
import urllib.request
import os

with open('scratch/northdeco_aura.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Look for shopify product object
m = re.search(r'var meta\s*=\s*(\{.*?\});', html, re.DOTALL)
if not m:
    m = re.search(r'\"variants\"\s*:\s*(\[.*?\])\s*,\s*\"images\"', html, re.DOTALL)
    if m:
        vars_data = json.loads(m.group(1))
        print(f"Found {len(vars_data)} variants:")
        for v in vars_data:
            print(f"ID: {v.get('id')} | Title: {v.get('title')} | Option1: {v.get('option1')} | Option2: {v.get('option2')} | SKU: {v.get('sku')}")
            if str(v.get('id')) == '55629080068482':
                print(">>> SELECTED VARIANT:", json.dumps(v, indent=2))

# Also search for images with 55629080068482 in alt or data
imgs = re.findall(r'<img[^>]+>', html)
print(f"\nTotal img tags: {len(imgs)}")
for img in imgs:
    if '55629080068482' in img:
        print("IMG TAG:", img[:200])
        # extract src
        src = re.search(r'src=[\"\'](.*?)[\"\']', img)
        if not src:
            src = re.search(r'srcset=[\"\'](.*?)[\"\']', img)
        if src:
            url = src.group(1).split(',')[0].split(' ')[0]
            if url.startswith('//'):
                url = 'https:' + url
            print("  URL:", url)
            fname = os.path.basename(url.split('?')[0])
            out_path = os.path.join('scratch', 'aura_' + fname)
            if not os.path.exists(out_path):
                try:
                    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                    with urllib.request.urlopen(req) as resp, open(out_path, 'wb') as out:
                        out.write(resp.read())
                    print(f"  Downloaded {out_path} ({os.path.getsize(out_path)} bytes)")
                except Exception as e:
                    print("  Download error:", e)

# Also check for seat height (altura do assento)
for line in html.splitlines():
    if any(k in line.lower() for k in ['assento', 'altura assento', 'altura do assento', 'profundidade assento', 'peso']):
        clean = re.sub(r'<[^>]+>', ' ', line).strip()
        clean = ' '.join(clean.split())
        if clean and len(clean) < 120 and any(c.isdigit() for c in clean):
            print("Seat spec line:", clean)
