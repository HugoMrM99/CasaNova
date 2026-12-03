import numpy as np
from PIL import Image

# Let's inspect the photos:
# We have small_corredor_1.jpeg.png, small_corredor_2.jpeg.png, small_corredor_3.jpeg.png
# Let's see what each shows by analyzing the scene:
for f in ['corredor_1.jpeg', 'corredor_2.jpeg', 'corredor_3.jpeg']:
    im = Image.open('Fotos/' + f)
    w, h = im.size
    print(f"{f}: size {w}x{h}")
