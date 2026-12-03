import fitz
from PIL import Image

# Let's inspect the photos:
# We have small_corredor_1.jpeg.png, etc.
# Let's write an image analysis script to crop and check features
im1 = Image.open('scratch/small_corredor_1.jpeg.png')
im2 = Image.open('scratch/small_corredor_2.jpeg.png')
im3 = Image.open('scratch/small_corredor_3.jpeg.png')
print("Loaded images:", im1.size, im2.size, im3.size)
