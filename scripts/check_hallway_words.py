import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect the text and drawings in the hallway:
# Let's check text anywhere between y=300 and 420, x=250 and 380
print("Text in hallway:")
for b in page.get_text('words'):
    if 250 <= b[0] <= 380 and 300 <= b[1] <= 420:
        print(f"  {b[4]:15} at ({b[0]:.1f}, {b[1]:.1f})")
