# Let's inspect all walls in this 400 dpi image
from PIL import Image
import numpy as np

im = Image.open('scratch/corridor_complete_blueprint.png').convert('L')
arr = np.array(im)
w, h = im.size

# Find black lines (walls)
black = (arr < 80)
print(f"Total black pixels in corridor: {np.sum(black)}")

# Let's find vertical walls: sum columns where there are many black pixels
col_sums = np.sum(black, axis=0)
for c in range(0, w, 5):
    s = np.sum(col_sums[c:c+5])
    if s > 150:
        # What is the X coordinate in PDF pt?
        # x_pt = 260 + (c / 400.0) * 72.0
        x_pt = 260 + (c / 400.0) * 72.0
        print(f"Col {c:3d} (x_pt={x_pt:.1f}): {s} black pixels")
