from PIL import Image

# Let's inspect cozinha_2.jpeg and cozinha_1.jpeg closely
im2 = Image.open('Fotos/cozinha_2.jpeg')
w2, h2 = im2.size
# Let's save 6 slices across horizontal width
for i in range(6):
    x0 = int(i * w2 / 6)
    x1 = int((i + 1) * w2 / 6)
    im2.crop((x0, 0, x1, h2)).save(f'scratch/c2_slice_{i}.jpg')

im1 = Image.open('Fotos/cozinha_1.jpeg')
w1, h1 = im1.size
for i in range(6):
    x0 = int(i * w1 / 6)
    x1 = int((i + 1) * w1 / 6)
    im1.crop((x0, 0, x1, h1)).save(f'scratch/c1_slice_{i}.jpg')

print('Saved slices.')
