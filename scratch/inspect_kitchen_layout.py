import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Let's inspect all text and furniture in the kitchen
for text_item in page.get_text('words'):
    # x0, y0, x1, y1, word
    if 330 <= text_item[0] <= 400 and 440 <= text_item[1] <= 600:
        print(f'{text_item[4]:25} ({text_item[0]:.2f}, {text_item[1]:.2f})')
