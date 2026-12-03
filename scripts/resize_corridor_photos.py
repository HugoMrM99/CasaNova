# Let's inspect corredor_2.jpeg and corredor_1.jpeg
# We can do horizontal and vertical edge profiling to see where the doorway/opening is
from PIL import Image
import numpy as np

im2 = Image.open('Fotos/corredor_2.jpeg')
w, h = im2.size
# Crop center of corredor_2: looking from corridor into the living room
# What do we see on the left and right?
im2.resize((400, 300)).save('scratch/small_corredor_2.jpg')

im1 = Image.open('Fotos/corredor_1.jpeg')
im1.resize((400, 300)).save('scratch/small_corredor_1.jpg')

im3 = Image.open('Fotos/corredor_3.jpeg')
im3.resize((400, 300)).save('scratch/small_corredor_3.jpg')
print("Resized all 3 corridor photos")
