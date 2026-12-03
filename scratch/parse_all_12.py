import re

with open('comparador_eletrodomesticos.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's extract the objects between line 2200 and 2530
fridge_ids = [
    'fridge-lg-inverter',
    'fridge-bosch-kgn39',
    'fridge-samsung-spacemax',
    'fridge-haier-3d',
    'fridge-balay-3kfe',
    'fridge-hisense-rb390',
    'fridge-haier-hcr79',
    'fridge-lg-gsle91',
    'fridge-bosch-kgp86',
    'fridge-siemens-kf96',
    'fridge-samsung-rf48',
    'fridge-samsung-rf59'
]

for fid in fridge_ids:
    idx = text.find(f"id: '{fid}'")
    if idx == -1:
        print(f"Not found: {fid}")
        continue
    # grab 1500 chars
    chunk = text[idx:idx+1200]
    # find closing brace before next id or products end
    end_idx = chunk.find("},\n      {")
    if end_idx != -1:
        chunk = chunk[:end_idx]
    print("="*60)
    print(f"ID: {fid}")
    for line in chunk.split('\n'):
        if any(k in line for k in ['title:', 'subtitle:', 'specs:']):
            print(" ", line.strip())
        elif '    \'' in line or '      \'' in line:
            print("   *", line.strip())
