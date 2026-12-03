import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect all polygons and paths that have gray hatch (col ~ 0.596) or fill
# in the region between living room and entrance hall (y=370..430, x=240..380)

hatch_rects = []
for d in page.get_drawings():
    r = d['rect']
    if 240 <= r.x0 <= 380 and 370 <= r.y0 <= 430:
        col = d.get('color')
        fill = d.get('fill')
        if d.get('items'):
            hatch_rects.append((r, col, fill, len(d['items'])))

print(f"Total drawings in rect: {len(hatch_rects)}")
# Group into bounding boxes of contiguous hatch or stroke
for r, col, fill, count in hatch_rects:
    if count > 5: # likely a hatched area or complex outline
        print(f"BBox: [{r.x0:.1f}, {r.y0:.1f}, {r.x1:.1f}, {r.y1:.1f}], size: {r.width:.1f} x {r.height:.1f}, count={count}")
