import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect paths / lines around X in [320, 390], Y in [440, 520]
paths = page.get_drawings()
relevant_paths = []
for p in paths:
    r = p['rect']
    if 320 <= r.x0 <= 400 and 440 <= r.y0 <= 520:
        relevant_paths.append(p)

print(f'Found {len(relevant_paths)} paths in kitchen top-right')
for p in relevant_paths[:40]:
    r = p['rect']
    print(f'rect: ({r.x0:.2f}, {r.y0:.2f}, {r.x1:.2f}, {r.y1:.2f}) type: {p.get("type")} items: {len(p.get("items", []))}')
