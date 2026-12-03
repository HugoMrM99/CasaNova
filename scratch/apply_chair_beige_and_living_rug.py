with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update matAuraFabric color to warm beige
mat_aura_old = """        // Cadeira de Jantar AURA (Northdeco) - Variante Nogal / Verde
        const matAuraFabric = new THREE.MeshStandardMaterial({ 
            color: 0x726B54, // Tecido bouclé/texturado Verde Azeitona / Musgo (#7E6D4F / #726B54)
            roughness: 0.86, 
            metalness: 0.02 
        });"""

mat_aura_new = """        // Cadeira de Jantar AURA (Northdeco) - Estofo em Bege Claro / Lino Arena
        const matAuraFabric = new THREE.MeshStandardMaterial({ 
            color: 0xD6CFC2, // Tecido texturado Bege Areia / Lino Claro (#D6CFC2)
            roughness: 0.85, 
            metalness: 0.01 
        });"""

assert mat_aura_old in content, "Could not find mat_aura_old"
content = content.replace(mat_aura_old, mat_aura_new)

# 2. Add rug texture function and matRugLiving material
ash_tex_anchor = """        const texAshWood = createRealisticAshWoodTexture('#534334');"""

rug_tex_add = """        // 6. Textura de Tapete Bege Bouclé / Lã para a Zona de Estar
        function createRealisticBeigeBoucleRugTexture() {
            const canvas = document.createElement('canvas');
            canvas.width = 512;
            canvas.height = 512;
            const ctx = canvas.getContext('2d');

            // Base bege areia quente
            ctx.fillStyle = '#DDD6C9';
            ctx.fillRect(0, 0, 512, 512);

            // Grão fino e laçadas texturadas bouclé
            const yarnTones = ['#EAE4D9', '#D5CDBC', '#ECE6DC', '#CFC6B3', '#E3DCD0'];
            for (let i = 0; i < 14000; i++) {
                const x = Math.random() * 512;
                const y = Math.random() * 512;
                const rad = 0.7 + Math.random() * 1.8;
                ctx.fillStyle = yarnTones[Math.floor(Math.random() * yarnTones.length)];
                ctx.globalAlpha = 0.25 + Math.random() * 0.35;
                ctx.beginPath();
                ctx.arc(x, y, rad, 0, Math.PI * 2);
                ctx.fill();
            }
            ctx.globalAlpha = 1.0;

            // Linhas subtis de trama tecida
            ctx.strokeStyle = 'rgba(160, 150, 135, 0.12)';
            ctx.lineWidth = 1;
            for (let y = 0; y < 512; y += 4) {
                ctx.beginPath();
                ctx.moveTo(0, y);
                ctx.lineTo(512, y);
                ctx.stroke();
            }

            const texture = new THREE.CanvasTexture(canvas);
            texture.wrapS = THREE.RepeatWrapping;
            texture.wrapT = THREE.RepeatWrapping;
            texture.repeat.set(6, 6);
            return texture;
        }

        const texAshWood = createRealisticAshWoodTexture('#534334');
        const texBeigeRug = createRealisticBeigeBoucleRugTexture();
        const matRugLiving = new THREE.MeshStandardMaterial({
            color: 0xDDD6C9,
            map: texBeigeRug,
            roughness: 0.96,
            metalness: 0.0
        });"""

assert ash_tex_anchor in content, "Could not find ash_tex_anchor"
content = content.replace(ash_tex_anchor, rug_tex_add)

# 3. Add rug mesh in buildLooseFurniture (Living Room section)
loose_anchor = """            // B. SISTEMA DE SOFÁS ALTERNÁVEIS (KEEN EM L vs CRAIG EM U) - AFASTADOS DA JANELA DA VARANDA
            looseFurnitureGroup.add(sofaKeenGroup);
            looseFurnitureGroup.add(sofaCraigGroup);"""

loose_add = """            // TAPETE BEGE DA ZONA DE ESTAR (Grande Formato 3.00 x 3.10 m em Lã/Bouclé Texturado)
            // Posicionado entre o móvel de TV e os sofás Keen/Craig, ancorando a zona de estar
            looseFurnitureGroup.add(createBox(0.80, 0.002, 10.60, 3.80, 0.014, 13.70, matRugLiving));

            // B. SISTEMA DE SOFÁS ALTERNÁVEIS (KEEN EM L vs CRAIG EM U) - AFASTADOS DA JANELA DA VARANDA
            looseFurnitureGroup.add(sofaKeenGroup);
            looseFurnitureGroup.add(sofaCraigGroup);"""

assert loose_anchor in content, "Could not find loose_anchor"
content = content.replace(loose_anchor, loose_add)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

with open('Visualizador_3D_Casa.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html and Visualizador_3D_Casa.html updated with beige chairs and beige living room rug!")
