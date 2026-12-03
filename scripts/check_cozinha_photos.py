from PIL import Image

# Let's crop the area in cozinha_1.jpeg and cozinha_2.jpeg that shows the entrance door and the wall next to it
im1 = Image.open('Fotos/cozinha_1.jpeg')
im2 = Image.open('Fotos/cozinha_2.jpeg')

print("cozinha_1:", im1.size)
print("cozinha_2:", im2.size)

# Save resized versions for inspection
im1.resize((800, 600)).save('scratch/small_cozinha_1.jpg')
im2.resize((800, 600)).save('scratch/small_cozinha_2.jpg')
print("Saved small cozinha photos")
