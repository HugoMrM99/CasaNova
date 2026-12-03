import fitz

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Rect around corridor
# Let's see what text is in the corridor or near it
rect = fitz.Rect(200, 270, 380, 430)
words = page.get_text('words')
corridor_words = [w for w in words if rect.contains(fitz.Point(w[0], w[1]))]
for w in sorted(corridor_words, key=lambda x: (x[1], x[0])):
    print(f"{w[4]:20} at ({w[0]:.1f}, {w[1]:.1f})")
