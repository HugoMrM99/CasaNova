import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

drawings = page.get_drawings()
rect = fitz.Rect(240, 350, 390, 470)

for d in drawings:
    r = d['rect']
    if rect.intersects(r):
        rx0, ry0, rx1, ry1 = round(r.x0, 1), round(r.y0, 1), round(r.x1, 1), round(r.y1, 1)
        dx = round(rx1 - rx0, 1)
        dy = round(ry1 - ry0, 1)
        # walls typically have stroke/fill and specific size
        if (dx > 2 or dy > 2) and dx < 150 and dy < 150:
            col = d.get('color')
            fill = d.get('fill')
            # Check if items contain lines or rect
            print(f"Rect: [{rx0:5.1f}, {ry0:5.1f}, {rx1:5.1f}, {ry1:5.1f}] | size: {dx:5.1f} x {dy:5.1f} | col={col} | fill={fill}")
