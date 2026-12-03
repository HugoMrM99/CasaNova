from PIL import Image
import numpy as np

for prefix in ['c1', 'c2']:
    for i in range(6):
        im = Image.open(f'scratch/{prefix}_slice_{i}.jpg')
        arr = np.array(im)
        # dark pixel count (oven glass / cooktop)
        dark = np.sum((arr[:, :, 0] < 45) & (arr[:, :, 1] < 45) & (arr[:, :, 2] < 45))
        # inox / bright metallic count
        bright = np.sum((arr[:, :, 0] > 220) & (arr[:, :, 1] > 220) & (arr[:, :, 2] > 220))
        mean_rgb = np.mean(arr, axis=(0, 1))
        print(f'{prefix} slice {i}: mean RGB=({mean_rgb[0]:.1f}, {mean_rgb[1]:.1f}, {mean_rgb[2]:.1f}) dark_px={dark:6d} bright_px={bright:6d}')
