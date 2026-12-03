import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Rect between entrance door and corridor
rect = fitz.Rect(275, 330, 340, 405)
for d in page.get_drawings():
    if rect.intersects(d['rect']):
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                dx, dy = p2.x - p1.x, p2.y - p1.y
                L = (dx*dx + dy*dy)**0.5
                if L > 3:
                    print(f"Line ({p1.x:.1f}, {p1.y:.1f}) -> ({p2.x:.1f}, {p2.y:.1f}), len={L:.1f}")
