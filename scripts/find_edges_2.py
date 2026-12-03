import numpy as np
from PIL import Image

im2 = Image.open('Fotos/corredor_2.jpeg').convert('L')
arr2 = np.array(im2)
h, w = arr2.shape

diff2 = np.abs(arr2[:, 1:] - arr2[:, :-1])
v_edges = np.sum(diff2[h//4:3*h//4, :], axis=0)
peaks = [x for x in range(10, w-10) if v_edges[x] > 40000]

groups = []
for p in peaks:
    if not groups or p - groups[-1][-1] > 20:
        groups.append([p])
    else:
        groups[-1].append(p)

print("Corredor 2 vertical lines at x =:", [int(np.mean(g)) for g in groups])
