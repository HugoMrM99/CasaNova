import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect the text or annotations in the hallway:
# Let's see what is inside the hallway in the blueprint:
rect = fitz.Rect(260, 310, 360, 415)
for b in page.get_text('blocks'):
    if rect.intersects(fitz.Rect(b[:4])):
        print(f"Block: {b[4].strip()!r} at {b[:4]}")
