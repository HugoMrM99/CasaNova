import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update side panel HTML: remove sofa chaise/bed buttons, add TV 65"/75" buttons
sofa_ui_old = """                <div>
                    <div class="section-title">Modelo de Sofá</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-sofa-keen" onclick="switchSofaModel('keen')">KEEN</button>
                        <button class="btn" id="btn-sofa-craig" onclick="switchSofaModel('craig')">CRAIG</button>
                    </div>
                    <div class="btn-group" style="margin-top: 8px;">
                        <button class="btn" id="btn-sofa-chaise" onclick="toggleSofaChaise()">📦 Baú Chaise</button>
                        <button class="btn" id="btn-sofa-bed" onclick="toggleSofaBed()">🛏️ Abrir Cama</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Clica diretamente no sofá no 3D: na chaise para o baú, ou nos assentos para a cama.
                    </div>
                </div>"""

sofa_ui_new = """                <div>
                    <div class="section-title">Modelo de Sofá</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-sofa-keen" onclick="switchSofaModel('keen')">KEEN</button>
                        <button class="btn" id="btn-sofa-craig" onclick="switchSofaModel('craig')">CRAIG</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Clica diretamente no sofá no 3D: na chaise para o baú, ou nos assentos para a extensão da cama.
                    </div>
                </div>

                <div>
                    <div class="section-title">Tamanho da Televisão</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-tv-65" onclick="setTvSize(65)">📺 65" (165 cm)</button>
                        <button class="btn" id="btn-tv-75" onclick="setTvSize(75)">📺 75" (190 cm)</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Alterna entre ecrã OLED de 65 polegadas ou 75 polegadas no painel da sala (ou clica na TV no 3D).
                    </div>
                </div>"""

assert sofa_ui_old in content, "Could not find sofa_ui_old"
content = content.replace(sofa_ui_old, sofa_ui_new)

# 2. Add materials matOvenCavity and matOledScreen
mat_anchor = """        // Roupeiros embutidos com textura realista de 4 portas"""
mat_add = """        // Cavidade esmaltada do Forno e Ecrã OLED
        const matOvenCavity = new THREE.MeshStandardMaterial({
            color: 0x1A1C20,
            roughness: 0.38,
            metalness: 0.55
        });
        const matOledScreen = new THREE.MeshStandardMaterial({
            color: 0x0A0C10,
            roughness: 0.12,
            metalness: 0.82,
            emissive: 0x05070B
        });

        // Roupeiros embutidos com textura realista de 4 portas"""

assert mat_anchor in content, "Could not find mat_anchor"
content = content.replace(mat_anchor, mat_add)

# 3. Add variables and groups for TV, Oven, and Windows
vars_old = """        // Arrays para objetos clicáveis e animados
        const animatedChairs = [];
        const chairClickableObjects = [];
        const sofaClickableObjects = [];
        const sofaKeenChaiseLid = new THREE.Group();
        const sofaKeenSlidingSeats = new THREE.Group();
        const sofaCraigChaiseLid = new THREE.Group();
        const sofaCraigSlidingSeats = new THREE.Group();"""

vars_new = """        // Arrays para objetos clicáveis e animados
        const animatedChairs = [];
        const chairClickableObjects = [];
        const sofaClickableObjects = [];
        const sofaKeenChaiseLid = new THREE.Group();
        const sofaKeenSlidingSeats = new THREE.Group();
        const sofaCraigChaiseLid = new THREE.Group();
        const sofaCraigSlidingSeats = new THREE.Group();

        // Componentes Interativos da Televisão (65" vs 75")
        const tvGroup = new THREE.Group();
        const tv65Group = new THREE.Group();
        const tv75Group = new THREE.Group();
        const tvClickableObjects = [];
        let currentTvSize = 65;

        // Componentes Interativos do Forno Multifunções Embutido
        let ovenDoorGroup = null;
        let ovenInteriorPointLight = null;
        const ovenClickableObjects = [];
        let isOvenOpen = false;

        // Componentes Interativos das Janelas de Correr (Cozinha, Portada da Sala e Quartos)
        const windowClickableObjects = [];
        const windowStates = {
            kitchen: { isOpen: false, targetX: 0, currentGroup: null },
            living: { isOpen: false, targetX: 0, currentGroup: null },
            suite: { isOpen: false, targetX: 0, currentGroup: null },
            bedroomMid: { isOpen: false, targetX: 0, currentGroup: null },
            bedroom2: { isOpen: false, targetX: 0, currentGroup: null }
        };"""

assert vars_old in content, "Could not find vars_old"
content = content.replace(vars_old, vars_new)

# 4. Bedroom windows in buildFixedArchitecture
bed_win_old = """            // Vidros e Caixilharias Norte (alinhados ao centro exato de cada quarto)
            for (let [x1, x2] of [[0.63, 2.43], [3.81, 5.61], [6.99, 8.79]]) {
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.15, x2, 2.30, -0.10, matGlass));
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x1 + 0.06, 2.30, -0.09, matFrames));
                fixedArchitectureGroup.add(createBox(x2 - 0.06, 0.90, -0.16, x2, 2.30, -0.09, matFrames));
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x2, 0.96, -0.09, matFrames));
                fixedArchitectureGroup.add(createBox(x1, 2.24, -0.16, x2, 2.30, -0.09, matFrames));
                fixedArchitectureGroup.add(createBox((x1 + x2)/2 - 0.03, 0.90, -0.16, (x1 + x2)/2 + 0.03, 2.30, -0.09, matFrames));
            }"""

bed_win_new = """            // Vidros e Caixilharias Norte Interativas (alinhadas ao centro exato de cada quarto)
            const bedroomWinDefs = [
                { x1: 0.63, x2: 2.43, id: 'suite', label: 'Suite Principal' },
                { x1: 3.81, x2: 5.61, id: 'bedroomMid', label: 'Quarto do Meio' },
                { x1: 6.99, x2: 8.79, id: 'bedroom2', label: 'Quarto 2' }
            ];

            bedroomWinDefs.forEach(bWin => {
                const x1 = bWin.x1, x2 = bWin.x2;
                const xMid = (x1 + x2) / 2;

                // Aro exterior fixo e calhas estruturais
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x1 + 0.06, 2.30, -0.09, matFrames)); // aro esquerdo
                fixedArchitectureGroup.add(createBox(x2 - 0.06, 0.90, -0.16, x2, 2.30, -0.09, matFrames)); // aro direito
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x2, 0.96, -0.09, matFrames)); // calha inferior
                fixedArchitectureGroup.add(createBox(x1, 2.24, -0.16, x2, 2.30, -0.09, matFrames)); // calha superior

                // Folha fixa exterior (lado esquerdo)
                const fixedGlass = createBox(x1 + 0.06, 0.96, -0.145, xMid, 2.24, -0.135, matGlass);
                fixedGlass.userData = { type: 'window', windowId: bWin.id, label: bWin.label };
                fixedArchitectureGroup.add(fixedGlass);
                windowClickableObjects.push(fixedGlass);

                const fixedMullion = createBox(xMid - 0.03, 0.96, -0.16, xMid, 2.24, -0.12, matFrames);
                fixedMullion.userData = { type: 'window', windowId: bWin.id, label: bWin.label };
                fixedArchitectureGroup.add(fixedMullion);
                windowClickableObjects.push(fixedMullion);

                // Folha móvel de correr interior (lado direito)
                const winGroup = new THREE.Group();
                winGroup.position.set(0, 0, 0);
                windowStates[bWin.id].currentGroup = winGroup;
                fixedArchitectureGroup.add(winGroup);

                function addBedWinPart(mesh) {
                    mesh.userData = { type: 'window', windowId: bWin.id, label: bWin.label };
                    winGroup.add(mesh);
                    windowClickableObjects.push(mesh);
                    return mesh;
                }

                addBedWinPart(createBox(xMid, 0.96, -0.125, x2 - 0.06, 2.24, -0.115, matGlass)); // vidro móvel
                addBedWinPart(createBox(xMid, 0.96, -0.13, xMid + 0.03, 2.24, -0.09, matFrames)); // montante central móvel
                addBedWinPart(createBox(x2 - 0.09, 0.96, -0.13, x2 - 0.06, 2.24, -0.09, matFrames)); // montante lateral móvel
                addBedWinPart(createBox(xMid + 0.01, 1.40, -0.09, xMid + 0.03, 1.55, -0.07, matInox)); // fecho cremona inox
            });"""

assert bed_win_old in content, "Could not find bed_win_old"
content = content.replace(bed_win_old, bed_win_new)

# 5. Living room balcony window in buildFixedArchitecture
living_win_old = """            // Portada em Vidro e Alumínio da Sala (CORREÇÃO: 4 PAINÉIS DE CORRER AO INVÉS DE 3)
            // 4 painéis envidraçados de 1.05m cada (vão total de 4.20m de X=0.30 a 4.50m)
            fixedArchitectureGroup.add(createBox(0.30, 0.0, 14.45, 1.35, 2.30, 14.47, matGlass));
            fixedArchitectureGroup.add(createBox(1.35, 0.0, 14.46, 2.40, 2.30, 14.48, matGlass));
            fixedArchitectureGroup.add(createBox(2.40, 0.0, 14.45, 3.45, 2.30, 14.47, matGlass));
            fixedArchitectureGroup.add(createBox(3.45, 0.0, 14.46, 4.50, 2.30, 14.48, matGlass));

            // Caixilharia de 4 folhas (montantes verticais e calhas)
            fixedArchitectureGroup.add(createBox(0.30, 0.0, 14.43, 0.37, 2.30, 14.49, matFrames)); // aro esquerdo
            fixedArchitectureGroup.add(createBox(1.32, 0.0, 14.43, 1.38, 2.30, 14.49, matFrames)); // montante 1
            fixedArchitectureGroup.add(createBox(2.37, 0.0, 14.43, 2.43, 2.30, 14.49, matFrames)); // montante central 2
            fixedArchitectureGroup.add(createBox(3.42, 0.0, 14.43, 3.48, 2.30, 14.49, matFrames)); // montante 3
            fixedArchitectureGroup.add(createBox(4.43, 0.0, 14.43, 4.50, 2.30, 14.49, matFrames)); // aro direito
            fixedArchitectureGroup.add(createBox(0.30, 2.22, 14.43, 4.50, 2.30, 14.49, matFrames)); // calha superior
            fixedArchitectureGroup.add(createBox(0.30, 0.00, 14.43, 4.50, 0.08, 14.49, matFrames)); // calha inferior"""

living_win_new = """            // Portada em Vidro e Alumínio da Sala Interativa (Acesso à Varanda Panorâmica)
            // Aro exterior fixo e calhas estruturais
            fixedArchitectureGroup.add(createBox(0.30, 0.0, 14.43, 0.37, 2.30, 14.49, matFrames)); // aro esquerdo
            fixedArchitectureGroup.add(createBox(4.43, 0.0, 14.43, 4.50, 2.30, 14.49, matFrames)); // aro direito
            fixedArchitectureGroup.add(createBox(0.30, 2.22, 14.43, 4.50, 2.30, 14.49, matFrames)); // calha superior
            fixedArchitectureGroup.add(createBox(0.30, 0.00, 14.43, 4.50, 0.08, 14.49, matFrames)); // calha inferior

            function addLivingWinClickable(mesh) {
                mesh.userData = { type: 'window', windowId: 'living', label: 'Portada da Sala' };
                fixedArchitectureGroup.add(mesh);
                windowClickableObjects.push(mesh);
                return mesh;
            }

            // Painel 1 (Fixo à esquerda: X=0.37 a 1.35)
            addLivingWinClickable(createBox(0.37, 0.08, 14.445, 1.35, 2.22, 14.465, matGlass));
            addLivingWinClickable(createBox(1.32, 0.08, 14.43, 1.38, 2.22, 14.49, matFrames));

            // Painel 3 e 4 (Direita: X=2.40 a 4.43)
            addLivingWinClickable(createBox(2.40, 0.08, 14.445, 3.45, 2.22, 14.465, matGlass));
            addLivingWinClickable(createBox(2.37, 0.08, 14.43, 2.43, 2.22, 14.49, matFrames));
            addLivingWinClickable(createBox(3.42, 0.08, 14.43, 3.48, 2.22, 14.49, matFrames));
            addLivingWinClickable(createBox(3.48, 0.08, 14.445, 4.43, 2.22, 14.465, matGlass));

            // Painel 2: Folha Móvel Deslizante de Passagem para a Varanda (X=1.35 a 2.40)
            const livingWindowGroup = new THREE.Group();
            livingWindowGroup.position.set(0, 0, 0);
            windowStates.living.currentGroup = livingWindowGroup;
            fixedArchitectureGroup.add(livingWindowGroup);

            function addLivingSlidingPart(mesh) {
                mesh.userData = { type: 'window', windowId: 'living', label: 'Portada da Sala' };
                livingWindowGroup.add(mesh);
                windowClickableObjects.push(mesh);
                return mesh;
            }

            addLivingSlidingPart(createBox(1.38, 0.08, 14.465, 2.37, 2.22, 14.485, matGlass)); // vidro de correr
            addLivingSlidingPart(createBox(1.35, 0.08, 14.45, 1.40, 2.22, 14.49, matFrames)); // montante esquerdo
            addLivingSlidingPart(createBox(2.35, 0.08, 14.45, 2.40, 2.22, 14.49, matFrames)); // montante direito
            addLivingSlidingPart(createBox(2.32, 1.00, 14.43, 2.35, 1.25, 14.46, matInox)); // puxador em inox"""

assert living_win_old in content, "Could not find living_win_old"
content = content.replace(living_win_old, living_win_new)

# 6. Kitchen window in buildFixedArchitecture
kitchen_win_old = """            // JANELA PANORÂMICA DA COZINHA (CORREÇÃO ESTRITA):
            // "A Janela da cozinha abrange a parede toda exceto a parte que tem o móvel"
            // Vão panorâmico de X=4.82 (divisória da sala) até X=6.62 (início da linha de móveis da cozinha)
            fixedArchitectureGroup.add(createBox(4.82, 2.30, 14.43, 6.62, WALL_H, 14.43 + WT, matWallInterior)); // verga superior
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 14.45, 6.62, 2.30, 14.47, matGlass)); // vidro panorâmico de correr
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 14.43, 4.88, 2.30, 14.49, matFrames)); // aro esquerdo encostado à divisória
            fixedArchitectureGroup.add(createBox(6.56, 0.0, 14.43, 6.62, 2.30, 14.49, matFrames)); // aro direito encostado aos móveis
            fixedArchitectureGroup.add(createBox(5.70, 0.0, 14.43, 5.76, 2.30, 14.49, matFrames)); // montante central de correr
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 14.43, 6.62, 0.08, 14.49, matFrames)); // calha inferior
            fixedArchitectureGroup.add(createBox(4.82, 2.22, 14.43, 6.62, 2.30, 14.49, matFrames)); // calha superior"""

kitchen_win_new = """            // JANELA PANORÂMICA DA COZINHA INTERATIVA DE CORRER (CORREÇÃO ESTRITA):
            // Vão panorâmico de X=4.82 (divisória da sala) até X=6.62 (início da linha de móveis da cozinha)
            fixedArchitectureGroup.add(createBox(4.82, 2.30, 14.43, 6.62, WALL_H, 14.43 + WT, matWallInterior)); // verga superior
            // Aro exterior fixo e calhas
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 14.43, 4.88, 2.30, 14.49, matFrames)); // aro esquerdo
            fixedArchitectureGroup.add(createBox(6.56, 0.0, 14.43, 6.62, 2.30, 14.49, matFrames)); // aro direito encostado aos móveis
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 14.43, 6.62, 0.08, 14.49, matFrames)); // calha inferior
            fixedArchitectureGroup.add(createBox(4.82, 2.22, 14.43, 6.62, 2.30, 14.49, matFrames)); // calha superior

            function addKitchenWinClickable(mesh) {
                mesh.userData = { type: 'window', windowId: 'kitchen', label: 'Janela da Cozinha' };
                fixedArchitectureGroup.add(mesh);
                windowClickableObjects.push(mesh);
                return mesh;
            }

            // Folha fixa direita (X=5.72 a 6.56)
            addKitchenWinClickable(createBox(5.72, 0.08, 14.465, 6.56, 2.22, 14.485, matGlass));
            addKitchenWinClickable(createBox(5.68, 0.08, 14.45, 5.74, 2.22, 14.49, matFrames));

            // Folha móvel de correr esquerda (X=4.88 a 5.70)
            const kitchenWindowGroup = new THREE.Group();
            kitchenWindowGroup.position.set(0, 0, 0);
            windowStates.kitchen.currentGroup = kitchenWindowGroup;
            fixedArchitectureGroup.add(kitchenWindowGroup);

            function addKitchenSlidingPart(mesh) {
                mesh.userData = { type: 'window', windowId: 'kitchen', label: 'Janela da Cozinha' };
                kitchenWindowGroup.add(mesh);
                windowClickableObjects.push(mesh);
                return mesh;
            }

            addKitchenSlidingPart(createBox(4.88, 0.08, 14.435, 5.68, 2.22, 14.455, matGlass)); // vidro de correr
            addKitchenSlidingPart(createBox(4.88, 0.08, 14.42, 4.94, 2.22, 14.46, matFrames)); // aro esquerdo
            addKitchenSlidingPart(createBox(5.64, 0.08, 14.42, 5.70, 2.22, 14.46, matFrames)); // aro direito
            addKitchenSlidingPart(createBox(5.62, 1.05, 14.41, 5.65, 1.25, 14.43, matInox)); // fecho cremona inox"""

assert kitchen_win_old in content, "Could not find kitchen_win_old"
content = content.replace(kitchen_win_old, kitchen_win_new)

# 7. Kitchen oven in buildFixedArchitecture
oven_old = """            // Coluna alta de despenseiro, forno e micro-ondas embutidos (CORREÇÃO ESTRITA):
            // "A coluna de forno e microondas deve estar a SUL do pilar estrutural e virada para a esquerda (virada a Oeste)"
            // Encostada à face Sul do pilar (Z=10.04m) e encostada à parede Este (X=6.62 a 7.22m), Y=0 a 2.30m, profundidade 60 cm (Z=10.04 a 10.64m):
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 10.04, 7.22, 2.30, 10.64, matKitchenCabinets));

            // Forno e Micro-ondas embutidos na face Oeste da coluna (virados para a esquerda / interior da cozinha):
            // Vidro escuro do Forno embutido (Y=0.88 a 1.45m, Z=10.07 a 10.61m, frente a X=6.62):
            fixedArchitectureGroup.add(createBox(6.612, 0.88, 10.07, 6.62, 1.45, 10.61, matFrames));
            fixedArchitectureGroup.add(createBox(6.58, 1.42, 10.14, 6.612, 1.44, 10.54, matInox)); // Puxador forno em inox
            // Vidro do Micro-ondas de encastrar (Y=1.50 a 1.88m, Z=10.07 a 10.61m):
            fixedArchitectureGroup.add(createBox(6.612, 1.50, 10.07, 6.62, 1.88, 10.61, matFrames));
            fixedArchitectureGroup.add(createBox(6.58, 1.82, 10.14, 6.612, 1.86, 10.54, matInox)); // Painel display / comando"""

oven_new = """            // Coluna alta de despenseiro, forno e micro-ondas embutidos (CORREÇÃO ESTRITA):
            // "A coluna de forno e microondas deve estar a SUL do pilar estrutural e virada para a esquerda (virada a Oeste)"
            // Encostada à face Sul do pilar (Z=10.04m) e encostada à parede Este (X=6.62 a 7.22m), profundidade 60 cm (Z=10.04 a 10.64m)
            // 1. Módulos de marcenaria da coluna:
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 10.04, 7.22, 0.88, 10.64, matKitchenCabinets)); // gavetão sob o forno
            fixedArchitectureGroup.add(createBox(6.62, 1.45, 10.04, 7.22, 1.50, 10.64, matKitchenCabinets)); // prateleira divisória forno/micro-ondas
            fixedArchitectureGroup.add(createBox(6.62, 1.88, 10.04, 7.22, 2.30, 10.64, matKitchenCabinets)); // armário superior sobre micro-ondas
            fixedArchitectureGroup.add(createBox(7.18, 0.88, 10.04, 7.22, 1.45, 10.64, matKitchenCabinets)); // fundo da coluna
            fixedArchitectureGroup.add(createBox(6.62, 0.88, 10.04, 7.18, 1.45, 10.07, matKitchenCabinets)); // ilharga lateral Norte
            fixedArchitectureGroup.add(createBox(6.62, 0.88, 10.61, 7.18, 1.45, 10.64, matKitchenCabinets)); // ilharga lateral Sul

            // 2. Micro-ondas de encastrar na face Oeste (Y=1.50 a 1.88m, Z=10.07 a 10.61m):
            fixedArchitectureGroup.add(createBox(6.612, 1.50, 10.07, 7.18, 1.88, 10.61, matFrames));
            fixedArchitectureGroup.add(createBox(6.58, 1.82, 10.14, 6.612, 1.86, 10.54, matInox)); // Painel touch e comando

            // 3. Interior da cavidade do Forno Multifunções (X=6.63 a 7.17, Y=0.885 a 1.445, Z=10.075 a 10.605):
            fixedArchitectureGroup.add(createBox(6.63, 0.885, 10.075, 7.17, 1.445, 10.605, matOvenCavity)); // esmalte escuro interior
            // Grelhas e tabuleiro cromados interiores
            fixedArchitectureGroup.add(createBox(6.65, 0.93, 10.10, 7.15, 0.95, 10.58, matOvenCavity)); // tabuleiro esmaltado
            fixedArchitectureGroup.add(createBox(6.65, 1.06, 10.10, 7.15, 1.07, 10.58, matInox)); // grelha cromada nível 2
            fixedArchitectureGroup.add(createBox(6.65, 1.23, 10.10, 7.15, 1.24, 10.58, matInox)); // grelha cromada nível 4

            // Luz interior de halogéneo do Forno (ativa-se ao abrir a porta)
            ovenInteriorPointLight = new THREE.PointLight(0xFFAA33, 0.0, 1.8);
            ovenInteriorPointLight.position.set(6.85, 1.35, 10.34);
            fixedArchitectureGroup.add(ovenInteriorPointLight);

            // 4. Porta do Forno Interativa Rebatível (Pivot inferior na face Oeste: X=6.62, Y=0.88, Z=10.34):
            ovenDoorGroup = new THREE.Group();
            ovenDoorGroup.position.set(6.62, 0.88, 10.34);
            fixedArchitectureGroup.add(ovenDoorGroup);

            function addOvenPart(mesh) {
                mesh.userData = { type: 'oven' };
                ovenDoorGroup.add(mesh);
                ovenClickableObjects.push(mesh);
                return mesh;
            }

            // Vidro e aro da porta (coordenadas locais relativas ao pivot inferior central)
            addOvenPart(createBox(-0.018, 0.0, -0.27, 0.0, 0.57, 0.27, matFrames)); // aro e vidro escuro
            addOvenPart(createBox(-0.019, 0.08, -0.21, -0.001, 0.46, 0.21, matGlass)); // visor transparente
            addOvenPart(createBox(-0.020, 0.47, -0.27, 0.0, 0.57, 0.27, matFridgeDarkTrim)); // painel superior de comandos
            addOvenPart(createBox(-0.045, 0.51, -0.20, -0.018, 0.54, 0.20, matInox)); // puxador horizontal em inox"""

assert oven_old in content, "Could not find oven_old"
content = content.replace(oven_old, oven_new)

# 8. TV OLED 65" vs 75" in buildLooseFurniture
tv_old = """            // Televisão OLED de 65 Polegadas RIGOROSA (Diagonal 165 cm = 65.0", alinhada ao centro da zona de estar Z=12.25m)
            // Proporção 16:9 exata: Largura ecrã 144 cm (Z=11.53 a 12.97m), Altura ecrã 81 cm (Y=0.73 a 1.54m)
            looseFurnitureGroup.add(createBox(0.08, 0.72, 11.52, 0.12, 1.55, 12.98, matFrames)); // Moldura ultrafina 65"
            looseFurnitureGroup.add(createBox(0.12, 0.73, 11.53, 0.125, 1.54, 12.97, matFrames)); // Painel OLED 65"
            looseFurnitureGroup.add(createBox(0.12, 0.47, 11.80, 0.22, 0.54, 12.70, matFrames)); // Barra de som"""

tv_new = """            // Sistema de Televisão OLED Alternável (65 Polegadas vs 75 Polegadas)
            // Barra de som universal no móvel de TV
            looseFurnitureGroup.add(createBox(0.12, 0.47, 11.80, 0.22, 0.54, 12.70, matFrames));
            looseFurnitureGroup.add(tvGroup);
            tvGroup.add(tv65Group);
            tvGroup.add(tv75Group);

            function addTvPart(group, mesh) {
                mesh.userData = { type: 'tv' };
                group.add(mesh);
                tvClickableObjects.push(mesh);
                return mesh;
            }

            // Opção 1: Televisão OLED 65" (144 cm x 81 cm, Diagonal 165 cm, centro Z=12.25)
            addTvPart(tv65Group, createBox(0.08, 0.72, 11.52, 0.12, 1.55, 12.98, matFrames)); // Moldura e traseira 65"
            addTvPart(tv65Group, createBox(0.12, 0.73, 11.53, 0.125, 1.54, 12.97, matOledScreen)); // Ecrã OLED 65"
            addTvPart(tv65Group, createBox(0.05, 0.42, 12.15, 0.12, 0.72, 12.35, matFrames)); // Suporte/coluna 65"

            // Opção 2: Televisão OLED 75" (166 cm x 93.5 cm, Diagonal 190.5 cm, centro Z=12.25)
            addTvPart(tv75Group, createBox(0.08, 0.69, 11.41, 0.12, 1.645, 13.09, matFrames)); // Moldura e traseira 75"
            addTvPart(tv75Group, createBox(0.12, 0.70, 11.42, 0.125, 1.635, 13.08, matOledScreen)); // Ecrã OLED 75"
            addTvPart(tv75Group, createBox(0.05, 0.42, 12.15, 0.12, 0.70, 12.35, matFrames)); // Suporte/coluna 75"

            tv65Group.visible = true;
            tv75Group.visible = false;"""

assert tv_old in content, "Could not find tv_old"
content = content.replace(tv_old, tv_new)

# 9. Update hidden mattress extension color to match sofa color in both Keen and Craig
keen_bed_old = "sofaKeenGroup.add(regKeenBed(createBox(3.64, 0.22, 12.02, 4.40, 0.46, 13.51, matBedLinen)));"
keen_bed_new = "sofaKeenGroup.add(regKeenBed(createBox(3.64, 0.22, 12.02, 4.40, 0.46, 13.51, matSofaGreen)));"
assert keen_bed_old in content, "Could not find keen_bed_old"
content = content.replace(keen_bed_old, keen_bed_new)

craig_bed_old = "sofaCraigGroup.add(regCraigBed(createBox(3.81, 0.22, 11.41, 4.42, 0.49, 12.66, matBedLinen)));"
craig_bed_new = "sofaCraigGroup.add(regCraigBed(createBox(3.81, 0.22, 11.41, 4.42, 0.49, 12.66, matSofaCraig)));"
assert craig_bed_old in content, "Could not find craig_bed_old"
content = content.replace(craig_bed_old, craig_bed_new)

# 10. Update switchSofaModel / updateSofaUIButtons
sofa_fn_old = """        function updateSofaUIButtons() {
            const isKeen = (activeSofaModel === 'keen');
            const isChaiseOpen = isKeen ? !!sofaKeenChaiseLid?.userData?.isOpen : !!sofaCraigChaiseLid?.userData?.isOpen;
            const isBedOpen = isKeen ? !!sofaKeenSlidingSeats?.userData?.isOpen : !!sofaCraigSlidingSeats?.userData?.isOpen;
            const btnChaise = document.getElementById('btn-sofa-chaise');
            const btnBed = document.getElementById('btn-sofa-bed');
            if (btnChaise) btnChaise.classList.toggle('active', isChaiseOpen);
            if (btnBed) btnBed.classList.toggle('active', isBedOpen);
        }"""

sofa_fn_new = """        function updateSofaUIButtons() {
            // Animações acionadas exclusivamente por clique direto no modelo 3D
        }"""

assert sofa_fn_old in content, "Could not find sofa_fn_old"
content = content.replace(sofa_fn_old, sofa_fn_new)

# 11. Add functions setTvSize, toggleOven, toggleWindow
fn_anchor = """        function toggleFreezer() {
            isFreezerOpen = !isFreezerOpen;
            showFridgeToast(isFreezerOpen ? '🧊 Congelador Midea MDRF705BIE70: Gavetas Abertas' : '🧊 Congelador Midea: Gavetas Fechadas');
        }"""

fn_add = """        function toggleFreezer() {
            isFreezerOpen = !isFreezerOpen;
            showFridgeToast(isFreezerOpen ? '🧊 Congelador Midea MDRF705BIE70: Gavetas Abertas' : '🧊 Congelador Midea: Gavetas Fechadas');
        }

        function setTvSize(size) {
            currentTvSize = size;
            const is65 = (size === 65);
            if (tv65Group) tv65Group.visible = is65;
            if (tv75Group) tv75Group.visible = !is65;
            const btn65 = document.getElementById('btn-tv-65');
            const btn75 = document.getElementById('btn-tv-75');
            if (btn65) btn65.classList.toggle('active', is65);
            if (btn75) btn75.classList.toggle('active', !is65);
            showFridgeToast(`📺 Televisão OLED: Tamanho alterado para ${size}" (${size === 65 ? '165 cm' : '190 cm'})`);
        }

        function toggleOven() {
            isOvenOpen = !isOvenOpen;
            showFridgeToast(isOvenOpen ? '🔥 Forno Multifunções Embutido: Porta Aberta (Luz Halogéneo ON)' : '🔥 Forno Multifunções: Porta Fechada');
        }

        function toggleWindow(winId) {
            const w = windowStates[winId];
            if (!w) return;
            w.isOpen = !w.isOpen;
            if (winId === 'kitchen') {
                w.targetX = w.isOpen ? 0.75 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Janela Panorâmica da Cozinha: Aberta' : '🪟 Janela da Cozinha: Fechada');
            } else if (winId === 'living') {
                w.targetX = w.isOpen ? -0.90 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Portada Panorâmica da Sala: Aberta para a Varanda' : '🪟 Portada da Sala: Fechada');
            } else if (winId === 'suite') {
                w.targetX = w.isOpen ? -0.75 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Janela da Suite Principal: Aberta' : '🪟 Janela da Suite: Fechada');
            } else if (winId === 'bedroomMid') {
                w.targetX = w.isOpen ? -0.75 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Janela do Quarto do Meio: Aberta' : '🪟 Janela do Quarto do Meio: Fechada');
            } else if (winId === 'bedroom2') {
                w.targetX = w.isOpen ? -0.75 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Janela do Quarto 2: Aberta' : '🪟 Janela do Quarto 2: Fechada');
            }
        }"""

assert fn_anchor in content, "Could not find fn_anchor"
content = content.replace(fn_anchor, fn_add)

# 12. Update setupFridgeInteraction (raycaster click and pointermove)
interact_old = """                const allClickables = [...fridgeClickableObjects, ...chairClickableObjects, ...sofaClickableObjects];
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
                    }
                }
            });

            renderer.domElement.addEventListener('pointermove', (e) => {
                const rect = renderer.domElement.getBoundingClientRect();
                mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
                mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

                raycaster.setFromCamera(mouse, camera);
                const allClickables = [...fridgeClickableObjects, ...chairClickableObjects, ...sofaClickableObjects];"""

interact_new = """                const allClickables = [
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

assert interact_old in content, "Could not find interact_old"
content = content.replace(interact_old, interact_new)

# 13. Update animate(): fridge door right 90°, oven animation, and window sliding animations
anim_old = """            // Interpolação física suave (lerp) para abertura/fecho das portas e gavetas do Frigorífico Midea
            if (fridgeDoorLeftGroup && fridgeDoorRightGroup) {
                const targetAngle = isFridgeOpen ? (Math.PI * 0.62) : 0.0;
                fridgeDoorLeftGroup.rotation.y = THREE.MathUtils.lerp(fridgeDoorLeftGroup.rotation.y, -targetAngle, 0.09);
                fridgeDoorRightGroup.rotation.y = THREE.MathUtils.lerp(fridgeDoorRightGroup.rotation.y, targetAngle, 0.09);
            }
            if (fridgeInteriorPointLight) {
                const targetLight = isFridgeOpen ? 1.6 : 0.0;
                fridgeInteriorPointLight.intensity = THREE.MathUtils.lerp(fridgeInteriorPointLight.intensity, targetLight, 0.09);
            }
            if (freezerDrawerTopGroup && freezerDrawerBottomGroup) {
                const targetZTop = isFreezerOpen ? 0.36 : 0.0;
                const targetZBottom = isFreezerOpen ? 0.30 : 0.0;
                freezerDrawerTopGroup.position.z = THREE.MathUtils.lerp(freezerDrawerTopGroup.position.z, targetZTop, 0.09);
                freezerDrawerBottomGroup.position.z = THREE.MathUtils.lerp(freezerDrawerBottomGroup.position.z, targetZBottom, 0.09);
            }"""

anim_new = """            // Interpolação física suave (lerp) para abertura/fecho das portas e gavetas do Frigorífico Midea
            if (fridgeDoorLeftGroup && fridgeDoorRightGroup) {
                const targetAngleLeft = isFridgeOpen ? (Math.PI * 0.62) : 0.0;
                const targetAngleRight = isFridgeOpen ? (Math.PI * 0.50) : 0.0; // Exatamente 90 graus na porta direita
                fridgeDoorLeftGroup.rotation.y = THREE.MathUtils.lerp(fridgeDoorLeftGroup.rotation.y, -targetAngleLeft, 0.09);
                fridgeDoorRightGroup.rotation.y = THREE.MathUtils.lerp(fridgeDoorRightGroup.rotation.y, targetAngleRight, 0.09);
            }
            if (fridgeInteriorPointLight) {
                const targetLight = isFridgeOpen ? 1.6 : 0.0;
                fridgeInteriorPointLight.intensity = THREE.MathUtils.lerp(fridgeInteriorPointLight.intensity, targetLight, 0.09);
            }
            if (freezerDrawerTopGroup && freezerDrawerBottomGroup) {
                const targetZTop = isFreezerOpen ? 0.36 : 0.0;
                const targetZBottom = isFreezerOpen ? 0.30 : 0.0;
                freezerDrawerTopGroup.position.z = THREE.MathUtils.lerp(freezerDrawerTopGroup.position.z, targetZTop, 0.09);
                freezerDrawerBottomGroup.position.z = THREE.MathUtils.lerp(freezerDrawerBottomGroup.position.z, targetZBottom, 0.09);
            }

            // Animação suave (lerp) da porta rebatível e luz halogéneo do Forno Multifunções
            if (ovenDoorGroup) {
                const targetOvenRotZ = isOvenOpen ? 1.52 : 0.0;
                ovenDoorGroup.rotation.z = THREE.MathUtils.lerp(ovenDoorGroup.rotation.z, targetOvenRotZ, 0.10);
            }
            if (ovenInteriorPointLight) {
                const targetOvenLight = isOvenOpen ? 1.8 : 0.0;
                ovenInteriorPointLight.intensity = THREE.MathUtils.lerp(ovenInteriorPointLight.intensity, targetOvenLight, 0.10);
            }

            // Animação suave (lerp) das janelas de correr (Cozinha, Portada da Sala e Quartos)
            for (const winKey in windowStates) {
                const win = windowStates[winKey];
                if (win.currentGroup) {
                    win.currentGroup.position.x = THREE.MathUtils.lerp(win.currentGroup.position.x, win.targetX, 0.10);
                }
            }"""

assert anim_old in content, "Could not find anim_old"
content = content.replace(anim_old, anim_new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

with open('Visualizador_3D_Casa.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html and Visualizador_3D_Casa.html successfully updated!")
