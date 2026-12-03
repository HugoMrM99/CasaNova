# scratch/inspect_keen_sofa.py
import re
import json
import urllib.request
from PIL import Image

with open('scratch/gatopreto_sofa.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find all occurrences of specifications, dimensions, materials, color
# Look for table or dl or list of specs
specs = re.findall(r'<tr[^>]*>.*?</tr>', html, re.DOTALL | re.IGNORECASE)
print(f"Found {len(specs)} table rows.")
for r in specs[:20]:
    # strip tags
    clean = re.sub(r'<[^>]+>', ' ', r).strip()
    clean = ' '.join(clean.split())
    if clean:
        print("Spec row:", clean)

# Also search for accordion content or product details
blocks = re.findall(r'<div[^>]*class=[\"\'][^\"\']*product-specs[^\"\']*[\"\'][^>]*>(.*?)</div>', html, re.DOTALL | re.IGNORECASE)
print(f"Found {len(blocks)} product-specs blocks.")

# Search for dimensions patterns like 271, 160, 98, cm
for line in html.splitlines():
    if any(k in line.lower() for k in ['271', '160', '98', 'profundidade', 'largura', 'altura', 'bamboo']):
        clean = re.sub(r'<[^>]+>', ' ', line).strip()
        clean = ' '.join(clean.split())
        if clean and len(clean) < 150 and any(c.isdigit() for c in clean):
            print("Dim/Spec line:", clean)

# Download image
img_url = 'https://gatopreto.com/cdn/shop/files/sofa-chaise-longue-com-arrumacao-keen-1503564.webp?v=1791567195'
img_path = 'scratch/keen_sofa_bamboo.webp'
try:
    req = urllib.request.Request(img_url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as resp, open(img_path, 'wb') as out:
        out.write(resp.read())
    print("Downloaded image successfully to", img_path)
    
    # Convert to png so we can inspect
    im = Image.open(img_path)
    print("Image size:", im.size, "mode:", im.mode)
    im.save('scratch/keen_sofa_bamboo.png')
    
    # Get dominant colors
    im_rgb = im.convert('RGB')
    # sample central area of sofa
    w, h = im_rgb.size
    colors = im_rgb.getcolors(maxcolors=w*h)
    # let's crop the sofa body (center of image)
    sofa_crop = im_rgb.crop((int(w*0.3), int(h*0.4), int(w*0.7), int(h*0.7)))
    sofa_crop.save('scratch/sofa_crop.png')
    # sample average color in crop
    pixels = list(sofa_crop.getdata())
    avg_r = sum(p[0] for p in pixels) // len(pixels)
    avg_g = sum(p[1] for p in pixels) // len(pixels)
    avg_b = sum(p[2] for p in pixels) // len(pixels)
    print(f"Average sofa color (RGB): ({avg_r}, {avg_g}, {avg_b}) -> #{avg_r:02X}{avg_g:02X}{avg_b:02X}")

except Exception as e:
    print("Error with image:", e)
