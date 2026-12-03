from PIL import Image
import numpy as np

im = Image.open('scratch/c1_east_wall.jpg')
arr = np.array(im)
print('c1_east_wall shape:', arr.shape)

# Let's check the height of cabinets along the wall from right to left in this crop:
# The countertop has a backsplash between Y = 0.9m and 1.5m.
# If there is a tall cabinet (floor to ceiling, Y=0 to 2.3m), there would be NO countertop or backsplash at that X position.
# Let's check if the countertop/backsplash starts immediately or if there is a tall cabinet.
im.crop((arr.shape[1]-400, 100, arr.shape[1], arr.shape[0]-100)).save('scratch/c1_near_wall_detail.jpg')
print('Saved c1_near_wall_detail.jpg')
