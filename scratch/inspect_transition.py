from PIL import Image

im = Image.open('Fotos/cozinha_2.jpeg')
# Crop between X=400 and X=1000
im.crop((400, 100, 1000, 1100)).save('scratch/cozinha2_pillar_transition.jpg')
print('Saved cozinha2_pillar_transition.jpg')
