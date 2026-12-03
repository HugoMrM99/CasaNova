import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's find the bounding box of the apartment in the PDF:
# IS01 is at x=194, Sala is at x=165
# Suite is at x=239
# Cozinha is at x=305 to 372
# Quarto 2 is at x=344 to 374

# Let's find lines representing the perimeter
drawings = page.get_drawings()
print(f"Total drawings: {len(drawings)}")

# Let's find long vertical and horizontal lines across the apartment
lines = []
for d in drawings:
    for it in d['items']:
        if it[0] == 'l':
            p1, p2 = it[1], it[2]
            dx, dy = p2.x - p1.x, p2.y - p1.y
            L = (dx*dx + dy*dy)**0.5
            if L > 100:
                lines.append((p1, p2, L))

print(f"Long lines (>100 pt): {len(lines)}")
for p1, p2, L in lines:
    print(f"({p1.x:.1f}, {p1.y:.1f}) -> ({p2.x:.1f}, {p2.y:.1f}), L={L:.1f}")
