import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect the hallway in detail:
# Between the hall (where entry door is) and the bedrooms corridor:
# In the model, the entrance door from the hall is at Z=7.20, X=5.60 to 6.45.
# The corridor to the bedrooms goes from Z=7.20 to Z=5.25.
# At Z=7.20, between the living room and the hallway:
# Let's inspect all text and annotations in this area:
rect = fitz.Rect(250, 320, 360, 420)
for b in page.get_text('blocks'):
    if rect.intersects(fitz.Rect(b[:4])):
        print(f"Block: {b[4].strip()!r} at {b[:4]}")
