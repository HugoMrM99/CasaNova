from PIL import Image

for name in ['corredor_1.jpeg', 'corredor_2.jpeg', 'corredor_3.jpeg']:
    im = Image.open('Fotos/' + name)
    print(name, im.size)
    # Save a 600px width version in scratch
    im_small = im.copy()
    im_small.thumbnail((600, 600))
    im_small.save(f'scratch/small_{name}.png')
print('Saved small versions')
