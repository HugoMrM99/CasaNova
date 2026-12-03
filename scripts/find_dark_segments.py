from PIL import Image
import numpy as np

im = Image.open('scratch/hallway_highres_600dpi.png').convert('L')
arr = np.array(im)
h, w = arr.shape

# Threshold for lines/walls:
dark = (arr < 100)

# Sum across columns and rows to find horizontal and vertical wall segments
h_proj = np.sum(dark, axis=1) # horizontal lines
v_proj = np.sum(dark, axis=0) # vertical lines

print(f"Image size: {w} x {h}")
# Find peaks in h_proj and v_proj
for row in range(0, h, 20):
    val = np.sum(dark[row:row+20, :])
    if val > 500:
        print(f"Row {row}-{row+20}: {val} dark pixels")
