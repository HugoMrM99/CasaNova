import os

def update_files():
    for filename in ['index.html', 'Visualizador_3D_Casa.html']:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        # 1. Add Materials for Plants and AC
        mat_target = '''        // Aparador TIDES 170 Nogueira (Kenay Home: 170 x 40 x 80 cm)
        const texWalnutTides = createRealisticAshWoodTexture('#4E3727');
        const matWalnutTides = new THREE.MeshStandardMaterial({
            map: texWalnutTides,
            color: 0x583E2D, // Nogueira Terra Walnut (Kenay Home)
            roughness: 0.40,
            metalness: 0.02
        });'''

        mat_new = '''        // Aparador TIDES 170 Nogueira (Kenay Home: 170 x 40 x 80 cm)
        const texWalnutTides = createRealisticAshWoodTexture('#4E3727');
        const matWalnutTides = new THREE.MeshStandardMaterial({
            map: texWalnutTides,
            color: 0x583E2D, // Nogueira Terra Walnut (Kenay Home)
            roughness: 0.40,
            metalness: 0.02
        });

        // Materiais para Vegetação e Plantas de Interior
        const matPlantPot = new THREE.MeshStandardMaterial({
            color: 0xE2DDD5, // Cerâmica mate off-white / calcário
            roughness: 0.70,
            metalness: 0.02
        });
        const matPlantPotDark = new THREE.MeshStandardMaterial({
            color: 0x362D25, // Cerâmica antracite / terracota escura
            roughness: 0.75,
            metalness: 0.05
        });
        const matPlantSoil = new THREE.MeshStandardMaterial({
            color: 0x221810, // Substrato de terra fértil
            roughness: 0.95,
            metalness: 0.0
        });
        const matPlantStem = new THREE.MeshStandardMaterial({
            color: 0x425230, // Caules e hastes vegetais
            roughness: 0.60,
            metalness: 0.05
        });
        const matPlantLeaf = new THREE.MeshStandardMaterial({
            color: 0x2D5E32, // Verde folhagem vibrante
            roughness: 0.35,
            metalness: 0.05,
            side: THREE.DoubleSide
        });
        const matPlantLeafDark = new THREE.MeshStandardMaterial({
            color: 0x1C4420, // Verde folhagem escuro profundo
            roughness: 0.38,
            metalness: 0.05,
            side: THREE.DoubleSide
        });

        // Materiais para Unidade de Ar Condicionado (Split Mural)
        const matAcBody = new THREE.MeshStandardMaterial({
            color: 0xF8F9FA, // Branco puro acetinado
            roughness: 0.20,
            metalness: 0.05
        });
        const matAcTrim = new THREE.MeshStandardMaterial({
            color: 0xD0D5DD, // Friso de acabamento cromado / cinzento
            roughness: 0.35,
            metalness: 0.25
        });
        const matAcLed = new THREE.MeshBasicMaterial({
            color: 0x60A5FA // Display digital LED azul suave
        });'''

        assert mat_target in content, f"mat_target not found in {filename}"
        content = content.replace(mat_target, mat_new, 1)

        # 2. Add Groups and Clickables for AC
        click_target = '''        // Aparador Tides 170 Nogueira (Kenay Home)
        const sideboardTidesGroup = new THREE.Group();
        const sideboardClickableObjects = [];'''

        click_new = '''        // Aparador Tides 170 Nogueira (Kenay Home)
        const sideboardTidesGroup = new THREE.Group();
        const sideboardClickableObjects = [];

        // Unidade de Ar Condicionado (AC Split Mural)
        const acClickableObjects = [];'''

        assert click_target in content, f"click_target not found in {filename}"
        content = content.replace(click_target, click_new, 1)

        # 3. Add helper function createPottedPlant and build AC & Plants in buildLooseFurniture
        # We can find where createOvalTableMesh is defined or put createPottedPlant right above buildFixedArchitecture
        func_target = '''        function buildFixedArchitecture() {'''
        func_new = '''        // Função para criação de Plantas de Interior Esculturais em Vaso Cerâmico
        function createPottedPlant(cx, cz, potRadius, potHeight, plantHeight, potMat, isDarkLeaf = false) {
            const plantGroup = new THREE.Group();
            plantGroup.position.set(cx, 0, cz);

            // Vaso cerâmico cilíndrico / canelado
            const potGeo = new THREE.CylinderGeometry(potRadius, potRadius * 0.82, potHeight, 28);
            const potMesh = new THREE.Mesh(potGeo, potMat);
            potMesh.position.y = potHeight / 2;
            potMesh.castShadow = true;
            potMesh.receiveShadow = true;
            plantGroup.add(potMesh);

            // Borda superior do vaso
            const rimGeo = new THREE.CylinderGeometry(potRadius * 1.03, potRadius * 1.03, 0.03, 28);
            const rimMesh = new THREE.Mesh(rimGeo, potMat);
            rimMesh.position.y = potHeight - 0.015;
            rimMesh.castShadow = true;
            plantGroup.add(rimMesh);

            // Terra / substrato escuro
            const soilGeo = new THREE.CylinderGeometry(potRadius * 0.95, potRadius * 0.95, 0.02, 20);
            const soilMesh = new THREE.Mesh(soilGeo, matPlantSoil);
            soilMesh.position.y = potHeight - 0.02;
            plantGroup.add(soilMesh);

            // Caules e folhagem orgânica
            const leafMat1 = isDarkLeaf ? matPlantLeafDark : matPlantLeaf;
            const leafMat2 = isDarkLeaf ? matPlantLeaf : matPlantLeafDark;

            // Caules principais ascendentes
            const stemCoords = [
                { x: 0.0, z: 0.0, h: plantHeight * 0.70, angleX: 0.05, angleZ: 0.0 },
                { x: 0.04, z: 0.03, h: plantHeight * 0.85, angleX: -0.06, angleZ: 0.08 },
                { x: -0.04, z: 0.02, h: plantHeight * 0.65, angleX: 0.08, angleZ: -0.07 },
                { x: 0.02, z: -0.04, h: plantHeight * 0.78, angleX: -0.05, angleZ: -0.06 }
            ];

            stemCoords.forEach(st => {
                const stemGeo = new THREE.CylinderGeometry(0.014, 0.022, st.h, 10);
                const stemMesh = new THREE.Mesh(stemGeo, matPlantStem);
                stemMesh.position.set(st.x, potHeight + st.h / 2 - 0.05, st.z);
                stemMesh.rotation.set(st.angleX, 0, st.angleZ);
                stemMesh.castShadow = true;
                plantGroup.add(stemMesh);
            });

            // Folhas esculturais largas distribuídas em espiral 3D (Golden Angle)
            const numLeaves = 15;
            for (let i = 0; i < numLeaves; i++) {
                const t = i / (numLeaves - 1);
                const angle = i * 2.39996; // Ângulo áureo
                const leafY = potHeight + 0.20 + t * (plantHeight - potHeight - 0.25);
                const dist = 0.08 + t * 0.24;
                const lx = Math.cos(angle) * dist;
                const lz = Math.sin(angle) * dist;

                const leafScaleX = 0.11 + t * 0.07;
                const leafScaleY = 0.20 + t * 0.12;
                const leafGeo = new THREE.SphereGeometry(1, 10, 8);
                leafGeo.scale(leafScaleX, leafScaleY, 0.012);

                const leafMesh = new THREE.Mesh(leafGeo, (i % 2 === 0) ? leafMat1 : leafMat2);
                leafMesh.position.set(lx, leafY, lz);

                const tilt = 0.45 + (1.0 - t) * 0.35;
                leafMesh.rotation.set(
                    Math.sin(angle) * tilt,
                    -angle + Math.PI / 2,
                    Math.cos(angle) * tilt
                );
                leafMesh.castShadow = true;
                leafMesh.receiveShadow = true;
                plantGroup.add(leafMesh);
            }

            return plantGroup;
        }

        function buildFixedArchitecture() {'''

        assert func_target in content, f"func_target not found in {filename}"
        content = content.replace(func_target, func_new, 1)

        # 4. Add the plants and AC in buildLooseFurniture
        # Plant 1 (top-left corner), Plant 2 (beside TV unit), AC unit (on East wall, left of sofa)
        loose_target = '''            // B. MÓVEL CONSOLA / APARADOR DE APOIO ATRÁS DO SOFÁ (18 CM DE LARGURA, 3,00 M DE COMPRIMENTO: Z=10.75 a 13.75 m)'''
        loose_new = '''            // 1.1 PLANTAS DECORATIVAS DE INTERIOR
            // A. Planta no Canto Superior Esquerdo da Sala (X=0.45 m, Z=7.65 m) em vaso cerâmico off-white (Ficus Lyrata)
            looseFurnitureGroup.add(createPottedPlant(0.45, 7.65, 0.21, 0.48, 1.65, matPlantPot, false));

            // B. Planta ao Lado do Móvel da Televisão (X=0.35 m, Z=13.95 m) junto à janela da varanda (Strelitzia Nicolai)
            looseFurnitureGroup.add(createPottedPlant(0.35, 13.95, 0.19, 0.52, 1.75, matPlantPotDark, true));

            // 1.2 UNIDADE DE AR CONDICIONADO (AC SPLIT MURAL)
            // Na parede do Sofá (Parede Este X=4.70 m), à esquerda do mesmo (Z=9.67 a 10.53 m, altura Y=2.15 a 2.45 m)
            const acGroup = new THREE.Group();
            looseFurnitureGroup.add(acGroup);

            function regAcPart(mesh) {
                mesh.userData = { type: 'ac-unit' };
                acGroup.add(mesh);
                acClickableObjects.push(mesh);
                return mesh;
            }

            // Chassis principal aerodinâmico em branco puro acetinado
            regAcPart(createBox(4.49, 2.16, 9.68, 4.69, 2.44, 10.52, matAcBody));
            // Painel frontal suavemente curvado
            regAcPart(createBox(4.475, 2.17, 9.69, 4.49, 2.43, 10.51, matAcBody));
            // Aba de insuflação de ar inferior (defletor motorizado)
            regAcPart(createBox(4.48, 2.15, 9.71, 4.56, 2.175, 10.49, matAcTrim));
            // Grelha superior de aspiração de ar
            regAcPart(createBox(4.50, 2.44, 9.72, 4.68, 2.45, 10.48, matAcTrim));
            // Display digital LED em azul suave
            regAcPart(createBox(4.472, 2.27, 10.28, 4.475, 2.33, 10.36, matAcLed));
            // Logótipo / friso metalizado
            regAcPart(createBox(4.472, 2.29, 9.78, 4.475, 2.31, 9.88, matAcTrim));
            // Suporte de fixação mural traseiro
            regAcPart(createBox(4.69, 2.18, 9.70, 4.70, 2.42, 10.50, matFrames));

            // B. MÓVEL CONSOLA / APARADOR DE APOIO ATRÁS DO SOFÁ (18 CM DE LARGURA, 3,00 M DE COMPRIMENTO: Z=10.75 a 13.75 m)'''

        assert loose_target in content, f"loose_target not found in {filename}"
        content = content.replace(loose_target, loose_new, 1)

        # 5. Add acClickableObjects to raycaster allClickables
        clickables_old = '''                    ...tableClickableObjects,
                    ...sideboardClickableObjects
                ];'''
        clickables_new = '''                    ...tableClickableObjects,
                    ...sideboardClickableObjects,
                    ...acClickableObjects
                ];'''
        assert clickables_old in content, f"clickables_old not found in {filename}"
        content = content.replace(clickables_old, clickables_new)

        # 6. Add click handler for AC in raycaster
        ray_old = '''} else if (uType === 'sideboard') {
                        showFridgeToast('🗄️ Aparador Tides 170 Nogueira (Kenay Home: 170 × 40 × 80 cm)');'''
        ray_new = '''} else if (uType === 'sideboard') {
                        showFridgeToast('🗄️ Aparador Tides 170 Nogueira (Kenay Home: 170 × 40 × 80 cm)');
                    } else if (uType === 'ac-unit') {
                        showFridgeToast('❄️ Ar Condicionado Split Mural: 22°C (Modo Silencioso / Eco)');'''
        assert ray_old in content, f"ray_old not found in {filename}"
        content = content.replace(ray_old, ray_new, 1)

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Successfully updated {filename}")

if __name__ == '__main__':
    update_files()
