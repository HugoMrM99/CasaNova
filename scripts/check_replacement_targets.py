import sys
sys.stdout.reconfigure(encoding='utf-8')

# Let's inspect index.html where we will make changes
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Check sidebar buttons for fridge:
assert 'id="btn-toggle-fridge"' in text
print("Found btn-toggle-fridge in index.html")

# 2. Check kitchen wall:
assert 'fixedArchitectureGroup.add(createBox(4.82, 0.0, 9.43 - WT, 5.00, WALL_H, 9.43, matWallInterior));' in text
print("Found kitchen wall in index.html")

# 3. Check dining chairs:
assert 'looseFurnitureGroup.add(createAuraChair(1.50, 8.05, 0));' in text
print("Found dining chairs in index.html")

# 4. Check sofa keen:
assert 'Módulo Chaise-longue Keen com Arrumação' in text
print("Found sofa keen in index.html")

# 5. Check hallway:
assert 'fixedArchitectureGroup.add(createFloorPlane(5.17, 5.25, 6.94, 7.20, matFloorWood, 0.001));' in text
print("Found hallway floor in index.html")
