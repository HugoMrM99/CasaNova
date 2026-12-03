# Let's inspect the photos corredor_1, corredor_2, corredor_3
# We can check colors and regions in corredor_1, 2, 3
from PIL import Image
import numpy as np

for name in ['corredor_1.jpeg', 'corredor_2.jpeg', 'corredor_3.jpeg']:
    im = Image.open('Fotos/' + name)
    print(f"=== {name} ===")
    # Divide into 3x3 grid and print average RGB
    w, h = im.size
    for gy in range(3):
        row = []
        for gx in range(3):
            crop = im.crop((gx*w//3, gy*h//3, (gx+1)*w//3, (gy+1)*h//3))
            arr = np.array(crop)
            mean_rgb = tuple(int(x) for x in arr.mean(axis=(0,1))[:3])
            row.append(f"{mean_rgb}")
        print("  " + " | ".join(row))
