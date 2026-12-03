import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]
drawings = page.get_drawings()
print('Total drawings:', len(drawings))

# Render page to high-res image around kitchen and bedrooms
pix = page.get_pixmap(dpi=300)
pix.save('scratch/blueprint_page_300dpi.png')
print('Saved blueprint_page_300dpi.png')
