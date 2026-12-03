from PIL import Image
import numpy as np

im = Image.open('Fotos/cozinha_2.jpeg')
arr = np.array(im)

# Let's find the bounding box of the dark oven area in slice 0 and 1
mask = (arr[:, :600, 0] < 50) & (arr[:, :600, 1] < 50) & (arr[:, :600, 2] < 50)
ys, xs = np.where(mask)
if len(xs) > 0:
    min_x, max_x = np.min(xs), np.max(xs)
    min_y, max_y = np.min(ys), np.max(ys)
    print(f'Dark area bbox: X=[{min_x}, {max_x}], Y=[{min_y}, {max_y}]')
    im.crop((max(0, min_x - 50), max(0, min_y - 50), min(1600, max_x + 50), min(1205, max_y + 50))).save('scratch/oven_crop.jpg')
    print('Saved oven_crop.jpg')
