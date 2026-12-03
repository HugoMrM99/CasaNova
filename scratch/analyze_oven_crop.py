from PIL import Image
import numpy as np

im = Image.open('scratch/oven_crop.jpg')
print('oven_crop size:', im.size)

# Let's inspect the aspect ratio and components of oven_crop
# Is the oven viewed head-on (frontal) or in perspective (angled)?
# In a frontal view, horizontal lines are horizontal.
# Let's check horizontal edge angles or lines in the oven.
arr = np.array(im)
# Find the handle:
# Inox handles are usually brighter and horizontal
# Let's find rows with bright pixels
bright_rows = np.where(np.mean(arr > 180, axis=(1, 2)) > 0.05)[0]
print('Bright rows count:', len(bright_rows))

# Save a smaller crop showing the oven handle and door
w, h = im.size
im.crop((int(w*0.1), int(h*0.3), int(w*0.9), int(h*0.8))).save('scratch/oven_door_detail.jpg')
print('Saved oven_door_detail.jpg')
