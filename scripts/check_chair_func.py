import sys

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's inspect createAuraChair
import re
m = re.search(r'function createAuraChair\((.*?)\{(.*?)\n        \}', text, re.DOTALL)
if m:
    print("createAuraChair code:")
    print(m.group(0))
