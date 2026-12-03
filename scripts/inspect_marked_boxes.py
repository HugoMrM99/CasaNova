import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

boxes = [
    ("Box 1 (y=330 to 345, Z~5.5m)", fitz.Rect(270, 330, 305, 345)),
    ("Box 2 (y=375 to 395, Z~7.1m)", fitz.Rect(285, 375, 305, 395)),
    ("Box 3 (y=390 to 405, Z~7.7m)", fitz.Rect(330, 390, 345, 405))
]

for name, r in boxes:
    print(f"\n=== {name} ===")
    for it in page.get_drawings():
        if r.intersects(it['rect']):
            for item in it['items']:
                if item[0] == 'l':
                    p1, p2 = item[1], item[2]
                    L = ((p2.x-p1.x)**2 + (p2.y-p1.y)**2)**0.5
                    if L > 2.0:
                        print(f"  Line ({p1.x:.1f}, {p1.y:.1f}) -> ({p2.x:.1f}, {p2.y:.1f}), L={L:.1f}")
                elif item[0] == 'c':
                    print(f"  Curve")
