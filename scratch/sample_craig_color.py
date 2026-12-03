# scratch/sample_craig_color.py
from PIL import Image

im = Image.open('scratch/MEDIDAS_CRAIG_G8231.png').convert('RGB')
# sample cushion points
points = [
    (500, 420),
    (700, 420),
    (900, 420),
    (1100, 420),
    (400, 580),
    (1300, 530),
]

for x, y in points:
    c = im.getpixel((x, y))
    print(f"Point ({x}, {y}): RGB {c} -> #{c[0]:02X}{c[1]:02X}{c[2]:02X}")

# crop a clean area
crop = im.crop((600, 400, 800, 460))
pixels = list(crop.getdata())
avg = tuple(sum(p[i] for p in pixels)//len(pixels) for i in range(3))
print(f"Average Craig green color: RGB {avg} -> #{avg[0]:02X}{avg[1]:02X}{avg[2]:02X}")
