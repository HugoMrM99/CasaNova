import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect the drawings in the entrance area:
# In the blueprint:
# Where is the entrance door?
# The entrance door is at y ~ 417 to 444, x ~ 372.5
# As you enter through this door, you enter the entrance hall.
# Looking at the plant:
# What walls exist between the entrance hall (x=300..372, y=390..450) and the Sala / Corredor?

print("=== DRAWINGS IN ENTRANCE HALL ===")
rect = fitz.Rect(260, 370, 380, 460)
for d in page.get_drawings():
    r = d['rect']
    if rect.intersects(r):
        for it in d['items']:
            if it[0] == 'l':
                p1, p2 = it[1], it[2]
                dx, dy = abs(p2.x - p1.x), abs(p2.y - p1.y)
                if dx > 1 or dy > 1:
                    print(f"L: ({p1.x:.1f}, {p1.y:.1f}) -> ({p2.x:.1f}, {p2.y:.1f}), dx={dx:.1f}, dy={dy:.1f}, col={d.get('color')}, fill={d.get('fill')}")
            elif it[0] == 're':
                print(f"RE: {it[1]}, col={d.get('color')}, fill={d.get('fill')}")
