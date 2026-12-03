import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's measure:
# West outer wall of apartment
# Divisoria living room / kitchen
# East wall of kitchen
for d in page.get_drawings():
    r = d['rect']
    # Check vertical lines spanning Y in [380, 500]
    for item in d.get('items', []):
        if item[0] == 'l':
            p1, p2 = item[1], item[2]
            if abs(p1.x - p2.x) < 0.5 and abs(p1.y - p2.y) > 80:
                if 140 <= p1.x <= 440 and (380 <= p1.y <= 500 or 380 <= p2.y <= 500):
                    print(f'Vertical wall at X = {p1.x:.2f}, Y = [{min(p1.y, p2.y):.1f}, {max(p1.y, p2.y):.1f}]')
