# Let's inspect the photos:
# In corredor_1.jpeg: what does it look like?
# In corredor_2.jpeg: what does it look like?
# Let's write an inspection script using PIL and numpy to describe where doors and walls are.
import numpy as np
from PIL import Image

im1 = Image.open('Fotos/corredor_1.jpeg')
im2 = Image.open('Fotos/corredor_2.jpeg')
im3 = Image.open('Fotos/corredor_3.jpeg')

print("Corredor 1 size:", im1.size)
print("Corredor 2 size:", im2.size)
print("Corredor 3 size:", im3.size)
