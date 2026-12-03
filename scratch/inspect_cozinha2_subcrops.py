from PIL import Image

# Let's inspect the crops of cozinha_2
im_left = Image.open('scratch/cozinha2_left_half.jpg')
print('Left half size:', im_left.size)

# Let's save smaller crops to see what is on the left and right of the oven tower in cozinha_2:
# 1. To the left of the oven tower:
im_left.crop((0, 200, 250, 900)).save('scratch/cozinha2_left_of_oven.jpg')
# 2. The oven tower itself:
im_left.crop((120, 150, 480, 1050)).save('scratch/cozinha2_oven_tower_detail.jpg')
# 3. To the right of the oven tower:
im_left.crop((450, 200, 750, 900)).save('scratch/cozinha2_right_of_oven.jpg')

print('Saved sub-crops of cozinha_2')
