# scratch/sample_keen_color.py
from PIL import Image

im = Image.open('scratch/keen_medidas.png').convert('RGB')
# The sofa is in the lower-middle portion of the image (size 2000x1414)
# Let's sample a few points on the cushions and backrest:
sample_points = [
    (800, 700),  # backrest
    (1000, 600), # top headrest
    (700, 850),  # seat cushion
    (1400, 850), # chaise cushion
    (500, 800),  # armrest
]

for x, y in sample_points:
    c = im.getpixel((x, y))
    print(f"Point ({x}, {y}): RGB {c} -> #{c[0]:02X}{c[1]:02X}{c[2]:02X}")

# Let's also do a crop of the fabric:
crop = im.crop((700, 650, 950, 850))
pixels = list(crop.getdata())
avg = tuple(sum(p[i] for p in pixels)//len(pixels) for i in range(3))
print(f"Average fabric color in crop: RGB {avg} -> #{avg[0]:02X}{avg[1]:02X}{avg[2]:02X}")
