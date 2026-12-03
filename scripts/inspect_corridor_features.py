import numpy as np
from PIL import Image

for name in ['corredor_1.jpeg', 'corredor_2.jpeg', 'corredor_3.jpeg', 'entrada.jpeg']:
    im = Image.open('Fotos/' + name)
    w, h = im.size
    print(f"=== {name} ({w}x{h}) ===")
    # Detect dark lines, door frames, or wall corners
    # Let's check vertical edges
    arr = np.array(im.convert('L'))
    dx = np.abs(arr[:, 1:] - arr[:, :-1])
    col_edge = np.sum(dx[int(h*0.2):int(h*0.8), :], axis=0)
    top_edges = np.argsort(col_edge)[-6:]
    print("  Strongest vertical edges at x:", sorted([int(x) for x in top_edges]))
