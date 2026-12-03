from PIL import Image

im = Image.open('Fotos/cozinha_2.jpeg')
w, h = im.size
print('cozinha_2.jpeg size:', w, h)

# Let's crop several sections of cozinha_2.jpeg:
# 1. Left side (fridge area / doorway)
# 2. Center (oven tower and corner pillar)
# 3. Right side (countertop, sink, hob)

im.crop((0, 0, int(w*0.5), h)).save('scratch/cozinha2_left_half.jpg')
im.crop((int(w*0.3), 0, int(w*0.8), h)).save('scratch/cozinha2_mid_half.jpg')
im.crop((int(w*0.5), 0, w, h)).save('scratch/cozinha2_right_half.jpg')

print('Saved halves')
