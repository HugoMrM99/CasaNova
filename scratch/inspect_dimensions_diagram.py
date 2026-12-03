# scratch/inspect_dimensions_diagram.py
from PIL import Image
import os

img_path = 'scratch/keen-medidas-verde-bamboo.webp'
im = Image.open(img_path)
print("Dimensions image format:", im.format, "size:", im.size)
im.save('scratch/keen_medidas.png')
print("Saved scratch/keen_medidas.png")

# Let's check other keen images as well
for f in os.listdir('scratch'):
    if 'keen' in f.lower() and f.endswith(('.png', '.webp', '.jpg')):
        fp = os.path.join('scratch', f)
        print(f"File: {f}, size: {os.path.getsize(fp)}")
