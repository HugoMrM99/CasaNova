from PIL import Image
import numpy as np

for name in ['cozinha2_left_of_oven', 'cozinha2_oven_tower_detail', 'cozinha2_right_of_oven']:
    im = Image.open(f'scratch/{name}.jpg')
    arr = np.array(im)
    print(f'{name}: shape={arr.shape}, mean RGB={np.mean(arr, axis=(0,1))}')
    # Check if there is countertop (bege/cinza), wall (branco), wood floor or tile floor
