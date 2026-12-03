import sys, os
from PIL import Image

for f in ['corredor_1.jpeg', 'corredor_2.jpeg', 'corredor_3.jpeg']:
    path = os.path.join('Fotos', f)
    im = Image.open(path)
    print(f, im.size)
