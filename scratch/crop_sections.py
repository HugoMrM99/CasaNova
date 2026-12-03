from PIL import Image

im = Image.open('scratch/blueprint_page_300dpi.png')
w, h = im.size
print('Image dimensions:', w, h)

# Scale factor from 72 pt to 300 dpi: 300/72 = 4.16667
scale = 300.0 / 72.0

# Cozinha text at (305.72, 459.67)
# Crop kitchen region: X in [200, 450], Y in [380, 600]
crop_kitchen = im.crop((int(220 * scale), int(380 * scale), int(450 * scale), int(580 * scale)))
crop_kitchen.save('scratch/crop_kitchen_detail.png')

# Crop bedrooms region: X in [150, 450], Y in [180, 360]
crop_bedrooms = im.crop((int(140 * scale), int(160 * scale), int(450 * scale), int(360 * scale)))
crop_bedrooms.save('scratch/crop_bedrooms_detail.png')

# Crop entrance / corridor transition: X in [220, 380], Y in [300, 450]
crop_corridor = im.crop((int(200 * scale), int(290 * scale), int(380 * scale), int(460 * scale)))
crop_corridor.save('scratch/crop_corridor_detail.png')

print('Saved crops.')
