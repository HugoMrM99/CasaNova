with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

checks = [
    'sofaKeenGroup.add(regKeenBed(createBox(3.64, 0.22, 12.02, 4.40, 0.46, 13.51, matBedLinen)));',
    'sofaCraigGroup.add(regCraigBed(createBox(3.81, 0.22, 11.41, 4.42, 0.49, 12.66, matBedLinen)));',
    'id="btn-sofa-chaise"',
    'id="btn-sofa-bed"',
    'targetAngle = isFridgeOpen ? (Math.PI * 0.62) : 0.0;',
    'looseFurnitureGroup.add(createBox(0.08, 0.72, 11.52, 0.12, 1.55, 12.98, matFrames)); // Moldura ultrafina 65"',
    '// 10. COZINHA EQUIPADA FIXA (FOTOGRAFIAS COZINHA_1 E COZINHA_2)',
    '// Portada em Vidro e Alumínio da Sala (CORREÇÃO: 4 PAINÉIS DE CORRER AO INVÉS DE 3)',
    '// JANELA PANORÂMICA DA COZINHA (CORREÇÃO ESTRITA):',
    '// Vidros e Caixilharias Norte (alinhados ao centro exato de cada quarto)'
]

for c in checks:
    print(c[:40], '--> FOUND:', c in content)
