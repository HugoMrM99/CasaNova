# scratch/download_sofa_images.py
import re
import urllib.request
import os

with open('scratch/gatopreto_sofa.html', 'r', encoding='utf-8') as f:
    html = f.read()

# find all files in cdn/shop/files/sofa-chaise-longue-*
imgs = set(re.findall(r'//gatopreto\.com/cdn/shop/files/[^\"\'<>\s]+\.(?:jpg|png|webp)', html))
print(f"Found {len(imgs)} images:")
for img in sorted(imgs):
    fname = os.path.basename(img.split('?')[0])
    if 'keen' in fname.lower() or 'sofa' in fname.lower() or 'bamboo' in fname.lower():
        out_path = os.path.join('scratch', fname)
        if not os.path.exists(out_path):
            print(f"Downloading {img} -> {out_path}")
            try:
                req = urllib.request.Request('https:' + img, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req) as resp, open(out_path, 'wb') as out:
                    out.write(resp.read())
                print(f"  Saved {out_path} ({os.path.getsize(out_path)} bytes)")
            except Exception as e:
                print(f"  Error: {e}")
        else:
            print(f"Already exists: {out_path}")
