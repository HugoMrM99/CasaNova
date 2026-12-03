import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Rect around the corridor
rect = fitz.Rect(260, 300, 360, 415)
drawings = page.get_drawings()

# Print all filled paths or thick lines
for d in drawings:
    if rect.intersects(d['rect']):
        if d.get('fill') is not None or d.get('width', 0) > 1.0:
            print("Wall drawing:", d['rect'], "type:", [it[0] for it in d['items']])
