import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect the hallway in detail
rect = fitz.Rect(260, 300, 360, 420)
drawings = page.get_drawings()

print("Analyzing drawings in rect:", rect)
for idx, d in enumerate(drawings):
    r = d['rect']
    if rect.intersects(r):
        fill = d.get('fill')
        color = d.get('color')
        # Check items
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                dx, dy = p2.x - p1.x, p2.y - p1.y
                L = (dx*dx + dy*dy)**0.5
                if L > 4:
                    print(f"L={L:5.1f} | ({p1.x:.1f}, {p1.y:.1f}) -> ({p2.x:.1f}, {p2.y:.1f})")
            elif it[0] == 're':
                r0 = it[1]
                print(f"RECT: ({r0.x0:.1f}, {r0.y0:.1f}) -> ({r0.x1:.1f}, {r0.y1:.1f}), w={r0.width:.1f}, h={r0.height:.1f}")
            elif it[0] == 'c': # curve
                print(f"CURVE: {it[1:]}")
