from PIL import Image

# Let's check what is in cozinha2_pillar_transition.jpg and oven_door_detail.jpg
# Let's inspect where the wall and cabinets are
im_trans = Image.open('scratch/cozinha2_pillar_transition.jpg')
print('Transition crop size:', im_trans.size)

# Also let's inspect Fotos/cozinha_1.jpeg
im_c1 = Image.open('Fotos/cozinha_1.jpeg')
# In cozinha_1, what is at the far right or top right?
# Let's crop the right side of cozinha_1 where the countertop meets the near wall
w1, h1 = im_c1.size
im_c1.crop((int(w1*0.6), int(h1*0.1), w1, int(h1*0.9))).save('scratch/c1_right_countertop.jpg')
print('Saved c1_right_countertop.jpg')
