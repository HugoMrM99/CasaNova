import fitz
from PIL import Image, ImageDraw

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Render the hallway area with a red grid
rect = fitz.Rect(250, 300, 370, 420)
pix = page.get_pixmap(clip=rect, dpi=300)
img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)

draw = ImageDraw.Draw(img)
# Draw grid every 20 pt
# The rect width is 120 pt, height is 120 pt
# Scale in pixels = 300/72 = 4.1667 px/pt
scale = 300 / 72.0

for x in range(260, 370, 20):
    px = (x - 250) * scale
    draw.line([(px, 0), (px, pix.height)], fill=(200, 200, 255), width=1)
    draw.text((px + 2, 5), f"x={x}", fill=(0, 0, 255))

for y in range(310, 420, 20):
    py = (y - 300) * scale
    draw.line([(0, py), (pix.width, py)], fill=(200, 200, 255), width=1)
    draw.text((5, py + 2), f"y={y}", fill=(0, 0, 255))

img.save('scratch/annotated_hallway.png')
print("Saved annotated_hallway.png")
