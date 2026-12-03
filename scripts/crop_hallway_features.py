from PIL import Image

im = Image.open('scratch/annotated_hallway.png')
# rect was fitz.Rect(250, 300, 370, 420) with dpi=300, so scale=300/72=4.1667
# Let's crop:
# 1. Entrance from Hall/Living room to hallway (y=370 to 415, x=270 to 360)
scale = 300 / 72.0
c1 = im.crop((int((270-250)*scale), int((370-300)*scale), int((350-250)*scale), int((415-300)*scale)))
c1.save('scratch/hallway_entrance_crop.png')

# 2. Corridor corner / middle (y=320 to 370, x=265 to 330)
c2 = im.crop((int((265-250)*scale), int((320-300)*scale), int((330-250)*scale), int((370-300)*scale)))
c2.save('scratch/hallway_middle_crop.png')
print("Saved crops")
