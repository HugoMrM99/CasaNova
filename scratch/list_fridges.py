import re

with open('comparador_eletrodomesticos.html', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('const products = [')
end = text.find('let currentCategory = \'all\';')
js_block = text[start:end]

# split by { id:
parts = js_block.split("{")
print(f"Total parts: {len(parts)}")

fridges = []
for p in parts:
    if "'fridge'" in p or '"fridge"' in p:
        id_m = re.search(r"id:\s*['\"]([^'\"]+)['\"]", p)
        title_m = re.search(r"title:\s*['\"]([^'\"]+)['\"]", p)
        subtitle_m = re.search(r"subtitle:\s*['\"]([^'\"]+)['\"]", p)
        specs_m = re.findall(r"'(.*?)'", p)
        
        fridges.append({
            'id': id_m.group(1) if id_m else '?',
            'title': title_m.group(1) if title_m else '?',
            'subtitle': subtitle_m.group(1) if subtitle_m else '?',
            'raw': p
        })

print(f"Found {len(fridges)} fridges:")
for i, fr in enumerate(fridges, 1):
    print(f"\n{i}. ID: {fr['id']}")
    print(f"   Title: {fr['title']}")
    print(f"   Subtitle: {fr['subtitle']}")
