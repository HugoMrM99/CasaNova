import os
from PIL import Image

# Let's inspect the photos:
# In corredor_1.jpeg: what does it look like?
# In corredor_2.jpeg: what does it look like?
# In corredor_3.jpeg: what does it look like?
# Let's save crops or check their aspect and content
for name in ['corredor_1.jpeg', 'corredor_2.jpeg', 'corredor_3.jpeg']:
    im = Image.open('Fotos/' + name)
    print(name, im.size)
