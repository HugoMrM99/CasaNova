from PIL import Image
import numpy as np

im1 = Image.open('scratch/small_corredor_1.jpg')
arr1 = np.array(im1)
print("Corredor 1 horizontal profile at eye level (y=150):")
for x in range(0, 400, 20):
    rgb = tuple(int(c) for c in arr1[150, x, :3])
    print(f"x={x:3d}: {rgb}")
