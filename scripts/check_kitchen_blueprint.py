import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Rect around kitchen door and North wall
rect = fitz.Rect(280, 430, 385, 490)
drawings = page.get_drawings()

print("Kitchen North wall drawings:")
for d in drawings:
    if rect.intersects(d['rect']):
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                dx, dy = p2.x - p1.x, p2.y - p1.y
                L = (dx*dx + dy*dy)**0.5
                if L > 5:
                    print(f"Line ({p1.x:.2f}, {p1.y:.2f}) -> ({p2.x:.2f}, {p2.y:.2f}), L={L:.2f}")
