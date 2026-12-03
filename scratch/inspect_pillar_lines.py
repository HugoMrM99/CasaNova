import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect the lines/rectangles around the pillar and kitchen furniture
# X in [330, 390], Y in [440, 500]
drawings = page.get_drawings()
for d in drawings:
    r = d['rect']
    if 335 <= r.x0 <= 385 and 445 <= r.y0 <= 505:
        # Check items
        items = d.get('items', [])
        for item in items:
            if item[0] in ('l', 're'):
                print(f'item: {item} rect: ({r.x0:.2f}, {r.y0:.2f}, {r.x1:.2f}, {r.y1:.2f}) fill: {d.get("fill")}')
