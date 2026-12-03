import sys
from PIL import Image

# Let's inspect corredor_1, corredor_2, corredor_3
# What do they depict?
# Let's see: in corredor_1.jpeg, what is shown?
im1 = Image.open('Fotos/corredor_1.jpeg')
im2 = Image.open('Fotos/corredor_2.jpeg')
im3 = Image.open('Fotos/corredor_3.jpeg')

print("Corredor 1:", im1.size)
print("Corredor 2:", im2.size)
print("Corredor 3:", im3.size)
