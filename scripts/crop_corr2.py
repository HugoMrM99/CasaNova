from PIL import Image

# Let's inspect the dimensions and regions of view_corredor_2.jpg
im2 = Image.open('scratch/view_corredor_2.jpg')
print("Loaded view_corredor_2.jpg:", im2.size)

# In corredor_2.jpeg:
# Title is "Corredor para Sala" (Corridor to Living Room).
# That means the camera was in the corridor of the bedrooms, pointing towards the living room!
# What do we see in this photo?
# Let's save crops of left wall, right wall, ceiling, and floor
w, h = im2.size
im2.crop((0, 0, w//3, h)).save('scratch/corr2_left.jpg')
im2.crop((w//3, 0, 2*w//3, h)).save('scratch/corr2_center.jpg')
im2.crop((2*w//3, 0, w, h)).save('scratch/corr2_right.jpg')
print("Saved corr2 left, center, right crops")
