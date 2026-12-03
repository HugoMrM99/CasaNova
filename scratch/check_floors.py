# scratch/check_floors.py
from PIL import Image

for name in ['sala_1.jpeg', 'corredor_1.jpeg', 'cozinha_1.jpeg', 'entrada.jpeg', 'suite_1.jpeg', 'wc.jpeg']:
    im = Image.open(f'Fotos/{name}')
    w, h = im.size
    # crop bottom 30% (floor)
    floor_crop = im.crop((int(w*0.2), int(h*0.7), int(w*0.8), int(h*0.95)))
    floor_crop.save(f'scratch/floor_{name}.png')
    print(f"Saved scratch/floor_{name}.png from {name} (original size {w}x{h})")
