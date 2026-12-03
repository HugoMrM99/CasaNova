from PIL import Image

# Let's crop the countertop in cozinha_1.jpeg to see if there is an oven tower on the countertop wall!
# In cozinha_1.jpeg, we look from the kitchen door towards the balcony.
# The East wall is on the RIGHT side.
# Let's see what is at the start (near the entrance) of that right countertop in cozinha_1.jpeg!
im1 = Image.open('Fotos/cozinha_1.jpeg')
w1, h1 = im1.size
# Right side near entrance: X in [800, 1600], Y in [200, 1000]
im1.crop((int(w1*0.5), int(h1*0.1), w1, int(h1*0.8))).save('scratch/c1_east_wall.jpg')

# Also let's inspect cozinha_2.jpeg:
im2 = Image.open('Fotos/cozinha_2.jpeg')
w2, h2 = im2.size
im2.crop((int(w2*0.2), int(h2*0.3), int(w2*0.8), int(h2*0.9))).save('scratch/c2_countertop_context.jpg')

print('Saved east wall and context crops.')
