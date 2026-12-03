import fitz
import sys
sys.stdout.reconfigure(encoding='utf-8')

doc = fitz.open('Planta/planta_apartamento_t3.pdf')
page = doc[0]

# Hallway coordinates in blueprint:
# Let's inspect the drawings and texts
# Let's see what is between the entrance hall (bottom) and the rooms (top)
rect = fitz.Rect(200, 260, 400, 460)
for b in page.get_text('blocks'):
    if rect.intersects(fitz.Rect(b[:4])):
        print(f"Block: {b[4].strip()!r} at {b[:4]}")
