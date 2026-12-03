import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's search all texts in this region:
rect = fitz.Rect(250, 300, 370, 420)
for b in page.get_text('words'):
    if rect.contains(fitz.Point(b[0], b[1])):
        print(f"{b[4]} at ({b[0]:.1f}, {b[1]:.1f})")
