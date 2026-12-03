import fitz
from PIL import Image, ImageDraw, ImageFont

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Render the entire apartment with high detail
# Page dimensions
print("Page rect:", page.rect)

# Clip around entrance and corridor
# Let's render area with scale 4x
rect = fitz.Rect(200, 320, 390, 480)
mat = fitz.Matrix(4, 4)
pix = page.get_pixmap(matrix=mat, clip=rect)
img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

# Save image
img.save("scratch/hallway_detailed_4x.png")
print("Saved scratch/hallway_detailed_4x.png with size", img.size)
