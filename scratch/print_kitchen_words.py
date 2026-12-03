import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# In the PDF, let's find all text in the kitchen and their coordinates
for word in page.get_text('words'):
    if 300 <= word[0] <= 420 and 420 <= word[1] <= 600:
        print(f'{word[4]:25} at ({word[0]:.2f}, {word[1]:.2f})')
