from PIL import Image
import numpy as np

im3 = Image.open('scratch/small_corredor_3.jpg')
arr3 = np.array(im3)
print("Corredor 3 horizontal profile at eye level (y=150):")
for x in range(0, 400, 20):
    rgb = tuple(int(c) for c in arr3[150, x, :3])
    print(f"x={x:3d}: {rgb}")
