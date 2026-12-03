from PIL import Image
import numpy as np

im = Image.open('scratch/blueprint_hallway_zoom.png').convert('L')
arr = np.array(im)
print("Zoom image shape:", arr.shape)

# Walls are dark pixels (< 50)
walls = (arr < 80)
print("Dark pixel percentage:", np.mean(walls) * 100)

# Let's save a thresholded binary image to scratch
bin_im = Image.fromarray((~walls * 255).astype(np.uint8))
bin_im.save('scratch/blueprint_hallway_bin.png')
print("Saved blueprint_hallway_bin.png")
