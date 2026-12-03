from PIL import Image

im = Image.open('scratch/planta_apartment_core.png')
w, h = im.size
print("planta_apartment_core size:", w, h)

# In core: (int(w*0.3), int(h*0.25), int(w*0.9), int(h*0.75))
# Let's crop the hallway: center area of the core
im.crop((int(w*0.20), int(h*0.20), int(w*0.75), int(h*0.65))).save('scratch/planta_corridor_crop.png')
print("Saved scratch/planta_corridor_crop.png")
