import fitz
from PIL import Image, ImageDraw

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Rect around corridor
rect = fitz.Rect(260, 310, 360, 415)
pix = page.get_pixmap(clip=rect, dpi=400)
img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
draw = ImageDraw.Draw(img)

# Let's draw bounding boxes around the clean lines we found
scale = 400.0 / 72.0
# Let's inspect the two little walls
# Where are short vertical or horizontal walls that stick out into the corridor?
# Let's see:
# 1) Near y=334-338 (Z ~ 5.5m):
# (276.7, 333.5) to (276.7, 338.0) and (301.6, 334.3) to (302.2, 338.3)
# 2) Near y=380-385 (Z ~ 7.1m):
# (291.1, 379.7) to (296.2, 384.4)
# 3) Near y=396-401 (Z ~ 7.7m):
# (338.5, 396.7) to (339.1, 401.8)

# Let's draw red rectangles around these three regions
for r_box in [
    (270, 330, 305, 345),
    (285, 375, 305, 395),
    (330, 390, 345, 405)
]:
    x0 = (r_box[0] - 260) * scale
    y0 = (r_box[1] - 310) * scale
    x1 = (r_box[2] - 260) * scale
    y1 = (r_box[3] - 310) * scale
    draw.rectangle([x0, y0, x1, y1], outline=(255, 0, 0), width=3)

img.save('scratch/corridor_marked_features.png')
print("Saved corridor_marked_features.png")
