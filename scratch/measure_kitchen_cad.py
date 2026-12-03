import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's find the kitchen walls in the PDF
# Cozinha text is at (305.72, 459.67)
# Let's find all vertical lines in X in [250, 420], Y in [420, 600]
drawings = page.get_drawings()
v_lines = []
h_lines = []
for d in drawings:
    for item in d.get('items', []):
        if item[0] == 'l':
            p1, p2 = item[1], item[2]
            if abs(p1.x - p2.x) < 0.5 and abs(p1.y - p2.y) > 20:
                v_lines.append((p1.x, min(p1.y, p2.y), max(p1.y, p2.y)))
            elif abs(p1.y - p2.y) < 0.5 and abs(p1.x - p2.x) > 20:
                h_lines.append((p1.y, min(p1.x, p2.x), max(p1.x, p2.x)))

# Sort unique X coordinates of vertical lines in kitchen
print('--- Vertical lines in kitchen area ---')
v_xs = sorted(list(set([round(vl[0], 2) for vl in v_lines if 260 <= vl[0] <= 420])))
for x in v_xs:
    print(f'X = {x}')

print('\n--- Horizontal lines in kitchen area ---')
h_ys = sorted(list(set([round(hl[0], 2) for hl in h_lines if 420 <= hl[0] <= 600])))
for y in h_ys:
    print(f'Y = {y}')
