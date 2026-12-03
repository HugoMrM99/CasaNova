import numpy as np
from PIL import Image

# Let's inspect corredor_1.jpeg (looking down the hallway to the bedrooms)
im1 = Image.open('Fotos/corredor_1.jpeg').convert('L')
arr1 = np.array(im1)
h, w = arr1.shape

# Let's find vertical edges / doorways
# Sum of absolute horizontal differences
diff1 = np.abs(arr1[:, 1:] - arr1[:, :-1])
v_edges = np.sum(diff1[h//4:3*h//4, :], axis=0)
peaks = []
for x in range(10, w-10):
    if v_edges[x] > 40000:
        peaks.append(x)

print(f"Corredor 1 main vertical edge regions: {len(peaks)}")
# Group nearby peaks
groups = []
for p in peaks:
    if not groups or p - groups[-1][-1] > 20:
        groups.append([p])
    else:
        groups[-1].append(p)

print("Corredor 1 vertical lines at x =:", [int(np.mean(g)) for g in groups])
