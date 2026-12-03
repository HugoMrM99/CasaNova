import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

rect = fitz.Rect(260, 300, 360, 415)
drawings = page.get_drawings()

# Non-hatched lines:
clean_lines = []
for d in drawings:
    if rect.intersects(d['rect']):
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                dx = p2.x - p1.x
                dy = p2.y - p1.y
                L = (dx*dx + dy*dy)**0.5
                # Hatched lines have abs(abs(dx)-abs(dy)) close to 0 and L ~ 4.4
                if abs(abs(dx) - abs(dy)) < 0.2 and 4.0 <= L <= 5.0:
                    continue
                if L > 2:
                    clean_lines.append((p1, p2, L))

print(f"Clean non-hatched lines: {len(clean_lines)}")
for p1, p2, L in sorted(clean_lines, key=lambda x: (x[0].y, x[0].x)):
    print(f"({p1.x:5.1f}, {p1.y:5.1f}) -> ({p2.x:5.1f}, {p2.y:5.1f}), L={L:4.1f}")
