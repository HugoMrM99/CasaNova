import numpy as np
from PIL import Image

im3 = Image.open('Fotos/corredor_3.jpeg').convert('L')
arr3 = np.array(im3)
h, w = arr3.shape

diff3 = np.abs(arr3[:, 1:] - arr3[:, :-1])
v_edges = np.sum(diff3[h//4:3*h//4, :], axis=0)
peaks = [x for x in range(10, w-10) if v_edges[x] > 40000]

groups = []
for p in peaks:
    if not groups or p - groups[-1][-1] > 20:
        groups.append([p])
    else:
        groups[-1].append(p)

print("Corredor 3 vertical lines at x =:", [int(np.mean(g)) for g in groups])
