import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect the drawings and lines in the hallway:
# Rect around corridor: (260, 310, 350, 420)
rect = fitz.Rect(260, 310, 350, 420)
pix = page.get_pixmap(clip=rect, dpi=400)
pix.save('scratch/blueprint_hallway_zoom.png')
print('Saved blueprint_hallway_zoom.png')
