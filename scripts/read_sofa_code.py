import sys

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
m = re.search(r'OPÇÃO 1: SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN(.*?)(?=OPÇÃO 2: SOFÁ EM U)', text, re.DOTALL)
if m:
    print("=== KEEN SOFA CODE ===")
    print(m.group(0)[:1500])

m2 = re.search(r'OPÇÃO 2: SOFÁ EM U(.*?)(?=C\. MESA DE JANTAR)', text, re.DOTALL)
if m2:
    print("=== CRAIG SOFA CODE ===")
    print(m2.group(0)[:1500])
