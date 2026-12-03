import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Rect on the East side of the corridor:
# x=330 to 420, y=290 to 410
rect = fitz.Rect(320, 290, 420, 420)
for w in page.get_text('words'):
    if rect.contains(fitz.Point(w[0], w[1])):
        print(f"Word: {w[4]} at ({w[0]:.2f}, {w[1]:.2f})")

print("\nDrawings in rect:")
for d in page.get_drawings():
    if rect.intersects(d['rect']):
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                L = ((p2.x-p1.x)**2 + (p2.y-p1.y)**2)**0.5
                if L > 10:
                    print(f"Line ({p1.x:.1f}, {p1.y:.1f}) -> ({p2.x:.1f}, {p2.y:.1f}), L={L:.1f}")
