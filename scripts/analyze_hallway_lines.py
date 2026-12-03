import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

rect = fitz.Rect(260, 310, 350, 420)
drawings = page.get_drawings()

lines = []
for d in drawings:
    if rect.intersects(d['rect']):
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                lines.append((p1, p2))

print(f"Found {len(lines)} lines in hallway zoom")
# Find vertical and horizontal lines
v_lines = []
h_lines = []
for p1, p2 in lines:
    if abs(p1.x - p2.x) < 0.5 and abs(p1.y - p2.y) > 4:
        v_lines.append((p1.x, min(p1.y, p2.y), max(p1.y, p2.y)))
    elif abs(p1.y - p2.y) < 0.5 and abs(p1.x - p2.x) > 4:
        h_lines.append((p1.y, min(p1.x, p2.x), max(p1.x, p2.x)))

print("Vertical lines:")
for x, y1, y2 in sorted(set((round(x,1), round(y1,1), round(y2,1)) for x, y1, y2 in v_lines)):
    print(f"  x={x}: y={y1} -> {y2} (len={y2-y1})")

print("Horizontal lines:")
for y, x1, x2 in sorted(set((round(y,1), round(x1,1), round(x2,1)) for y, x1, x2 in h_lines)):
    print(f"  y={y}: x={x1} -> {x2} (len={x2-x1})")
