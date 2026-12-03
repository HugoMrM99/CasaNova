import fitz
from PIL import Image, ImageDraw, ImageFont

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Render the entrance and corridor at high resolution
rect = fitz.Rect(230, 310, 390, 470)
scale = 5.0
mat = fitz.Matrix(scale, scale)
pix = page.get_pixmap(matrix=mat, clip=rect)
img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

draw = ImageDraw.Draw(img)

# Let's draw text labels and highlight features
for b in page.get_text('words'):
    if rect.contains(fitz.Point(b[0], b[1])):
        x = (b[0] - rect.x0) * scale
        y = (b[1] - rect.y0) * scale
        draw.text((x, y), b[4], fill="red")

img.save("scratch/annotated_entrance_corridor_highres.png")
print("Saved scratch/annotated_entrance_corridor_highres.png")
