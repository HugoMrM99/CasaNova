import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect the blueprint lines in the corridor:
# In the blueprint, where are the walls of the corridor?
# Let's find all lines with fill or stroke that are walls (line width >= 1 or black rectangles)
rect = fitz.Rect(260, 310, 360, 410)
for d in page.get_drawings():
    if rect.intersects(d['rect']):
        # If it has fill or black stroke
        items = d['items']
        for it in items:
            if it[0] == 're':
                r = it[1]
                if r.width > 2 and r.height > 2:
                    print(f"Rect wall: {r} (w={r.width:.1f}, h={r.height:.1f})")
            elif it[0] == 'l':
                p1, p2 = it[1], it[2]
                L = ((p2.x-p1.x)**2 + (p2.y-p1.y)**2)**0.5
                # Check lines that define wall thickness or ends
                if 2 < L < 15:
                    print(f"Short line: ({p1.x:.1f}, {p1.y:.1f}) -> ({p2.x:.1f}, {p2.y:.1f}), L={L:.1f}")
