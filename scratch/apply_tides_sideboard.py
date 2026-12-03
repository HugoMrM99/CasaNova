import os

def update_files():
    for filename in ['index.html', 'Visualizador_3D_Casa.html']:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        # 1. Add Material for Walnut Tides
        mat_target = '''        const matAshWood = new THREE.MeshStandardMaterial({ 
            map: texAshWood, 
            roughness: 0.44, 
            metalness: 0.02 
        });'''
        mat_new = '''        const matAshWood = new THREE.MeshStandardMaterial({ 
            map: texAshWood, 
            roughness: 0.44, 
            metalness: 0.02 
        });

        // Aparador TIDES 170 Nogueira (Kenay Home: 170 x 40 x 80 cm)
        const texWalnutTides = createRealisticAshWoodTexture('#4E3727');
        const matWalnutTides = new THREE.MeshStandardMaterial({
            map: texWalnutTides,
            color: 0x583E2D, // Nogueira Terra Walnut (Kenay Home)
            roughness: 0.40,
            metalness: 0.02
        });'''
        assert mat_target in content, f"mat_target not found in {filename}"
        content = content.replace(mat_target, mat_new, 1)

        # 2. Add Groups and Clickables
        click_target = '''        const tvClickableObjects = [];
        let currentTvSize = 65;'''
        click_new = '''        const tvClickableObjects = [];
        let currentTvSize = 65;

        // Aparador Tides 170 Nogueira (Kenay Home)
        const sideboardTidesGroup = new THREE.Group();
        const sideboardClickableObjects = [];'''
        assert click_target in content, f"click_target not found in {filename}"
        content = content.replace(click_target, click_new, 1)

        # 3. Add Sidebar UI Button
        ui_target = '''                <div>
                    <div class="section-title">Tamanho da Televisão</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-tv-65" onclick="setTvSize(65)">📺 65" (165 cm)</button>
                        <button class="btn" id="btn-tv-75" onclick="setTvSize(75)">📺 75" (190 cm)</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Alterna entre ecrã OLED de 65 polegadas ou 75 polegadas no painel da sala (ou clica na TV no 3D).
                    </div>
                </div>'''
        ui_new = '''                <div>
                    <div class="section-title">Tamanho da Televisão</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-tv-65" onclick="setTvSize(65)">📺 65" (165 cm)</button>
                        <button class="btn" id="btn-tv-75" onclick="setTvSize(75)">📺 75" (190 cm)</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Alterna entre ecrã OLED de 65 polegadas ou 75 polegadas no painel da sala (ou clica na TV no 3D).
                    </div>
                </div>

                <div>
                    <div class="section-title">Aparador de Jantar</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-sideboard-toggle" onclick="toggleSideboard()">🗄️ Aparador Tides 170</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Aparador Tides 170 em nogueira (Kenay Home) encostado à parede norte paralelamente à mesa de jantar.
                    </div>
                </div>'''
        assert ui_target in content, f"ui_target not found in {filename}"
        content = content.replace(ui_target, ui_new, 1)

        # 4. Add 3D Sideboard Geometry in buildLooseFurniture
        geo_target = '''            chairsConfig.forEach((cfg, idx) => {
                looseFurnitureGroup.add(createAuraChair(idx, cfg.retracted, cfg.extended));
            });'''
        geo_new = '''            chairsConfig.forEach((cfg, idx) => {
                looseFurnitureGroup.add(createAuraChair(idx, cfg.retracted, cfg.extended));
            });

            // ========================================================
            // E. APARADOR TIDES 170 CM NOGUEIRA - KENAY HOME (170 x 40 x 80 cm)
            // Paralelo à mesa de jantar, encostado à parede Norte da sala (Z=7.20 a 7.60 m, X=1.65 a 3.35 m)
            // ========================================================
            looseFurnitureGroup.add(sideboardTidesGroup);

            function addSideboardPart(mesh) {
                mesh.userData = { type: 'sideboard' };
                sideboardTidesGroup.add(mesh);
                sideboardClickableObjects.push(mesh);
                return mesh;
            }

            // Pés metálicos cilíndricos/quadrados (15 cm de altura, acabamento preto mate)
            addSideboardPart(createBox(1.68, 0.0, 7.23, 1.72, 0.15, 7.27, matFrames)); // Pé Noroeste
            addSideboardPart(createBox(1.68, 0.0, 7.53, 1.72, 0.15, 7.57, matFrames)); // Pé Sudoeste
            addSideboardPart(createBox(3.28, 0.0, 7.23, 3.32, 0.15, 7.27, matFrames)); // Pé Nordeste
            addSideboardPart(createBox(3.28, 0.0, 7.53, 3.32, 0.15, 7.57, matFrames)); // Pé Sudeste
            addSideboardPart(createBox(2.48, 0.0, 7.38, 2.52, 0.15, 7.42, matFrames)); // Pé central de apoio
            // Calhas estruturais inferiores dos pés
            addSideboardPart(createBox(1.70, 0.12, 7.24, 3.30, 0.15, 7.26, matFrames));
            addSideboardPart(createBox(1.70, 0.12, 7.54, 3.30, 0.15, 7.56, matFrames));
            addSideboardPart(createBox(1.70, 0.12, 7.26, 1.72, 0.15, 7.54, matFrames));
            addSideboardPart(createBox(3.28, 0.12, 7.26, 3.30, 0.15, 7.54, matFrames));

            // Corpo principal em Nogueira Terra Walnut (Y=0.15 a 0.80 m, Z=7.20 a 7.60 m, X=1.65 a 3.35 m)
            // Base inferior
            addSideboardPart(createBox(1.65, 0.15, 7.20, 3.35, 0.17, 7.60, matWalnutTides));
            // Tampo superior elegante com remate chanfrado
            addSideboardPart(createBox(1.64, 0.78, 7.19, 3.36, 0.80, 7.61, matWalnutTides));
            // Painéis laterais exteriores
            addSideboardPart(createBox(1.65, 0.17, 7.20, 1.67, 0.78, 7.60, matWalnutTides)); // Lateral esquerda
            addSideboardPart(createBox(3.33, 0.17, 7.20, 3.35, 0.78, 7.60, matWalnutTides)); // Lateral direita
            // Traseira de remate
            addSideboardPart(createBox(1.67, 0.17, 7.20, 3.33, 0.78, 7.22, matWalnutTides));
            // Divisórias e prateleiras interiores
            addSideboardPart(createBox(2.49, 0.17, 7.22, 2.51, 0.78, 7.58, matWalnutTides)); // Divisória central
            addSideboardPart(createBox(1.67, 0.46, 7.22, 2.49, 0.48, 7.57, matWalnutTides)); // Prateleira esquerda
            addSideboardPart(createBox(2.51, 0.46, 7.22, 3.33, 0.48, 7.57, matWalnutTides)); // Prateleira direita

            // 4 Portas com acabamento de riscas assimétricas (ripado icónico Tides Kenay Home)
            // Porta 1 (X=1.675 a 2.080)
            addSideboardPart(createBox(1.675, 0.175, 7.58, 2.080, 0.775, 7.60, matWalnutTides));
            addSideboardPart(createBox(1.70, 0.18, 7.60, 1.73, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(1.77, 0.18, 7.60, 1.81, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(1.87, 0.18, 7.60, 1.92, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(1.99, 0.18, 7.60, 2.05, 0.77, 7.612, matWalnutTides));

            // Porta 2 (X=2.090 a 2.495)
            addSideboardPart(createBox(2.090, 0.175, 7.58, 2.495, 0.775, 7.60, matWalnutTides));
            addSideboardPart(createBox(2.11, 0.18, 7.60, 2.16, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(2.22, 0.18, 7.60, 2.25, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(2.31, 0.18, 7.60, 2.37, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(2.42, 0.18, 7.60, 2.47, 0.77, 7.612, matWalnutTides));

            // Porta 3 (X=2.505 a 2.910)
            addSideboardPart(createBox(2.505, 0.175, 7.58, 2.910, 0.775, 7.60, matWalnutTides));
            addSideboardPart(createBox(2.53, 0.18, 7.60, 2.58, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(2.64, 0.18, 7.60, 2.67, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(2.73, 0.18, 7.60, 2.79, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(2.84, 0.18, 7.60, 2.89, 0.77, 7.612, matWalnutTides));

            // Porta 4 (X=2.920 a 3.325)
            addSideboardPart(createBox(2.920, 0.175, 7.58, 3.325, 0.775, 7.60, matWalnutTides));
            addSideboardPart(createBox(2.95, 0.18, 7.60, 3.01, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(3.07, 0.18, 7.60, 3.10, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(3.16, 0.18, 7.60, 3.22, 0.77, 7.612, matWalnutTides));
            addSideboardPart(createBox(3.27, 0.18, 7.60, 3.31, 0.77, 7.612, matWalnutTides));

            // Elementos Decorativos sobre o Aparador Tides
            // 1. Espelho decorativo contemporâneo redondo na parede acima do aparador
            const mirrorDiscGeo = new THREE.CylinderGeometry(0.35, 0.35, 0.015, 36);
            mirrorDiscGeo.rotateX(Math.PI / 2);
            const mirrorFrame = new THREE.Mesh(mirrorDiscGeo, matFrames);
            mirrorFrame.position.set(2.50, 1.25, 7.21);
            addSideboardPart(mirrorFrame);

            const mirrorInnerGeo = new THREE.CylinderGeometry(0.33, 0.33, 0.016, 36);
            mirrorInnerGeo.rotateX(Math.PI / 2);
            const mirrorGlass = new THREE.Mesh(mirrorInnerGeo, matInox);
            mirrorGlass.position.set(2.50, 1.25, 7.215);
            addSideboardPart(mirrorGlass);

            // 2. Jarra de cerâmica artística com formato orgânico e ramos
            addSideboardPart(createBox(1.80, 0.80, 7.35, 1.90, 1.02, 7.45, matSanitary));
            addSideboardPart(createBox(1.82, 1.02, 7.37, 1.88, 1.15, 7.43, matKitchenCabinets));

            // 3. Taça escultural em mármore
            addSideboardPart(createBox(3.05, 0.80, 7.34, 3.22, 0.86, 7.46, matFloorCalacatta));'''
        assert geo_target in content, f"geo_target not found in {filename}"
        content = content.replace(geo_target, geo_new, 1)

        # 5. Add toggleSideboard function
        toggle_target = '''        function toggleBadges() {
            badgesVisible = !badgesVisible;
            labelsContainer.style.display = badgesVisible ? 'block' : 'none';
            document.getElementById('btn-badges-toggle').classList.toggle('active', badgesVisible);
        }'''
        toggle_new = '''        function toggleBadges() {
            badgesVisible = !badgesVisible;
            labelsContainer.style.display = badgesVisible ? 'block' : 'none';
            document.getElementById('btn-badges-toggle').classList.toggle('active', badgesVisible);
        }

        let sideboardVisible = true;
        function toggleSideboard() {
            sideboardVisible = !sideboardVisible;
            if (sideboardTidesGroup) {
                sideboardTidesGroup.visible = sideboardVisible;
            }
            const btn = document.getElementById('btn-sideboard-toggle');
            if (btn) {
                btn.classList.toggle('active', sideboardVisible);
                btn.textContent = sideboardVisible ? '🗄️ Aparador Tides 170' : '🚫 Sem Aparador';
            }
            showFridgeToast(sideboardVisible ? '🗄️ Aparador Tides 170 Nogueira Adicionado' : '🚫 Aparador Tides 170 Removido');
        }'''
        assert toggle_target in content, f"toggle_target not found in {filename}"
        content = content.replace(toggle_target, toggle_new, 1)

        # 6. Add to raycaster pointerup and pointermove
        all_clickables_target = '''                const allClickables = [
                    ...fridgeClickableObjects, 
                    ...chairClickableObjects, 
                    ...sofaClickableObjects, 
                    ...ovenClickableObjects, 
                    ...tvClickableObjects, 
                    ...windowClickableObjects,
                    ...tableClickableObjects
                ];'''
        all_clickables_new = '''                const allClickables = [
                    ...fridgeClickableObjects, 
                    ...chairClickableObjects, 
                    ...sofaClickableObjects, 
                    ...ovenClickableObjects, 
                    ...tvClickableObjects, 
                    ...windowClickableObjects,
                    ...tableClickableObjects,
                    ...sideboardClickableObjects
                ];'''
        # Replace both occurrences (pointerup and pointermove)
        assert all_clickables_target in content, f"all_clickables_target not found in {filename}"
        content = content.replace(all_clickables_target, all_clickables_new)

        # Raycaster action for sideboard
        action_target = '''} else if (uType === 'dining-table') {
                        toggleTableExtension();'''
        action_new = '''} else if (uType === 'sideboard') {
                        showFridgeToast('🗄️ Aparador Tides 170 Nogueira (Kenay Home: 170 × 40 × 80 cm)');
                    } else if (uType === 'dining-table') {
                        toggleTableExtension();'''
        assert action_target in content, f"action_target not found in {filename}"
        content = content.replace(action_target, action_new, 1)

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Successfully updated {filename}")

if __name__ == '__main__':
    update_files()
