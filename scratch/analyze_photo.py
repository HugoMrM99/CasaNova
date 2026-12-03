from PIL import Image
import numpy as np

im = Image.open('Fotos/cozinha_2.jpeg')
arr = np.array(im)
h, w, c = arr.shape
print(f'h={h}, w={w}')

# Let us find where dark objects (like oven glass) are in the image:
# Oven glass is typically very dark compared to white cabinets (lacado branco).
# Let's find regions with low R, G, B in the left-to-center area:
gray = np.mean(arr, axis=2)
# Find bounding boxes of dark regions
dark_pixels = (gray < 50) & (arr[:, :, 0] < 50)
print('Percentage of very dark pixels:', np.mean(dark_pixels) * 100)

# Let's save an image highlighting dark pixels
dark_img = Image.fromarray((dark_pixels * 255).astype(np.uint8))
dark_img.save('scratch/cozinha2_dark_pixels.png')
print('Saved dark_pixels mask')
