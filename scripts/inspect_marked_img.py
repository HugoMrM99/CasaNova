# Let's inspect the blueprint drawing around the hallway to see the two little walls:
from PIL import Image
import numpy as np

im = Image.open('scratch/corridor_marked_features.png')
# Let's print out what is drawn in Box 1, Box 2, and the hallway opening:
print("corridor_marked_features loaded:", im.size)
