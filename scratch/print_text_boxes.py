import pymupdf

doc = pymupdf.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Extract all words/text with their exact bounding boxes
words = page.get_text('words')
# Sort by y then x
words.sort(key=lambda w: (w[1], w[0]))

print('=== ALL TEXT IN BEDROOMS (Y: 150 to 360) ===')
for w in words:
    if 150 <= w[1] <= 360 and 140 <= w[0] <= 450:
        print(f'{w[4]} ({w[0]:.1f}, {w[1]:.1f})', end=' ')
print()

print('\n=== ALL TEXT IN KITCHEN / CORRIDOR / ENTRANCE (Y: 340 to 600) ===')
for w in words:
    if 340 <= w[1] <= 600 and 180 <= w[0] <= 450:
        print(f'{w[4]} ({w[0]:.1f}, {w[1]:.1f})', end=' ')
print()
