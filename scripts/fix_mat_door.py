import shutil

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

target = '''        // Roupeiros embutidos com textura realista de 4 portas
        const matWardrobe = new THREE.MeshStandardMaterial({ 
            map: texWardrobe4Doors, 
            roughness: 0.28, 
            metalness: 0.04 
        });'''

replacement = '''        // Roupeiros embutidos com textura realista de 4 portas
        const matWardrobe = new THREE.MeshStandardMaterial({ 
            map: texWardrobe4Doors, 
            roughness: 0.28, 
            metalness: 0.04 
        });

        // Portas interiores e porta blindada de entrada lacada a branco
        const matDoor = new THREE.MeshStandardMaterial({ 
            color: 0xF8F9FA, 
            roughness: 0.32, 
            metalness: 0.03 
        });'''

assert target in content, "target not found"
content = content.replace(target, replacement)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

shutil.copyfile('index.html', 'Visualizador_3D_Casa.html')
print("Successfully declared matDoor in index.html and Visualizador_3D_Casa.html!")
