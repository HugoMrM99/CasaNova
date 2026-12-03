import numpy as np
from PIL import Image

for name in ['corredor_1.jpeg', 'corredor_2.jpeg', 'corredor_3.jpeg', 'entrada.jpeg']:
    im = Image.open('Fotos/' + name)
    arr = np.array(im)
    print(f"=== {name} ({im.size}) ===")
    # Print mean RGB
    print("Mean RGB:", arr.mean(axis=(0,1)))
