from PIL import Image
import numpy as np

for name in ['box1_600dpi.png', 'box2_600dpi.png', 'box3_600dpi.png']:
    im = Image.open('scratch/' + name).convert('L')
    arr = np.array(im)
    print(f"{name}: min={arr.min()}, 5%={np.percentile(arr, 5)}, 10%={np.percentile(arr, 10)}")
