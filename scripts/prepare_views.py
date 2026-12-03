from PIL import Image

# Let's inspect the photos:
im1 = Image.open('Fotos/corredor_1.jpeg')
im2 = Image.open('Fotos/corredor_2.jpeg')
im3 = Image.open('Fotos/corredor_3.jpeg')

# Let's save 3 vertical slices or crops from corredor_1, corredor_2, corredor_3
# Corredor 1: looking down the hallway to the bedrooms
w, h = im1.size
im1.crop((0, 0, w, h)).resize((800, 600)).save('scratch/view_corredor_1.jpg')
im2.crop((0, 0, w, h)).resize((800, 600)).save('scratch/view_corredor_2.jpg')
im3.crop((0, 0, w, h)).resize((800, 600)).save('scratch/view_corredor_3.jpg')
print("Saved 3 view photos")
