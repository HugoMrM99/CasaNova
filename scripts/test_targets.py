import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

targets = [
    'fixedArchitectureGroup.add(createBox(6.62, 0.0, 9.50, 7.22, 0.88, 14.30, matKitchenCabinets));',
    'looseFurnitureGroup.add(createBox(0.04, 0.0, 11.20, 0.45, 0.42, 13.80, matAshWood));',
    'sofaKeenGroup.add(createBox(3.62, 0.0, 11.22, 3.72, 0.03, 11.32, matSofaFeet));',
    'sofaCraigGroup.add(createBox(2.62, 0.0, 10.65, 2.70, 0.12, 10.73, matSofaCraigLegs));',
    'looseFurnitureGroup.add(createAuraChair(1.50, 8.38, 0));',
    '<div class="section-title">Modelo de Sofá</div>',
    'controls.update();'
]

for t in targets:
    print(t in text, "->", t[:50])
