import fitz
from PIL import Image

# Let's inspect the blueprint:
# Let's render the corridor at 400 dpi with labels
doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Corridor bounding box in PDF
# x from 260 to 360, y from 300 to 415
rect = fitz.Rect(260, 300, 360, 415)
pix = page.get_pixmap(clip=rect, dpi=400)
pix.save('scratch/corridor_complete_blueprint.png')
print("Saved corridor_complete_blueprint.png:", pix.width, pix.height)
