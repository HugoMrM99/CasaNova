import sys, re
sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Find all createBox calls in buildFixedArchitecture
m = re.search(r'function buildFixedArchitecture\(\) \{(.*?)\} \/\/ end buildFixedArchitecture or next function', text, re.DOTALL)
if not m:
    m = re.search(r'function buildFixedArchitecture\(\) \{(.*?)function buildLooseFurniture', text, re.DOTALL)

code = m.group(1)
for line in code.splitlines():
    if 'createBox' in line and not line.strip().startswith('//'):
        # extract coordinates
        coords = re.findall(r'[-+]?\d*\.\d+|\d+', line)
        if len(coords) >= 6:
            x1, y1, z1, x2, y2, z2 = [float(c) for c in coords[:6]]
            if (3.5 <= z1 <= 7.5 or 3.5 <= z2 <= 7.5) and (4.5 <= x1 <= 8.0 or 4.5 <= x2 <= 8.0):
                print(f"{line.strip()} // X: {x1}->{x2}, Y: {y1}->{y2}, Z: {z1}->{z2}")
