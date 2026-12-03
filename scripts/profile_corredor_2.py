from PIL import Image
import numpy as np

im2 = Image.open('scratch/small_corredor_2.jpg')
arr2 = np.array(im2)
# In corredor_2.jpeg (Corredor para Sala):
# Looking down the corridor towards the living room (South):
# What are the walls on left and right?
# Let's inspect horizontal lines across the image at y = 150 (eye level):
line = arr2[150, :, :]
# Print where it's dark or white or bright
# White walls usually have R>200, G>200, B>200
# Door openings or living room through opening might be different
print("Corredor 2 horizontal profile at eye level (y=150):")
for x in range(0, 400, 20):
    rgb = tuple(int(c) for c in arr2[150, x, :3])
    print(f"x={x:3d}: {rgb}")
