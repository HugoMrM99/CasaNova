with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

markers = [
    'id: "suite",',
    'createFloorPlane(0.0, 0.0, 3.65',
    'createBox(0.0, 0.0, -EXT_WT, 0.90',
    'X=3.65 a 3.77',
    'PAREDE DE ENCOSTO DA TRASEIRA DO FRIGOR',
    'const X1 = 5.688, X2 = 6.521;',
    'createBox(3.79, 0.0, 0.90, 3.90',
    'createBox(6.96, 0.74, 1.15, 7.85'
]

for m in markers:
    found = m in text
    print(f'Marker [{m}]: {found}')
