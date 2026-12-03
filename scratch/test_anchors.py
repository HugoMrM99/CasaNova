with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

anchors = [
    '// C. MESA DE JANTAR OVAL EXTENSÍVEL NUVETA (SKLUM)',
    'function createAuraChair(cx, cz, facingAngleRad, isNorth = true) {',
    '// Animação suave (lerp) das 6 cadeiras de jantar Aura',
    'id="btn-tv-75"',
    'const allClickables = ['
]

for a in anchors:
    print(a[:40], '--> FOUND:', a in content)
