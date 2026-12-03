import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Render Box 1 at 600 dpi
r1 = fitz.Rect(270, 325, 308, 345)
pix1 = page.get_pixmap(clip=r1, dpi=600)
pix1.save('scratch/box1_600dpi.png')

# Render Box 2 at 600 dpi
r2 = fitz.Rect(280, 370, 310, 400)
pix2 = page.get_pixmap(clip=r2, dpi=600)
pix2.save('scratch/box2_600dpi.png')

# Render Box 3 at 600 dpi
r3 = fitz.Rect(330, 390, 350, 410)
pix3 = page.get_pixmap(clip=r3, dpi=600)
pix3.save('scratch/box3_600dpi.png')

print("Saved 600dpi crops of box1, box2, box3")
