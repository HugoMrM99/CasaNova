import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add UI buttons for Dining Table in side panel HTML (after TV size section)
tv_ui_old = """                <div>
                    <div class="section-title">Tamanho da Televisão</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-tv-65" onclick="setTvSize(65)">📺 65" (165 cm)</button>
                        <button class="btn" id="btn-tv-75" onclick="setTvSize(75)">📺 75" (190 cm)</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Alterna entre ecrã OLED de 65 polegadas ou 75 polegadas no painel da sala (ou clica na TV no 3D).
                    </div>
                </div>"""

table_ui_add = """                <div>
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
                    <div class="section-title">Mesa de Jantar Nuveta</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-table-retracted" onclick="setTableExtension(false)">🍽️ 220 cm (Fechada)</button>
                        <button class="btn" id="btn-table-extended" onclick="setTableExtension(true)">🍽️ 280 cm (Estendida)</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Clica na mesa de jantar no 3D para estender ou recolher o tampo e redistribuir as cadeiras.
                    </div>
                </div>"""

assert tv_ui_old in content, "Could not find tv_ui_old"
content = content.replace(tv_ui_old, table_ui_add)

# 2. Add table variables in JS declarations
vars_anchor = """        // Componentes Interativos da Televisão (65" vs 75")
        const tvGroup = new THREE.Group();
        const tv65Group = new THREE.Group();
        const tv75Group = new THREE.Group();
        const tvClickableObjects = [];
        let currentTvSize = 65;"""

vars_add = """        // Componentes Interativos da Televisão (65" vs 75")
        const tvGroup = new THREE.Group();
        const tv65Group = new THREE.Group();
        const tv75Group = new THREE.Group();
        const tvClickableObjects = [];
        let currentTvSize = 65;

        // Componentes Interativos da Mesa de Jantar Nuveta (220 cm vs 280 cm)
        const diningTableMasterGroup = new THREE.Group();
        const tableWestHalfGroup = new THREE.Group();
        const tableEastHalfGroup = new THREE.Group();
        const tableCenterLeafGroup = new THREE.Group();
        const tableClickableObjects = [];
        let isTableExtended = false; // Inicia na posição recolhida (220 cm) conforme solicitado
        let tableExtensionProgress = 0.0;
        let targetTableExtension = 0.0;"""

assert vars_anchor in content, "Could not find vars_anchor"
content = content.replace(vars_anchor, vars_add)

# 3. Update createAuraChair function to take index, posRetracted and posExtended
chair_fn_old = """        // Função para construir a Cadeira de Jantar AURA (Northdeco - Nogal/Verde)
        // Mais próxima da mesa e com animação de puxar/arrumar ao clicar
        function createAuraChair(cx, cz, facingAngleRad, isNorth = true) {
            const chairGroup = new THREE.Group();
            chairGroup.position.set(cx, 0, cz);
            chairGroup.rotation.y = facingAngleRad;
            chairGroup.userData = {
                type: 'chair',
                isNorth: isNorth,
                isPulled: false,
                tuckedZ: cz,
                pulledZ: isNorth ? (cz - 0.42) : (cz + 0.42),
                targetZ: cz
            };

            function addChairPart(mesh) {
                mesh.userData = { type: 'chair', chairGroup: chairGroup };
                chairGroup.add(mesh);
                chairClickableObjects.push(mesh);
                return mesh;
            }

            // Pernas em metal com efeito nogueira (4 pernas)
            // Dianteiras (altura 41 cm)
            addChairPart(createBox(-0.21, 0.0, 0.16, -0.17, 0.41, 0.20, matAuraLegs));
            addChairPart(createBox(0.17, 0.0, 0.16, 0.21, 0.41, 0.20, matAuraLegs));
            // Traseiras (sobem do chão até à base do encosto: 65 cm)
            addChairPart(createBox(-0.19, 0.0, -0.19, -0.15, 0.65, -0.15, matAuraLegs));
            addChairPart(createBox(0.15, 0.0, -0.19, 0.19, 0.65, -0.15, matAuraLegs));
            // Estrutura de travessa sob o assento
            addChairPart(createBox(-0.18, 0.38, -0.16, 0.18, 0.41, 0.17, matAuraLegs));

            // Assento redondo almofadado em tecido verde (altura do assento = 46 cm)
            const seatGeo = new THREE.CylinderGeometry(0.24, 0.24, 0.06, 24);
            seatGeo.scale(1.0, 1.0, 0.95);
            const seatMesh = new THREE.Mesh(seatGeo, matAuraFabric);
            seatMesh.position.set(0, 0.43, 0.01);
            seatMesh.castShadow = true;
            seatMesh.receiveShadow = true;
            addChairPart(seatMesh);

            // Encosto curvo envolvente característico da cadeira Aura (altura 77 cm)
            // Centro acolchoado
            addChairPart(createBox(-0.19, 0.62, -0.19, 0.19, 0.77, -0.12, matAuraFabric));
            // Abas curvas laterais envolventes
            addChairPart(createBox(-0.24, 0.62, -0.16, -0.18, 0.77, -0.07, matAuraFabric));
            addChairPart(createBox(0.18, 0.62, -0.16, 0.24, 0.77, -0.07, matAuraFabric));

            animatedChairs.push(chairGroup);
            return chairGroup;
        }"""

chair_fn_new = """        // Função para construir a Cadeira de Jantar AURA (Northdeco - Nogal/Verde)
        // Adaptada para 2 configurações de mesa (220 cm recolhida vs 280 cm estendida) e animação por clique
        function createAuraChair(idx, posRetracted, posExtended) {
            const chairGroup = new THREE.Group();
            // Inicia na posição recolhida (mesa 220 cm)
            chairGroup.position.set(posRetracted.tucked.x, 0, posRetracted.tucked.z);
            chairGroup.rotation.y = posRetracted.rotY;
            chairGroup.userData = {
                type: 'chair',
                chairGroup: chairGroup,
                index: idx,
                isPulled: false,
                posRetracted: posRetracted,
                posExtended: posExtended
            };

            function addChairPart(mesh) {
                mesh.userData = { type: 'chair', chairGroup: chairGroup };
                chairGroup.add(mesh);
                chairClickableObjects.push(mesh);
                return mesh;
            }

            // Pernas em metal com efeito nogueira (4 pernas)
            // Dianteiras (altura 41 cm)
            addChairPart(createBox(-0.21, 0.0, 0.16, -0.17, 0.41, 0.20, matAuraLegs));
            addChairPart(createBox(0.17, 0.0, 0.16, 0.21, 0.41, 0.20, matAuraLegs));
            // Traseiras (sobem do chão até à base do encosto: 65 cm)
            addChairPart(createBox(-0.19, 0.0, -0.19, -0.15, 0.65, -0.15, matAuraLegs));
            addChairPart(createBox(0.15, 0.0, -0.19, 0.19, 0.65, -0.15, matAuraLegs));
            // Estrutura de travessa sob o assento
            addChairPart(createBox(-0.18, 0.38, -0.16, 0.18, 0.41, 0.17, matAuraLegs));

            // Assento redondo almofadado em tecido verde (altura do assento = 46 cm)
            const seatGeo = new THREE.CylinderGeometry(0.24, 0.24, 0.06, 24);
            seatGeo.scale(1.0, 1.0, 0.95);
            const seatMesh = new THREE.Mesh(seatGeo, matAuraFabric);
            seatMesh.position.set(0, 0.43, 0.01);
            seatMesh.castShadow = true;
            seatMesh.receiveShadow = true;
            addChairPart(seatMesh);

            // Encosto curvo envolvente característico da cadeira Aura (altura 77 cm)
            // Centro acolchoado
            addChairPart(createBox(-0.19, 0.62, -0.19, 0.19, 0.77, -0.12, matAuraFabric));
            // Abas curvas laterais envolventes
            addChairPart(createBox(-0.24, 0.62, -0.16, -0.18, 0.77, -0.07, matAuraFabric));
            addChairPart(createBox(0.18, 0.62, -0.16, 0.24, 0.77, -0.07, matAuraFabric));

            animatedChairs.push(chairGroup);
            return chairGroup;
        }"""

assert chair_fn_old in content, "Could not find chair_fn_old"
content = content.replace(chair_fn_old, chair_fn_new)

# 4. Replace dining table and chairs setup in buildLooseFurniture
table_setup_old = """            // C. MESA DE JANTAR OVAL EXTENSÍVEL NUVETA (SKLUM) - LARGURA TOTAL ESTENDIDA (280 x 110 x 76 cm)
            // Em MDF e Folheado de Freixo Escuro (#534334)
            // Cotas oficiais estendida: Comprimento 280 cm (X=1.10 a 3.90m), Largura 110 cm (Z=8.20 a 9.30m), Altura 76 cm
            // Tampo elíptico contínuo com acabamento mate e veio orgânico
            looseFurnitureGroup.add(createOvalTableMesh(2.50, 0.73, 8.75, 2.80, 1.10, 0.03, matAshWood));

            // Bases / Pés Esculturais Curvos Nuveta em Freixo Escuro (2 pedestais curvos maciços)
            // Orientação correta: curva alargada ao longo da profundidade da mesa (eixo Z), e perfil estreito ao longo do comprimento (eixo X)
            // Pedestal Oeste (X=1.85m, Z=8.75m, altura 73 cm de Y=0 a 0.73m)
            const legGeo1 = new THREE.CylinderGeometry(0.18, 0.22, 0.73, 32);
            legGeo1.scale(0.70, 1.0, 1.35); // rodado 90 graus: largo em Z (profundidade), estreito em X (comprimento)
            const legMesh1 = new THREE.Mesh(legGeo1, matAshWood);
            legMesh1.position.set(1.85, 0.365, 8.75);
            legMesh1.castShadow = true;
            legMesh1.receiveShadow = true;
            looseFurnitureGroup.add(legMesh1);

            // Pedestal Este (X=3.15m, Z=8.75m, altura 73 cm de Y=0 a 0.73m)
            const legGeo2 = new THREE.CylinderGeometry(0.18, 0.22, 0.73, 32);
            legGeo2.scale(0.70, 1.0, 1.35);
            const legMesh2 = new THREE.Mesh(legGeo2, matAshWood);
            legMesh2.position.set(3.15, 0.365, 8.75);
            legMesh2.castShadow = true;
            legMesh2.receiveShadow = true;
            looseFurnitureGroup.add(legMesh2);

            // Base de apoio oculta estrutural sob o tampo
            looseFurnitureGroup.add(createBox(1.65, 0.69, 8.60, 3.35, 0.73, 8.90, matAshWood));

            // 6 CADEIRAS DE JANTAR AURA (NORTHDECO - NOGAL / VERDE) INTERATIVAS
            // Mais próximas da mesa (Z=8.16 a Norte e Z=9.34 a Sul) com animação suave de deslizar ao clicar
            // Lado Norte (3 cadeiras debaixo do tampo viradas para Sul):
            looseFurnitureGroup.add(createAuraChair(1.50, 8.16, 0, true)); // Norte-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 8.16, 0, true)); // Norte-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 8.16, 0, true)); // Norte-Este

            // Lado Sul (3 cadeiras debaixo do tampo viradas para Norte):
            looseFurnitureGroup.add(createAuraChair(1.50, 9.34, Math.PI, false)); // Sul-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 9.34, Math.PI, false)); // Sul-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 9.34, Math.PI, false)); // Sul-Este"""

table_setup_new = """            // C. MESA DE JANTAR OVAL EXTENSÍVEL NUVETA (SKLUM) INTERATIVA (220 cm vs 280 cm)
            // Em MDF e Folheado de Freixo Escuro (#534334)
            // Dimensão 1 (Recolhida): 220 x 110 x 76 cm (Inicia nesta posição)
            // Dimensão 2 (Estendida): 280 x 110 x 76 cm (+60 cm por abertura da folha central)
            diningTableMasterGroup.position.set(2.50, 0, 8.75);
            looseFurnitureGroup.add(diningTableMasterGroup);

            function addTablePart(group, mesh) {
                mesh.userData = { type: 'dining-table' };
                group.add(mesh);
                tableClickableObjects.push(mesh);
                return mesh;
            }

            // 1. Pedestais / Pés Esculturais Curvos Nuveta em Freixo Escuro (2 pedestais maciços curvos)
            // Pedestal Oeste (world X=1.85m, Z=8.75m, local x=-0.65m)
            const legGeo1 = new THREE.CylinderGeometry(0.18, 0.22, 0.73, 32);
            legGeo1.scale(0.70, 1.0, 1.35); // largo em Z (profundidade), estreito em X (comprimento)
            const legMesh1 = new THREE.Mesh(legGeo1, matAshWood);
            legMesh1.position.set(-0.65, 0.365, 0);
            legMesh1.castShadow = true;
            legMesh1.receiveShadow = true;
            addTablePart(diningTableMasterGroup, legMesh1);

            // Pedestal Este (world X=3.15m, Z=8.75m, local x=+0.65m)
            const legGeo2 = new THREE.CylinderGeometry(0.18, 0.22, 0.73, 32);
            legGeo2.scale(0.70, 1.0, 1.35);
            const legMesh2 = new THREE.Mesh(legGeo2, matAshWood);
            legMesh2.position.set(0.65, 0.365, 0);
            legMesh2.castShadow = true;
            legMesh2.receiveShadow = true;
            addTablePart(diningTableMasterGroup, legMesh2);

            // Calha estrutural sob o tampo
            addTablePart(diningTableMasterGroup, createBox(-0.85, 0.69, -0.15, 0.85, 0.73, 0.15, matAshWood));

            // 2. Tampos Móveis com Extrusão Orgânica Bevel
            const rTable = 0.55;
            const halfStraightRetracted = 0.55; // 220 cm total: 110 cm reto (half=0.55) + 2x0.55 arcos
            const extrudeSettingsTable = {
                depth: 0.03,
                bevelEnabled: true,
                bevelSegments: 4,
                steps: 1,
                bevelSize: 0.010,
                bevelThickness: 0.008
            };

            // Metade Oeste do Tampo (Semi-oval com topo curvo a Oeste)
            const westShape = new THREE.Shape();
            westShape.moveTo(0, rTable);
            westShape.lineTo(-halfStraightRetracted, rTable);
            westShape.absarc(-halfStraightRetracted, 0, rTable, Math.PI / 2, 3 * Math.PI / 2, false);
            westShape.lineTo(0, -rTable);
            westShape.lineTo(0, rTable);
            const geoWest = new THREE.ExtrudeGeometry(westShape, extrudeSettingsTable);
            geoWest.rotateX(Math.PI / 2);
            const meshWest = new THREE.Mesh(geoWest, matAshWood);
            meshWest.position.set(0, 0.73 + 0.03, 0);
            meshWest.castShadow = true;
            meshWest.receiveShadow = true;
            addTablePart(tableWestHalfGroup, meshWest);
            diningTableMasterGroup.add(tableWestHalfGroup);

            // Metade Este do Tampo (Semi-oval com topo curvo a Este)
            const eastShape = new THREE.Shape();
            eastShape.moveTo(0, -rTable);
            eastShape.lineTo(halfStraightRetracted, -rTable);
            eastShape.absarc(halfStraightRetracted, 0, rTable, -Math.PI / 2, Math.PI / 2, false);
            eastShape.lineTo(0, rTable);
            eastShape.lineTo(0, -rTable);
            const geoEast = new THREE.ExtrudeGeometry(eastShape, extrudeSettingsTable);
            geoEast.rotateX(Math.PI / 2);
            const meshEast = new THREE.Mesh(geoEast, matAshWood);
            meshEast.position.set(0, 0.73 + 0.03, 0);
            meshEast.castShadow = true;
            meshEast.receiveShadow = true;
            addTablePart(tableEastHalfGroup, meshEast);
            diningTableMasterGroup.add(tableEastHalfGroup);

            // Folha de Extensão Central (Comprimento 60 cm de X=-0.30 a +0.30, Profundidade 110 cm de Z=-0.55 a +0.55)
            const centerShape = new THREE.Shape();
            centerShape.moveTo(-0.30, -rTable);
            centerShape.lineTo(0.30, -rTable);
            centerShape.lineTo(0.30, rTable);
            centerShape.lineTo(-0.30, rTable);
            centerShape.lineTo(-0.30, -rTable);
            const geoCenter = new THREE.ExtrudeGeometry(centerShape, extrudeSettingsTable);
            geoCenter.rotateX(Math.PI / 2);
            const meshCenter = new THREE.Mesh(geoCenter, matAshWood);
            meshCenter.position.set(0, 0.73 + 0.03, 0);
            meshCenter.castShadow = true;
            meshCenter.receiveShadow = true;
            addTablePart(tableCenterLeafGroup, meshCenter);
            diningTableMasterGroup.add(tableCenterLeafGroup);

            // Configuração Inicial da Mesa: Recolhida (220 cm)
            tableWestHalfGroup.position.set(0, 0, 0);
            tableEastHalfGroup.position.set(0, 0, 0);
            tableCenterLeafGroup.position.set(0, 0, 0);
            tableCenterLeafGroup.scale.set(0.001, 1, 1);
            tableCenterLeafGroup.visible = false;

            // 3. 6 CADEIRAS DE JANTAR AURA (NORTHDECO - NOGAL / VERDE) INTERATIVAS
            // Começam na configuração recolhida: 2 nos topos curvos (Oeste e Este) e 4 nas laterais (2 a Norte, 2 a Sul)
            // Quando estendida: 3 de cada lado (3 a Norte, 3 a Sul)
            const chairsConfig = [
                // Cadeira 0: Topo Curvo Oeste (quando recolhida) -> Lado Norte-Oeste (quando estendida)
                {
                    retracted: {
                        tucked: { x: 0.90, z: 8.75 },
                        pulled: { x: 0.50, z: 8.75 },
                        rotY: Math.PI / 2 // virada para Este (para a mesa)
                    },
                    extended: {
                        tucked: { x: 1.50, z: 8.16 },
                        pulled: { x: 1.50, z: 7.74 },
                        rotY: 0 // virada para Sul
                    }
                },
                // Cadeira 1: Norte-Oeste (recolhida) -> Norte-Centro (estendida)
                {
                    retracted: {
                        tucked: { x: 2.10, z: 8.16 },
                        pulled: { x: 2.10, z: 7.74 },
                        rotY: 0
                    },
                    extended: {
                        tucked: { x: 2.50, z: 8.16 },
                        pulled: { x: 2.50, z: 7.74 },
                        rotY: 0
                    }
                },
                // Cadeira 2: Norte-Este (recolhida) -> Norte-Este (estendida)
                {
                    retracted: {
                        tucked: { x: 2.90, z: 8.16 },
                        pulled: { x: 2.90, z: 7.74 },
                        rotY: 0
                    },
                    extended: {
                        tucked: { x: 3.50, z: 8.16 },
                        pulled: { x: 3.50, z: 7.74 },
                        rotY: 0
                    }
                },
                // Cadeira 3: Sul-Oeste (recolhida) -> Sul-Oeste (estendida)
                {
                    retracted: {
                        tucked: { x: 2.10, z: 9.34 },
                        pulled: { x: 2.10, z: 9.76 },
                        rotY: Math.PI // virada para Norte
                    },
                    extended: {
                        tucked: { x: 1.50, z: 9.34 },
                        pulled: { x: 1.50, z: 9.76 },
                        rotY: Math.PI
                    }
                },
                // Cadeira 4: Sul-Este (recolhida) -> Sul-Centro (estendida)
                {
                    retracted: {
                        tucked: { x: 2.90, z: 9.34 },
                        pulled: { x: 2.90, z: 9.76 },
                        rotY: Math.PI
                    },
                    extended: {
                        tucked: { x: 2.50, z: 9.34 },
                        pulled: { x: 2.50, z: 9.76 },
                        rotY: Math.PI
                    }
                },
                // Cadeira 5: Topo Curvo Este (quando recolhida) -> Lado Sul-Este (quando estendida)
                {
                    retracted: {
                        tucked: { x: 4.10, z: 8.75 },
                        pulled: { x: 4.50, z: 8.75 },
                        rotY: 3 * Math.PI / 2 // virada para Oeste (para a mesa)
                    },
                    extended: {
                        tucked: { x: 3.50, z: 9.34 },
                        pulled: { x: 3.50, z: 9.76 },
                        rotY: Math.PI // virada para Norte
                    }
                }
            ];

            chairsConfig.forEach((cfg, idx) => {
                looseFurnitureGroup.add(createAuraChair(idx, cfg.retracted, cfg.extended));
            });"""

assert table_setup_old in content, "Could not find table_setup_old"
content = content.replace(table_setup_old, table_setup_new)

# 5. Add setTableExtension and toggleTableExtension functions
fn_anchor = """        function toggleOven() {
            isOvenOpen = !isOvenOpen;
            showFridgeToast(isOvenOpen ? '🔥 Forno Multifunções Embutido: Porta Aberta (Luz Halogéneo ON)' : '🔥 Forno Multifunções: Porta Fechada');
        }"""

fn_add = """        function toggleOven() {
            isOvenOpen = !isOvenOpen;
            showFridgeToast(isOvenOpen ? '🔥 Forno Multifunções Embutido: Porta Aberta (Luz Halogéneo ON)' : '🔥 Forno Multifunções: Porta Fechada');
        }

        function setTableExtension(extended) {
            isTableExtended = extended;
            targetTableExtension = isTableExtended ? 1.0 : 0.0;

            const btnRetracted = document.getElementById('btn-table-retracted');
            const btnExtended = document.getElementById('btn-table-extended');
            if (btnRetracted) btnRetracted.classList.toggle('active', !isTableExtended);
            if (btnExtended) btnExtended.classList.toggle('active', isTableExtended);

            showFridgeToast(isTableExtended 
                ? '🍽️ Mesa de Jantar Nuveta: Estendida para 280 cm (3 cadeiras de cada lado)' 
                : '🍽️ Mesa de Jantar Nuveta: Recolhida para 220 cm (2 cadeiras nos topos curvos)');
        }

        function toggleTableExtension() {
            setTableExtension(!isTableExtended);
        }"""

assert fn_anchor in content, "Could not find fn_anchor"
content = content.replace(fn_anchor, fn_add)

# 6. Update setupFridgeInteraction (raycasting for dining-table)
interact_old = """                const allClickables = [
                    ...fridgeClickableObjects, 
                    ...chairClickableObjects, 
                    ...sofaClickableObjects, 
                    ...ovenClickableObjects, 
                    ...tvClickableObjects, 
                    ...windowClickableObjects
                ];
                const hits = raycaster.intersectObjects(allClickables, true);
                if (hits.length > 0) {
                    let cur = hits[0].object;
                    while (cur && !cur.userData?.type && cur.parent) cur = cur.parent;
                    const uType = cur?.userData?.type;
                    if (uType === 'fridge') {
                        toggleFridge();
                    } else if (uType === 'freezer') {
                        toggleFreezer();
                    } else if (uType === 'chair') {
                        const chair = cur.userData.chairGroup;
                        if (chair) {
                            chair.userData.isPulled = !chair.userData.isPulled;
                            chair.userData.targetZ = chair.userData.isPulled ? chair.userData.pulledZ : chair.userData.tuckedZ;
                            showFridgeToast(chair.userData.isPulled ? '🪑 Cadeira puxada para fora' : '🪑 Cadeira arrumada debaixo da mesa');
                        }
                    } else if (uType === 'sofa-chaise') {
                        toggleSofaChaise();
                    } else if (uType === 'sofa-bed') {
                        toggleSofaBed();
                    } else if (uType === 'oven') {
                        toggleOven();
                    } else if (uType === 'tv') {
                        setTvSize(currentTvSize === 65 ? 75 : 65);
                    } else if (uType === 'window') {
                        toggleWindow(cur.userData.windowId);
                    }
                }
            });

            renderer.domElement.addEventListener('pointermove', (e) => {
                const rect = renderer.domElement.getBoundingClientRect();
                mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
                mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

                raycaster.setFromCamera(mouse, camera);
                const allClickables = [
                    ...fridgeClickableObjects, 
                    ...chairClickableObjects, 
                    ...sofaClickableObjects, 
                    ...ovenClickableObjects, 
                    ...tvClickableObjects, 
                    ...windowClickableObjects
                ];"""

interact_new = """                const allClickables = [
                    ...fridgeClickableObjects, 
                    ...chairClickableObjects, 
                    ...sofaClickableObjects, 
                    ...ovenClickableObjects, 
                    ...tvClickableObjects, 
                    ...windowClickableObjects,
                    ...tableClickableObjects
                ];
                const hits = raycaster.intersectObjects(allClickables, true);
                if (hits.length > 0) {
                    let cur = hits[0].object;
                    while (cur && !cur.userData?.type && cur.parent) cur = cur.parent;
                    const uType = cur?.userData?.type;
                    if (uType === 'fridge') {
                        toggleFridge();
                    } else if (uType === 'freezer') {
                        toggleFreezer();
                    } else if (uType === 'chair') {
                        const chair = cur.userData.chairGroup;
                        if (chair) {
                            chair.userData.isPulled = !chair.userData.isPulled;
                            showFridgeToast(chair.userData.isPulled ? '🪑 Cadeira puxada para fora' : '🪑 Cadeira arrumada debaixo da mesa');
                        }
                    } else if (uType === 'dining-table') {
                        toggleTableExtension();
                    } else if (uType === 'sofa-chaise') {
                        toggleSofaChaise();
                    } else if (uType === 'sofa-bed') {
                        toggleSofaBed();
                    } else if (uType === 'oven') {
                        toggleOven();
                    } else if (uType === 'tv') {
                        setTvSize(currentTvSize === 65 ? 75 : 65);
                    } else if (uType === 'window') {
                        toggleWindow(cur.userData.windowId);
                    }
                }
            });

            renderer.domElement.addEventListener('pointermove', (e) => {
                const rect = renderer.domElement.getBoundingClientRect();
                mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
                mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

                raycaster.setFromCamera(mouse, camera);
                const allClickables = [
                    ...fridgeClickableObjects, 
                    ...chairClickableObjects, 
                    ...sofaClickableObjects, 
                    ...ovenClickableObjects, 
                    ...tvClickableObjects, 
                    ...windowClickableObjects,
                    ...tableClickableObjects
                ];"""

assert interact_old in content, "Could not find interact_old"
content = content.replace(interact_old, interact_new)

# 7. Update animate(): table extension and chair repositioning lerp
anim_old = """            // Animação suave (lerp) das 6 cadeiras de jantar Aura ao serem puxadas/arrumadas
            for (let i = 0; i < animatedChairs.length; i++) {
                const c = animatedChairs[i];
                c.position.z = THREE.MathUtils.lerp(c.position.z, c.userData.targetZ, 0.12);
            }"""

anim_new = """            // Animação suave (lerp) da extensão da mesa de jantar Nuveta (0.0 = 220 cm, 1.0 = 280 cm)
            tableExtensionProgress = THREE.MathUtils.lerp(tableExtensionProgress, targetTableExtension, 0.08);

            if (tableWestHalfGroup) {
                tableWestHalfGroup.position.x = -0.30 * tableExtensionProgress;
            }
            if (tableEastHalfGroup) {
                tableEastHalfGroup.position.x = 0.30 * tableExtensionProgress;
            }
            if (tableCenterLeafGroup) {
                tableCenterLeafGroup.scale.x = Math.max(0.001, tableExtensionProgress);
                tableCenterLeafGroup.visible = (tableExtensionProgress > 0.01);
            }

            // Animação suave (lerp) das 6 cadeiras de jantar Aura ao serem puxadas/arrumadas e na extensão da mesa
            const tP = tableExtensionProgress;
            for (let i = 0; i < animatedChairs.length; i++) {
                const c = animatedChairs[i];
                if (!c.userData.posRetracted || !c.userData.posExtended) continue;

                const isPulled = c.userData.isPulled;
                const rPos = isPulled ? c.userData.posRetracted.pulled : c.userData.posRetracted.tucked;
                const ePos = isPulled ? c.userData.posExtended.pulled : c.userData.posExtended.tucked;

                const targetX = THREE.MathUtils.lerp(rPos.x, ePos.x, tP);
                const targetZ = THREE.MathUtils.lerp(rPos.z, ePos.z, tP);
                const targetRotY = THREE.MathUtils.lerp(c.userData.posRetracted.rotY, c.userData.posExtended.rotY, tP);

                c.position.x = THREE.MathUtils.lerp(c.position.x, targetX, 0.12);
                c.position.z = THREE.MathUtils.lerp(c.position.z, targetZ, 0.12);
                c.rotation.y = THREE.MathUtils.lerp(c.rotation.y, targetRotY, 0.12);
            }"""

assert anim_old in content, "Could not find anim_old"
content = content.replace(anim_old, anim_new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

with open('Visualizador_3D_Casa.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html and Visualizador_3D_Casa.html updated with interactive extendable dining table and chairs!")
