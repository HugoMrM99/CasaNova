# scratch/find_variant.py
import re
import json

with open('scratch/gatopreto_sofa.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Look for all occurrences of 57472641663302
for m in re.finditer(r'57472641663302', html):
    start = max(0, m.start() - 250)
    end = min(len(html), m.end() + 400)
    print("MATCH AT", m.start())
    print(html[start:end])
    print("="*50)

# Also search for "variants" JSON arrays
for m in re.finditer(r'\"variants\"\s*:\s*(\[.*?\])\s*,\s*\"images\"', html, re.DOTALL):
    try:
        variants = json.loads(m.group(1))
        print(f"Found {len(variants)} variants in shopify object:")
        for v in variants:
            print(f"ID: {v.get('id')}, title: {v.get('title')}, name: {v.get('name')}, public_title: {v.get('public_title')}, options: {v.get('options')}")
            if str(v.get('id')) == '57472641663302':
                print(">>> SELECTED VARIANT DETAILS:", json.dumps(v, indent=2))
    except Exception as e:
        print("Error parsing variants JSON:", e)

# Also search for dimensions in the html text
for line in html.splitlines():
    if any(k in line.lower() for k in ['271', '160', 'dimens', 'altura', 'largura', 'profundidade', 'keen', 'bamboo', 'verde', 'taupe', 'cinza', 'bege']):
        if len(line.strip()) < 250 and len(line.strip()) > 10:
            print("INFO LINE:", line.strip())
