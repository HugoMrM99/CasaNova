import fitz
from PIL import Image

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Hallway crop in high resolution (600 dpi)
rect = fitz.Rect(265, 315, 355, 415)
pix = page.get_pixmap(clip=rect, dpi=600)
pix.save('scratch/hallway_highres_600dpi.png')
print('Saved hallway_highres_600dpi.png', pix.width, pix.height)
