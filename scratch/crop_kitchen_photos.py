from PIL import Image

im2 = Image.open('Fotos/cozinha_2.jpeg')
im1 = Image.open('Fotos/cozinha_1.jpeg')

# Let's save small crops of interest and print image details
print('cozinha_1:', im1.size)
print('cozinha_2:', im2.size)

# Save high-res crops around the oven and cabinets from cozinha_2
w, h = im2.size
# Top left of kitchen 2
im2.crop((0, 0, int(w*0.6), int(h*0.8))).save('scratch/cozinha2_topleft_inspect.jpg')
# Center of kitchen 2
im2.crop((int(w*0.25), int(h*0.1), int(w*0.75), int(h*0.9))).save('scratch/cozinha2_center_inspect.jpg')
# Let's do the same for cozinha_1
w1, h1 = im1.size
im1.crop((int(w1*0.2), 0, int(w1*0.8), int(h1*0.8))).save('scratch/cozinha1_center_inspect.jpg')

print('Saved inspect crops')
