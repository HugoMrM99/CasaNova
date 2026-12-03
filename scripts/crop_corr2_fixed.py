from PIL import Image

im2 = Image.open('Fotos/corredor_2.jpeg')
w, h = im2.size
im2.crop((0, 0, w//3, h)).save('scratch/corr2_left.jpg')
im2.crop((w//3, 0, 2*w//3, h)).save('scratch/corr2_center.jpg')
im2.crop((2*w//3, 0, w, h)).save('scratch/corr2_right.jpg')
print("Saved corr2 left, center, right crops from Fotos/corredor_2.jpeg")
