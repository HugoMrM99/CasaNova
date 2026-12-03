from PIL import Image
import numpy as np

im = Image.open('Fotos/cozinha_2.jpeg')
print('Image format:', im.format, 'size:', im.size)

# Let's inspect what is in scratch/cozinha2_pillar_transition.jpg
# Is there a wall corner, a pillar jutting out, countertop?
# Let's check vertical edges using Sobel filter
from PIL import ImageFilter
edges = im.filter(ImageFilter.FIND_EDGES)
edges.save('scratch/cozinha2_edges.png')
print('Saved edges')
