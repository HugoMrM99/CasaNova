import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Rect around FRIG. LIVRE in blueprint
rect = fitz.Rect(330, 450, 380, 500)
for w in page.get_text('words'):
    if rect.contains(fitz.Point(w[0], w[1])):
        print(f"Word: {w[4]} at ({w[0]:.2f}, {w[1]:.2f})")

print("\nDrawings around FRIG LIVRE:")
for d in page.get_drawings():
    if rect.intersects(d['rect']):
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                dx, dy = p2.x - p1.x, p2.y - p1.y
                L = (dx*dx + dy*dy)**0.5
                if L > 10:
                    print(f"Line ({p1.x:.2f}, {p1.y:.2f}) -> ({p2.x:.2f}, {p2.y:.2f}), L={L:.2f}")
