import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect the drawings between Z=5.0 and 7.5 in the hallway
# In PDF, this is y=320 to 420, x=260 to 360
# Let's see what is drawn at Feature 1 & 2:
# (276.7, 334.3) to (277.3, 338.3) and (301.6, 334.3) to (302.2, 338.3)
# These are two small vertical lines!
# What is between them?
# Let's check lines near y=334-338, x=275-305:
rect = fitz.Rect(270, 330, 310, 345)
for d in page.get_drawings():
    if rect.intersects(d['rect']):
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                print(f"Line ({p1.x:.1f}, {p1.y:.1f}) -> ({p2.x:.1f}, {p2.y:.1f})")
            elif it[0] == 'c':
                print(f"Curve {it}")
