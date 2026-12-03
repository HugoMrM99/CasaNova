import os
import sys

def main():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Sidebar sofa selector replacement
    sidebar_old = '''                <div>
                    <div class="section-title">Modelo de Sofá</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-sofa-keen" onclick="switchSofaModel('keen')">KEEN</button>
                        <button class="btn" id="btn-sofa-craig" onclick="switchSofaModel('craig')">CRAIG</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Clica diretamente no sofá no 3D: na chaise para o baú, ou nos assentos para a extensão da cama.
                    </div>
                </div>'''

    sidebar_new = '''                <div>
                    <div class="section-title">Sofá Keen com Chaise Longue (3,00 m)</div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Clica diretamente no sofá no 3D: na chaise para o baú de arrumação, ou nos assentos para a cama.
                    </div>
                </div>'''

    assert sidebar_old in content, "sidebar_old target not found"
    content = content.replace(sidebar_old, sidebar_new, 1)

    # 2. Rug texture function and material replacement
    rug_fn_old = '''        function createRealisticBeigeBoucleRugTexture() {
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
        });'''

    rug_fn_new = '''        function createRealisticBeigeBoucleRugTexture() {
            const canvas = document.createElement('canvas');
            canvas.width = 512;
            canvas.height = 512;
            const ctx = canvas.getContext('2d');

            // 1. Base bege taupe quente / fendi (#BAAC97)
            ctx.fillStyle = '#BAAC97';
            ctx.fillRect(0, 0, 512, 512);

            // 2. Grão fino e laçadas texturadas de lã bouclé
            const yarnTones = ['#C8BCAB', '#AB9C87', '#B6A792', '#9F8F7A', '#D4C6B5', '#8E7E69'];
            for (let i = 0; i < 15000; i++) {
                const x = Math.random() * 512;
                const y = Math.random() * 512;
                const rad = 0.6 + Math.random() * 1.8;
                ctx.fillStyle = yarnTones[Math.floor(Math.random() * yarnTones.length)];
                ctx.globalAlpha = 0.22 + Math.random() * 0.35;
                ctx.beginPath();
                ctx.arc(x, y, rad, 0, Math.PI * 2);
                ctx.fill();
            }
            ctx.globalAlpha = 1.0;

            // 3. Padrão geométrico estilo Berber / Scandi contemporâneo (losangos elegantes entrecruzados)
            ctx.strokeStyle = 'rgba(72, 60, 48, 0.38)';
            ctx.lineWidth = 2.4;
            const spacing = 64;
            // Linhas diagonais principais \\
            for (let offset = -512; offset <= 512; offset += spacing) {
                ctx.beginPath();
                ctx.moveTo(0, offset);
                ctx.lineTo(512, 512 + offset);
                ctx.stroke();
            }
            // Linhas diagonais principais /
            for (let offset = 0; offset <= 1024; offset += spacing) {
                ctx.beginPath();
                ctx.moveTo(0, offset);
                ctx.lineTo(512, offset - 512);
                ctx.stroke();
            }

            // Acentos subtis no centro dos losangos
            ctx.fillStyle = 'rgba(68, 56, 44, 0.45)';
            for (let x = 32; x < 512; x += 64) {
                for (let y = 32; y < 512; y += 64) {
                    ctx.beginPath();
                    ctx.moveTo(x, y - 4);
                    ctx.lineTo(x + 4, y);
                    ctx.lineTo(x, y + 4);
                    ctx.lineTo(x - 4, y);
                    ctx.closePath();
                    ctx.fill();
                }
            }

            // 4. Linhas subtis de trama tecida horizontal
            ctx.strokeStyle = 'rgba(120, 108, 92, 0.12)';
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
            texture.repeat.set(4, 4);
            return texture;
        }

        const texAshWood = createRealisticAshWoodTexture('#534334');
        const texBeigeRug = createRealisticBeigeBoucleRugTexture();
        const matRugLiving = new THREE.MeshStandardMaterial({
            color: 0xFFFFFF,
            map: texBeigeRug,
            roughness: 0.95,
            metalness: 0.0
        });'''

    assert rug_fn_old in content, "rug_fn_old target not found"
    content = content.replace(rug_fn_old, rug_fn_new, 1)

    # 3. Rug and Sofa in looseFurnitureGroup replacement
    # Find start and end
    sofa_block_start = '            // TAPETE BEGE DA ZONA DE ESTAR (Grande Formato 3.00 x 3.10 m em Lã/Bouclé Texturado)'
    sofa_block_end = '            // Inicialmente o Craig fica oculto (Keen é o padrão ativo)\n            sofaCraigGroup.visible = false;'

    assert sofa_block_start in content, "sofa_block_start not found"
    assert sofa_block_end in content, "sofa_block_end not found"

    start_idx = content.find(sofa_block_start)
    end_idx = content.find(sofa_block_end) + len(sofa_block_end)

    sofa_block_new = '''            // TAPETE BEGE TAUPE DA ZONA DE ESTAR (Grande Formato 3.40 x 3.70 m em Lã/Bouclé com Padrão Geométrico)
            // Centrado rigorosamente com o Sofá Keen de 3,00 m (Z=10.75 a 13.75 m): margem idêntica de 35 cm a Norte e a Sul
            looseFurnitureGroup.add(createBox(1.30, 0.002, 10.40, 4.70, 0.016, 14.10, matRugLiving));

            // B. SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN (3,00 m de largura: Z=10.75 a 13.75 m)
            looseFurnitureGroup.add(sofaKeenGroup);

            // ========================================================
            // SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN (300 x 160 x 98 cm)
            // Com animação interativa do Baú de Arrumação e Extensão da Cama (Clique 3D)
            // ========================================================
            function regKeenChaise(m) {
                m.userData = { type: 'sofa-chaise' };
                sofaClickableObjects.push(m);
                return m;
            }
            function regKeenBed(m) {
                m.userData = { type: 'sofa-bed' };
                sofaClickableObjects.push(m);
                return m;
            }

            // Pés estruturais do sofá Keen (6 pés)
            sofaKeenGroup.add(createBox(3.10, 0.0, 10.92, 3.20, 0.03, 11.02, matSofaFeet)); // Chaise frente Norte
            sofaKeenGroup.add(createBox(3.10, 0.0, 11.78, 3.20, 0.03, 11.88, matSofaFeet)); // Chaise frente Sul
            sofaKeenGroup.add(createBox(3.62, 0.0, 10.77, 3.72, 0.03, 10.87, matSofaFeet)); // Braço Norte frente
            sofaKeenGroup.add(createBox(4.55, 0.0, 10.77, 4.65, 0.03, 10.87, matSofaFeet)); // Braço Norte trás
            sofaKeenGroup.add(createBox(3.62, 0.0, 13.63, 3.72, 0.03, 13.73, matSofaFeet)); // Braço Sul frente
            sofaKeenGroup.add(createBox(4.55, 0.0, 13.63, 4.65, 0.03, 13.73, matSofaFeet)); // Braço Sul trás

            // Apoios de Braço Keen (Norte: Z=10.75..10.90m, Sul: Z=13.60..13.75m)
            sofaKeenGroup.add(regKeenChaise(createBox(3.60, 0.03, 10.75, 4.68, 0.60, 10.90, matSofaGreen)));
            sofaKeenGroup.add(regKeenBed(createBox(3.60, 0.03, 13.60, 4.68, 0.60, 13.75, matSofaGreen)));

            // Encosto principal traseiro encostado à parede Este
            sofaKeenGroup.add(regKeenChaise(createBox(4.44, 0.03, 10.90, 4.68, 0.70, 11.90, matSofaGreen)));
            sofaKeenGroup.add(regKeenBed(createBox(4.44, 0.03, 11.90, 4.68, 0.70, 13.60, matSofaGreen)));

            // Módulo Chaise-longue Keen: Base Oca com Baú de Arrumação (Z=10.90 a 11.90m, largura 1.00m)
            sofaKeenGroup.add(regKeenChaise(createBox(3.08, 0.03, 10.90, 4.44, 0.06, 11.90, matSofaGreen))); // fundo interior
            sofaKeenGroup.add(regKeenChaise(createBox(3.08, 0.06, 10.90, 3.12, 0.36, 11.90, matSofaGreen))); // lateral frente
            sofaKeenGroup.add(regKeenChaise(createBox(4.40, 0.06, 10.90, 4.44, 0.36, 11.90, matSofaGreen))); // lateral trás
            sofaKeenGroup.add(regKeenChaise(createBox(3.12, 0.06, 10.90, 4.40, 0.36, 10.94, matSofaGreen))); // lateral norte
            sofaKeenGroup.add(regKeenChaise(createBox(3.12, 0.06, 11.86, 4.40, 0.36, 11.90, matSofaGreen))); // lateral sul
            // Arrumação interior no baú: edredão dobrado e almofadas
            sofaKeenGroup.add(regKeenChaise(createBox(3.18, 0.06, 10.98, 4.34, 0.26, 11.82, matBedLinen)));
            sofaKeenGroup.add(regKeenChaise(createBox(3.28, 0.26, 11.04, 3.88, 0.33, 11.76, matBedLinen)));

            // Tampa rebatível da Chaise-longue Keen (Pivot no eixo posterior X=4.42, Y=0.36, Z=11.40)
            sofaKeenChaiseLid.position.set(4.42, 0.36, 11.40);
            sofaKeenChaiseLid.userData = { type: 'sofa-chaise', isOpen: false, targetRotZ: 0.0 };
            sofaKeenGroup.add(sofaKeenChaiseLid);

            // Almofadas da tampa rebatível da chaise (coordenadas locais relativas ao pivot Z=11.40)
            const keenChaiseCushion = createBox(-1.34, 0.0, -0.49, 0.02, 0.11, 0.49, matSofaGreen);
            keenChaiseCushion.userData = { type: 'sofa-chaise' };
            sofaKeenChaiseLid.add(keenChaiseCushion);
            sofaClickableObjects.push(keenChaiseCushion);

            const keenChaiseTab = createBox(-1.36, 0.02, -0.05, -1.34, 0.05, 0.05, matSofaFeet);
            keenChaiseTab.userData = { type: 'sofa-chaise' };
            sofaKeenChaiseLid.add(keenChaiseTab);
            sofaClickableObjects.push(keenChaiseTab);

            const keenChaiseLumbar = createBox(-0.24, 0.11, -0.47, 0.02, 0.41, 0.47, matSofaCushion);
            keenChaiseLumbar.userData = { type: 'sofa-chaise' };
            sofaKeenChaiseLid.add(keenChaiseLumbar);
            sofaClickableObjects.push(keenChaiseLumbar);

            sofaKeenGroup.add(regKeenChaise(createBox(4.40, 0.68, 10.91, 4.67, 0.98, 11.89, matSofaCushion))); // encosto fixo topo

            // Base estrutural fixa sob os 2 assentos normais Keen (Z=11.90 a 13.60m)
            sofaKeenGroup.add(regKeenBed(createBox(3.64, 0.03, 11.90, 4.44, 0.34, 13.60, matSofaGreen)));
            // Colchão de extensão de cama suplementar fixo (revelado quando os assentos deslizam para a frente, mesma cor que o sofá)
            sofaKeenGroup.add(regKeenBed(createBox(3.64, 0.22, 11.92, 4.40, 0.46, 13.58, matSofaGreen)));
            // Almofadas de encosto fixas (Assento Central: Z=11.90..12.75m, Assento Sul: Z=12.75..13.60m)
            sofaKeenGroup.add(regKeenBed(createBox(4.18, 0.47, 11.92, 4.44, 0.77, 12.73, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.40, 0.68, 11.91, 4.67, 0.98, 12.74, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.18, 0.47, 12.77, 4.44, 0.77, 13.58, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.40, 0.68, 12.76, 4.67, 0.98, 13.59, matSofaCushion)));

            // Assentos deslizantes Keen (Extensão da Cama para a frente em -X ao clicar)
            sofaKeenSlidingSeats.position.set(0, 0, 0);
            sofaKeenSlidingSeats.userData = { type: 'sofa-bed', isOpen: false, targetX: 0.0 };
            sofaKeenGroup.add(sofaKeenSlidingSeats);

            function addKeenSlidingMesh(m) {
                m.userData = { type: 'sofa-bed' };
                sofaKeenSlidingSeats.add(m);
                sofaClickableObjects.push(m);
                return m;
            }
            // Gavetão e almofadas deslizantes dos assentos
            addKeenSlidingMesh(createBox(3.58, 0.04, 11.92, 4.42, 0.36, 13.58, matSofaGreen));
            addKeenSlidingMesh(createBox(3.60, 0.36, 11.91, 4.44, 0.47, 12.74, matSofaGreen)); // assento central
            addKeenSlidingMesh(createBox(3.60, 0.36, 12.76, 4.44, 0.47, 13.59, matSofaGreen)); // assento sul
            addKeenSlidingMesh(createBox(3.55, 0.20, 12.70, 3.58, 0.24, 12.80, matSofaFeet)); // fita de puxar'''

    content = content[:start_idx] + sofa_block_new + content[end_idx:]

    # 4. switchSofaModel, updateSofaUIButtons, toggleSofaChaise, toggleSofaBed
    switch_fn_old = '''        // Alternar entre o Sofá KEEN e o Sofá CRAIG
        let activeSofaModel = 'keen';
        let currentSofaModel = 'keen';
        function switchSofaModel(model) {
            activeSofaModel = model;
            currentSofaModel = model;
            const isKeen = model === 'keen';
            const btnKeen = document.getElementById('btn-sofa-keen');
            const btnCraig = document.getElementById('btn-sofa-craig');
            if (btnKeen) btnKeen.classList.toggle('active', isKeen);
            if (btnCraig) btnCraig.classList.toggle('active', !isKeen);
            
            if (sofaKeenGroup) sofaKeenGroup.visible = isKeen;
            if (sofaCraigGroup) sofaCraigGroup.visible = !isKeen;

            updateSofaUIButtons();
        }

        function updateSofaUIButtons() {
            // Animações acionadas exclusivamente por clique direto no modelo 3D
        }'''

    switch_fn_new = '''        // Sofá KEEN 3 Lugares com Chaise Longue (3,00 m) - Modelo único mantido
        let activeSofaModel = 'keen';
        let currentSofaModel = 'keen';
        function switchSofaModel(model) {
            activeSofaModel = 'keen';
            currentSofaModel = 'keen';
            if (sofaKeenGroup) sofaKeenGroup.visible = true;
        }

        function updateSofaUIButtons() {
            // Animações acionadas exclusivamente por clique direto no modelo 3D
        }'''

    assert switch_fn_old in content, "switch_fn_old not found"
    content = content.replace(switch_fn_old, switch_fn_new, 1)

    toggles_old = '''        function toggleSofaChaise() {
            const isKeen = (activeSofaModel === 'keen');
            if (isKeen && sofaKeenChaiseLid) {
                sofaKeenChaiseLid.userData.isOpen = !sofaKeenChaiseLid.userData.isOpen;
                sofaKeenChaiseLid.userData.targetRotZ = sofaKeenChaiseLid.userData.isOpen ? -0.68 : 0.0;
                showFridgeToast(sofaKeenChaiseLid.userData.isOpen ? '📦 Baú da Chaise-longue Keen Aberto (Arrumação)' : '📦 Baú da Chaise-longue Keen Fechado');
            } else if (!isKeen && sofaCraigChaiseLid) {
                sofaCraigChaiseLid.userData.isOpen = !sofaCraigChaiseLid.userData.isOpen;
                sofaCraigChaiseLid.userData.targetRotZ = sofaCraigChaiseLid.userData.isOpen ? -0.68 : 0.0;
                showFridgeToast(sofaCraigChaiseLid.userData.isOpen ? '📦 Baú da Chaise-longue Craig Aberto (Arrumação)' : '📦 Baú da Chaise-longue Craig Fechado');
            }
            updateSofaUIButtons();
        }

        function toggleSofaBed() {
            const isKeen = (activeSofaModel === 'keen');
            if (isKeen && sofaKeenSlidingSeats) {
                sofaKeenSlidingSeats.userData.isOpen = !sofaKeenSlidingSeats.userData.isOpen;
                sofaKeenSlidingSeats.userData.targetX = sofaKeenSlidingSeats.userData.isOpen ? -0.52 : 0.0;
                showFridgeToast(sofaKeenSlidingSeats.userData.isOpen ? '🛏️ Cama do Sofá Keen Estendida (Modo Cama)' : '🛏️ Sofá Keen Recolhido');
            } else if (!isKeen && sofaCraigSlidingSeats) {
                sofaCraigSlidingSeats.userData.isOpen = !sofaCraigSlidingSeats.userData.isOpen;
                sofaCraigSlidingSeats.userData.targetX = sofaCraigSlidingSeats.userData.isOpen ? -0.55 : 0.0;
                showFridgeToast(sofaCraigSlidingSeats.userData.isOpen ? '🛏️ Cama do Sofá Craig Estendida (Modo Cama)' : '🛏️ Sofá Craig Recolhido');
            }
            updateSofaUIButtons();
        }'''

    toggles_new = '''        function toggleSofaChaise() {
            if (sofaKeenChaiseLid) {
                sofaKeenChaiseLid.userData.isOpen = !sofaKeenChaiseLid.userData.isOpen;
                sofaKeenChaiseLid.userData.targetRotZ = sofaKeenChaiseLid.userData.isOpen ? -0.68 : 0.0;
                showFridgeToast(sofaKeenChaiseLid.userData.isOpen ? '📦 Baú da Chaise-longue Keen Aberto (Arrumação)' : '📦 Baú da Chaise-longue Keen Fechado');
            }
            updateSofaUIButtons();
        }

        function toggleSofaBed() {
            if (sofaKeenSlidingSeats) {
                sofaKeenSlidingSeats.userData.isOpen = !sofaKeenSlidingSeats.userData.isOpen;
                sofaKeenSlidingSeats.userData.targetX = sofaKeenSlidingSeats.userData.isOpen ? -0.52 : 0.0;
                showFridgeToast(sofaKeenSlidingSeats.userData.isOpen ? '🛏️ Cama do Sofá Keen Estendida (Modo Cama)' : '🛏️ Sofá Keen Recolhido');
            }
            updateSofaUIButtons();
        }'''

    assert toggles_old in content, "toggles_old not found"
    content = content.replace(toggles_old, toggles_new, 1)

    # 5. Remove craig lerp from animate loop
    craig_lerp_old = '''            // Animação suave (lerp) do baú da chaise-longue e cama do sofá Craig
            if (sofaCraigChaiseLid) {
                sofaCraigChaiseLid.rotation.z = THREE.MathUtils.lerp(sofaCraigChaiseLid.rotation.z, sofaCraigChaiseLid.userData.targetRotZ || 0, 0.10);
            }
            if (sofaCraigSlidingSeats) {
                sofaCraigSlidingSeats.position.x = THREE.MathUtils.lerp(sofaCraigSlidingSeats.position.x, sofaCraigSlidingSeats.userData.targetX || 0, 0.10);
            }
'''
    assert craig_lerp_old in content, "craig_lerp_old not found"
    content = content.replace(craig_lerp_old, '', 1)

    # Write to index.html and Visualizador_3D_Casa.html
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)

    with open('Visualizador_3D_Casa.html', 'w', encoding='utf-8') as f:
        f.write(content)

    print("Successfully updated index.html and Visualizador_3D_Casa.html!")

if __name__ == '__main__':
    main()
