import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Box 2 in blueprint: x=280 to 305, y=375 to 395
rect = fitz.Rect(280, 375, 305, 395)
for d in page.get_drawings():
    if rect.intersects(d['rect']):
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                dx, dy = p2.x - p1.x, p2.y - p1.y
                L = (dx*dx + dy*dy)**0.5
                if not (abs(abs(dx)-abs(dy)) < 0.2 and 4.0 <= L <= 5.0):
                    print(f"Line ({p1.x:.2f}, {p1.y:.2f}) -> ({p2.x:.2f}, {p2.y:.2f}), L={L:.2f}")
