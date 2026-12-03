import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect all vertical and horizontal lines in bedrooms area:
# X in [150, 440], Y in [150, 370]
drawings = page.get_drawings()
lines = []
for d in drawings:
    for item in d.get('items', []):
        if item[0] == 'l':
            p1, p2 = item[1], item[2]
            lines.append((p1.x, p1.y, p2.x, p2.y))

# Let's find vertical lines across the 3 bedrooms:
# Facade West wall, Divisoria 1, Divisoria 2, Facade East wall
print('--- VERTICAL WALL LINES IN BEDROOMS (Y in [180, 350]) ---')
v_walls = []
for x1, y1, x2, y2 in lines:
    if abs(x1 - x2) < 0.5 and abs(y1 - y2) > 50:
        if 150 <= x1 <= 440 and (180 <= y1 <= 350 or 180 <= y2 <= 350):
            v_walls.append(round(x1, 2))

v_walls = sorted(list(set(v_walls)))
for x in v_walls:
    print(f'X = {x}')
