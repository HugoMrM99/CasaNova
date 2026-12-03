import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# --------------------------------------------------------------------------
# 1. UI Toolbar: Add Frigorífico / Congelador buttons & floating toast div
# --------------------------------------------------------------------------
old_sofa_ui = '''                <div>
                    <div class="section-title">Modelo de Sofá</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-sofa-keen" onclick="switchSofaModel('keen')">KEEN</button>
                        <button class="btn" id="btn-sofa-craig" onclick="switchSofaModel('craig')">CRAIG</button>
                    </div>
                </div>'''

new_sofa_ui = '''                <div>
                    <div class="section-title">Modelo de Sofá</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-sofa-keen" onclick="switchSofaModel('keen')">KEEN</button>
                        <button class="btn" id="btn-sofa-craig" onclick="switchSofaModel('craig')">CRAIG</button>
                    </div>
                </div>

                <div>
                    <div class="section-title">Frigorífico Midea MDRF705BIE70</div>
                    <div class="btn-group">
                        <button class="btn" id="btn-toggle-fridge" onclick="toggleFridge()">❄️ Frigorífico</button>
                        <button class="btn" id="btn-toggle-freezer" onclick="toggleFreezer()">🧊 Congelador</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Clica diretamente nas portas ou gavetas no modelo 3D para abrir e fechar.
                    </div>
                </div>'''

assert old_sofa_ui in content, "old_sofa_ui not found"
content = content.replace(old_sofa_ui, new_sofa_ui)

# Add floating toast to canvas container if not present
toast_html = '''        <div id="fridge-toast" style="position: absolute; top: 75px; left: 50%; transform: translateX(-50%); background: rgba(15, 23, 42, 0.90); border: 1px solid rgba(56, 189, 248, 0.4); backdrop-filter: blur(12px); color: #F8FAFC; padding: 8px 18px; border-radius: 9999px; font-size: 0.82rem; font-weight: 600; pointer-events: none; opacity: 0; transition: opacity 0.3s ease, transform 0.3s ease; z-index: 100; box-shadow: 0 10px 25px rgba(0,0,0,0.5); display: flex; align-items: center; gap: 8px;"></div>
        <div id="labels-container"></div>'''

if 'id="fridge-toast"' not in content:
    assert '<div id="labels-container"></div>' in content, "labels-container not found"
    content = content.replace('<div id="labels-container"></div>', toast_html)

# --------------------------------------------------------------------------
# 2. Materials for Midea Refrigerator
# --------------------------------------------------------------------------
old_mat_anchor = '''        // Sofá CRAIG 4 Lugares em U com Pufe e Cama (AQUINOS / Gato Preto)'''

new_mat_fridge = '''        // Materiais Oficiais Midea French Door MDRF705BIE70 (Dark Brushed Titanium Inox)
        const matFridgeTitanium = new THREE.MeshStandardMaterial({ 
            color: 0x2A2D32, 
            roughness: 0.30, 
            metalness: 0.80 
        });
        const matFridgeDarkTrim = new THREE.MeshStandardMaterial({ 
            color: 0x141619, 
            roughness: 0.55, 
            metalness: 0.45 
        });
        const matFridgeInteriorLiner = new THREE.MeshStandardMaterial({ 
            color: 0xF3F6F8, 
            roughness: 0.20, 
            metalness: 0.05 
        });
        const matFridgeGlassShelves = new THREE.MeshStandardMaterial({ 
            color: 0xDCEFF8, 
            roughness: 0.08, 
            metalness: 0.12, 
            transparent: true, 
            opacity: 0.65 
        });
        const matFridgeCrisper = new THREE.MeshStandardMaterial({ 
            color: 0xE2EEF4, 
            roughness: 0.15, 
            metalness: 0.08, 
            transparent: true, 
            opacity: 0.55 
        });
        const matFridgeLedLight = new THREE.MeshStandardMaterial({ 
            color: 0xE0F2FE, 
            emissive: 0xBAE6FD, 
            emissiveIntensity: 1.8, 
            roughness: 0.2 
        });
        const matFridgeDisplayPanel = new THREE.MeshStandardMaterial({ 
            color: 0x0A0D11, 
            roughness: 0.12, 
            metalness: 0.88 
        });
        const matFridgeDisplayLed = new THREE.MeshBasicMaterial({ 
            color: 0x38BDF8 
        });

        // Grupos e Componentes Interativos do Frigorífico Midea
        const fridgeMasterGroup = new THREE.Group();
        const fridgeDoorLeftGroup = new THREE.Group();
        const fridgeDoorRightGroup = new THREE.Group();
        const freezerDrawerTopGroup = new THREE.Group();
        const freezerDrawerBottomGroup = new THREE.Group();
        let fridgeInteriorPointLight = null;
        const fridgeClickableObjects = [];

        // Sofá CRAIG 4 Lugares em U com Pufe e Cama (AQUINOS / Gato Preto)'''

assert old_mat_anchor in content, "old_mat_anchor not found"
content = content.replace(old_mat_anchor, new_mat_fridge)

# --------------------------------------------------------------------------
# 3. Kitchen Fixed Architecture adjustment (Cabinets start at Z=10.08m)
# --------------------------------------------------------------------------
old_kitchen = '''            // ----------------------------------------------------
            // 10. COZINHA EQUIPADA FIXA (FOTOGRAFIAS COZINHA_1 E COZINHA_2)
            // ----------------------------------------------------
            // Bancada inferior corrida (X=6.62 a 7.22, Z=9.50 a 14.30)
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 9.50, 7.22, 0.88, 14.30, matKitchenCabinets));
            // Bancada de trabalho em compósito de quartzo claro
            fixedArchitectureGroup.add(createBox(6.60, 0.88, 9.50, 7.22, 0.92, 14.30, matKitchenCounter));
            // Painel entre bancadas (Backsplash em tom areia/bege quente - idêntico a cozinha_1.jpeg)
            fixedArchitectureGroup.add(createBox(7.18, 0.92, 9.50, 7.22, 1.50, 14.30, matKitchenBacksplash));
            // Armários superiores suspensos em lacado branco
            fixedArchitectureGroup.add(createBox(6.87, 1.50, 9.50, 7.22, 2.30, 14.30, matKitchenCabinets));
            // Coluna de despenseiro e fornos embutidos
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 9.50, 7.22, 2.30, 10.70, matKitchenCabinets));
            // Lava-louça em inox encastrado com torneira monocomando cromada
            fixedArchitectureGroup.add(createBox(6.70, 0.92, 12.45, 7.15, 0.93, 13.05, matInox));
            fixedArchitectureGroup.add(createBox(6.90, 0.93, 12.72, 6.94, 1.25, 12.78, matInox));'''

new_kitchen = '''            // ----------------------------------------------------
            // 10. COZINHA EQUIPADA FIXA (FOTOGRAFIAS COZINHA_1 E COZINHA_2)
            // ----------------------------------------------------
            // Coluna alta de despenseiro e fornos embutidos (X=6.62 a 7.22, Z=10.08 a 11.20, Y=0 a 2.30m)
            // Encostada à direita do Frigorífico Midea, formando encaixe contínuo InstaFit
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 10.08, 7.22, 2.30, 11.20, matKitchenCabinets));
            // Vidro escuro do Forno embutido
            fixedArchitectureGroup.add(createBox(6.61, 0.88, 10.15, 6.62, 1.45, 10.75, matFrames));
            fixedArchitectureGroup.add(createBox(6.60, 1.42, 10.20, 6.61, 1.44, 10.70, matInox)); // Puxador forno
            // Vidro do Micro-ondas de encastrar
            fixedArchitectureGroup.add(createBox(6.61, 1.50, 10.15, 6.62, 1.88, 10.75, matFrames));

            // Bancada inferior corrida (X=6.62 a 7.22, Z=11.20 a 14.30)
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 11.20, 7.22, 0.88, 14.30, matKitchenCabinets));
            // Bancada de trabalho em compósito de quartzo claro
            fixedArchitectureGroup.add(createBox(6.60, 0.88, 11.20, 7.22, 0.92, 14.30, matKitchenCounter));
            // Painel entre bancadas (Backsplash em tom areia/bege quente - idêntico a cozinha_1.jpeg)
            fixedArchitectureGroup.add(createBox(7.18, 0.92, 11.20, 7.22, 1.50, 14.30, matKitchenBacksplash));
            // Armários superiores suspensos em lacado branco
            fixedArchitectureGroup.add(createBox(6.87, 1.50, 11.20, 7.22, 2.30, 14.30, matKitchenCabinets));
            // Lava-louça em inox encastrado com torneira monocomando cromada
            fixedArchitectureGroup.add(createBox(6.70, 0.92, 12.45, 7.15, 0.93, 13.05, matInox));
            fixedArchitectureGroup.add(createBox(6.90, 0.93, 12.72, 6.94, 1.25, 12.78, matInox));'''

assert old_kitchen in content, "old_kitchen not found"
content = content.replace(old_kitchen, new_kitchen)

# --------------------------------------------------------------------------
# 4. Living room furniture: TV & Stand, Sofa Keen, Sofa Craig shifted North by 25cm
#    Dining chairs moved back to Z=8.05 (North) and Z=9.45 (South)
# --------------------------------------------------------------------------
old_living_furniture = '''            // A. MÓVEL DE TV EM FOLHA DE FREIXO ESCURO (COR E TEXTURA DA MESA NUVETA) E TELEVISÃO 65"
            // Móvel inferior contemporâneo em freixo escuro Nuveta (X=0.04 a 0.45m, Z=11.20 a 13.80m, altura 42 cm)
            looseFurnitureGroup.add(createBox(0.04, 0.0, 11.20, 0.45, 0.42, 13.80, matAshWood));
            looseFurnitureGroup.add(createBox(0.03, 0.42, 11.18, 0.46, 0.45, 13.82, matAshWood)); // tampo fino em freixo

            // Televisão OLED de 65 Polegadas RIGOROSA (Diagonal 165 cm = 65.0")
            // Proporção 16:9 exata: Largura ecrã 144 cm (Z=11.78 a 13.22m), Altura ecrã 81 cm (Y=0.73 a 1.54m)
            looseFurnitureGroup.add(createBox(0.08, 0.72, 11.77, 0.12, 1.55, 13.23, matFrames)); // Moldura ultrafina 65"
            looseFurnitureGroup.add(createBox(0.12, 0.73, 11.78, 0.125, 1.54, 13.22, matFrames)); // Painel OLED 65"
            looseFurnitureGroup.add(createBox(0.12, 0.47, 12.05, 0.22, 0.54, 12.95, matFrames)); // Barra de som

            // B. SISTEMA DE SOFÁS ALTERNÁVEIS (KEEN EM L vs CRAIG EM U)
            looseFurnitureGroup.add(sofaKeenGroup);
            looseFurnitureGroup.add(sofaCraigGroup);

            // ========================================================
            // OPÇÃO 1: SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN (273 x 160 x 98 cm)
            // ========================================================
            // Cor: Keen Bamboo (Verde Bamboo / Sage contemporâneo #7E8675)
            // Pés estruturais do sofá Keen
            sofaKeenGroup.add(createBox(3.62, 0.0, 11.22, 3.72, 0.03, 11.32, matSofaFeet));
            sofaKeenGroup.add(createBox(3.10, 0.0, 11.37, 3.20, 0.03, 11.47, matSofaFeet));
            sofaKeenGroup.add(createBox(3.10, 0.0, 12.13, 3.20, 0.03, 12.23, matSofaFeet));
            sofaKeenGroup.add(createBox(3.62, 0.0, 13.81, 3.72, 0.03, 13.91, matSofaFeet));
            sofaKeenGroup.add(createBox(4.55, 0.0, 11.22, 4.65, 0.03, 11.32, matSofaFeet));
            sofaKeenGroup.add(createBox(4.55, 0.0, 13.81, 4.65, 0.03, 13.91, matSofaFeet));

            // Apoios de Braço Keen (Norte e Sul, largura 15 cm, profundidade 108 cm)
            sofaKeenGroup.add(createBox(3.60, 0.03, 11.20, 4.68, 0.60, 11.35, matSofaGreen));
            sofaKeenGroup.add(createBox(3.60, 0.03, 13.78, 4.68, 0.60, 13.93, matSofaGreen));

            // Encosto principal encostado à parede Este (X=4.44 a 4.68m, altura 70 cm)
            sofaKeenGroup.add(createBox(4.44, 0.03, 11.35, 4.68, 0.70, 13.78, matSofaGreen));

            // Módulo Chaise-longue Keen com Arrumação (Ponta Norte: Z=11.35 a 12.25m, profundidade 160 cm de X=3.08 a 4.68m)
            sofaKeenGroup.add(createBox(3.08, 0.03, 11.35, 4.44, 0.36, 12.25, matSofaGreen));
            sofaKeenGroup.add(createBox(3.08, 0.36, 11.35, 4.44, 0.47, 12.25, matSofaGreen));
            sofaKeenGroup.add(createBox(3.06, 0.38, 11.75, 3.08, 0.41, 11.85, matSofaFeet)); // puxador
            sofaKeenGroup.add(createBox(4.18, 0.47, 11.37, 4.44, 0.77, 12.23, matSofaCushion)); // almofada lombar
            sofaKeenGroup.add(createBox(4.40, 0.68, 11.36, 4.67, 0.98, 12.24, matSofaCushion)); // encosto ajustável

            // Módulo Central Keen (Z=12.25 a 13.01m, profundidade 108 cm)
            sofaKeenGroup.add(createBox(3.60, 0.03, 12.25, 4.44, 0.36, 13.01, matSofaGreen));
            sofaKeenGroup.add(createBox(3.60, 0.36, 12.25, 4.44, 0.47, 13.01, matSofaGreen));
            sofaKeenGroup.add(createBox(4.18, 0.47, 12.27, 4.44, 0.77, 12.99, matSofaCushion));
            sofaKeenGroup.add(createBox(4.40, 0.68, 12.26, 4.67, 0.98, 13.00, matSofaCushion));

            // Módulo Sul Keen (Z=13.01 a 13.78m, profundidade 108 cm)
            sofaKeenGroup.add(createBox(3.60, 0.03, 13.01, 4.44, 0.36, 13.78, matSofaGreen));
            sofaKeenGroup.add(createBox(3.60, 0.36, 13.01, 4.44, 0.47, 13.78, matSofaGreen));
            sofaKeenGroup.add(createBox(4.18, 0.47, 13.03, 4.44, 0.77, 13.76, matSofaCushion));
            sofaKeenGroup.add(createBox(4.40, 0.68, 13.02, 4.67, 0.98, 13.77, matSofaCushion));


            // ========================================================
            // OPÇÃO 2: SOFÁ EM U 4 LUGARES CRAIG COM PUFE E CAMA (333 x 209 x 93 cm)
            // ========================================================
            // Cor: Craig Verde Floresta (#4B533D) com pés Stiletto em nogueira escura
            // Cotas oficiais: 332.5 cm encosto, 208.5 cm lado profundo c/ pufe, 89 cm corpo, 93 cm altura, 50.5 cm assento
            // Pés Cónicos Stiletto em Nogueira Escura (altura 12 cm de Y=0 a 0.12m)
            sofaCraigGroup.add(createBox(2.62, 0.0, 10.65, 2.70, 0.12, 10.73, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(2.62, 0.0, 11.52, 2.70, 0.12, 11.60, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.80, 0.0, 12.20, 3.88, 0.12, 12.28, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 13.00, 3.18, 0.12, 13.08, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 13.85, 3.18, 0.12, 13.93, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 10.65, 4.63, 0.12, 10.73, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 13.85, 4.63, 0.12, 13.93, matSofaCraigLegs));

            // Apoio de Braço Norte (largura 15 cm: Z=10.62 a 10.77m, profundidade 89 cm: X=3.79 a 4.68m, altura 66 cm)
            sofaCraigGroup.add(createBox(3.79, 0.12, 10.62, 4.68, 0.66, 10.77, matSofaCraig));
            // Apoio de Braço Sul (largura 15 cm: Z=13.80 a 13.95m, profundidade 89 cm: X=3.79 a 4.68m, altura 66 cm)
            sofaCraigGroup.add(createBox(3.79, 0.12, 13.80, 4.68, 0.66, 13.95, matSofaCraig));

            // Estrutura traseira sólida encostada à parede Este (Z=10.62 a 13.95m, total 333 cm)
            sofaCraigGroup.add(createBox(4.46, 0.12, 10.77, 4.68, 0.68, 13.80, matSofaCraig));

            // A. LADO NORTE: CHAISE LONGUE PROFUNDA (208.5 cm de profundidade total: X=2.59 a 4.68m, Z=10.62 a 11.62m)
            sofaCraigGroup.add(createBox(2.59, 0.12, 10.77, 4.46, 0.38, 11.62, matSofaCraig)); // base
            sofaCraigGroup.add(createBox(2.59, 0.38, 10.77, 4.46, 0.505, 11.62, matSofaCraig)); // almofada assento
            sofaCraigGroup.add(createBox(4.20, 0.505, 10.79, 4.46, 0.93, 11.60, matSofaCraigCushion)); // almofada encosto macia

            // B. MÓDULO CENTRAL: 2 LUGARES RETOS (profundidade 89 cm: X=3.79 a 4.68m, Z=11.62 a 12.95m, largura 133 cm)
            sofaCraigGroup.add(createBox(3.79, 0.12, 11.62, 4.46, 0.38, 12.95, matSofaCraig)); // base
            sofaCraigGroup.add(createBox(3.79, 0.38, 11.62, 4.46, 0.505, 12.95, matSofaCraig)); // almofada assento (prof. 57 cm)
            // 2 Almofadas de encosto soltas macias (altura 93 cm)
            sofaCraigGroup.add(createBox(4.20, 0.505, 11.64, 4.46, 0.93, 12.27, matSofaCraigCushion));
            sofaCraigGroup.add(createBox(4.20, 0.505, 12.29, 4.46, 0.93, 12.93, matSofaCraigCushion));

            // C. LADO SUL: PUFE / CHAISE INTEGRADA (160 cm de profundidade total: X=3.08 a 4.68m, Z=12.95 a 13.80m)
            sofaCraigGroup.add(createBox(3.08, 0.12, 12.95, 4.46, 0.38, 13.80, matSofaCraig)); // base pufe
            sofaCraigGroup.add(createBox(3.08, 0.38, 12.95, 4.46, 0.505, 13.80, matSofaCraig)); // almofada assento pufe
            sofaCraigGroup.add(createBox(4.20, 0.505, 12.97, 4.46, 0.93, 13.78, matSofaCraigCushion)); // almofada encosto

            // Inicialmente o Craig fica oculto (Keen é o padrão ativo)
            sofaCraigGroup.visible = false;

            // C. MESA DE JANTAR OVAL EXTENSÍVEL NUVETA (SKLUM) - LARGURA TOTAL ESTENDIDA (280 x 110 x 76 cm)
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

            // 6 CADEIRAS DE JANTAR AURA (NORTHDECO - NOGAL / VERDE) ARRUMADAS DEBAIXO DA MESA
            // Lado Norte (3 cadeiras debaixo do tampo viradas para Sul):
            looseFurnitureGroup.add(createAuraChair(1.50, 8.38, 0)); // Norte-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 8.38, 0)); // Norte-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 8.38, 0)); // Norte-Este

            // Lado Sul (3 cadeiras debaixo do tampo viradas para Norte):
            looseFurnitureGroup.add(createAuraChair(1.50, 9.12, Math.PI)); // Sul-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 9.12, Math.PI)); // Sul-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 9.12, Math.PI)); // Sul-Este'''

new_living_furniture = '''            // A. MÓVEL DE TV EM FOLHA DE FREIXO ESCURO (COR E TEXTURA DA MESA NUVETA) E TELEVISÃO 65"
            // Afastado da janela da varanda (Z recuado 25 cm para Norte: Z=10.95 a 13.55m, altura 42 cm)
            looseFurnitureGroup.add(createBox(0.04, 0.0, 10.95, 0.45, 0.42, 13.55, matAshWood));
            looseFurnitureGroup.add(createBox(0.03, 0.42, 10.93, 0.46, 0.45, 13.57, matAshWood)); // tampo fino em freixo

            // Televisão OLED de 65 Polegadas RIGOROSA (Diagonal 165 cm = 65.0", alinhada ao centro da zona de estar Z=12.25m)
            // Proporção 16:9 exata: Largura ecrã 144 cm (Z=11.53 a 12.97m), Altura ecrã 81 cm (Y=0.73 a 1.54m)
            looseFurnitureGroup.add(createBox(0.08, 0.72, 11.52, 0.12, 1.55, 12.98, matFrames)); // Moldura ultrafina 65"
            looseFurnitureGroup.add(createBox(0.12, 0.73, 11.53, 0.125, 1.54, 12.97, matFrames)); // Painel OLED 65"
            looseFurnitureGroup.add(createBox(0.12, 0.47, 11.80, 0.22, 0.54, 12.70, matFrames)); // Barra de som

            // B. SISTEMA DE SOFÁS ALTERNÁVEIS (KEEN EM L vs CRAIG EM U) - AFASTADOS DA JANELA DA VARANDA
            looseFurnitureGroup.add(sofaKeenGroup);
            looseFurnitureGroup.add(sofaCraigGroup);

            // ========================================================
            // OPÇÃO 1: SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN (273 x 160 x 98 cm)
            // ========================================================
            // Afastado da janela para criar passagem confortável de 75 cm até à varanda (Z=10.95 a 13.68m)
            // Pés estruturais do sofá Keen
            sofaKeenGroup.add(createBox(3.62, 0.0, 10.97, 3.72, 0.03, 11.07, matSofaFeet));
            sofaKeenGroup.add(createBox(3.10, 0.0, 11.12, 3.20, 0.03, 11.22, matSofaFeet));
            sofaKeenGroup.add(createBox(3.10, 0.0, 11.88, 3.20, 0.03, 11.98, matSofaFeet));
            sofaKeenGroup.add(createBox(3.62, 0.0, 13.56, 3.72, 0.03, 13.66, matSofaFeet));
            sofaKeenGroup.add(createBox(4.55, 0.0, 10.97, 4.65, 0.03, 11.07, matSofaFeet));
            sofaKeenGroup.add(createBox(4.55, 0.0, 13.56, 4.65, 0.03, 13.66, matSofaFeet));

            // Apoios de Braço Keen (Norte e Sul, largura 15 cm, profundidade 108 cm)
            sofaKeenGroup.add(createBox(3.60, 0.03, 10.95, 4.68, 0.60, 11.10, matSofaGreen));
            sofaKeenGroup.add(createBox(3.60, 0.03, 13.53, 4.68, 0.60, 13.68, matSofaGreen));

            // Encosto principal encostado à parede Este (X=4.44 a 4.68m, altura 70 cm)
            sofaKeenGroup.add(createBox(4.44, 0.03, 11.10, 4.68, 0.70, 13.53, matSofaGreen));

            // Módulo Chaise-longue Keen com Arrumação (Ponta Norte: Z=11.10 a 12.00m, profundidade 160 cm de X=3.08 a 4.68m)
            sofaKeenGroup.add(createBox(3.08, 0.03, 11.10, 4.44, 0.36, 12.00, matSofaGreen));
            sofaKeenGroup.add(createBox(3.08, 0.36, 11.10, 4.44, 0.47, 12.00, matSofaGreen));
            sofaKeenGroup.add(createBox(3.06, 0.38, 11.50, 3.08, 0.41, 11.60, matSofaFeet)); // puxador
            sofaKeenGroup.add(createBox(4.18, 0.47, 11.12, 4.44, 0.77, 11.98, matSofaCushion)); // almofada lombar
            sofaKeenGroup.add(createBox(4.40, 0.68, 11.11, 4.67, 0.98, 11.99, matSofaCushion)); // encosto ajustável

            // Módulo Central Keen (Z=12.00 a 12.76m, profundidade 108 cm)
            sofaKeenGroup.add(createBox(3.60, 0.03, 12.00, 4.44, 0.36, 12.76, matSofaGreen));
            sofaKeenGroup.add(createBox(3.60, 0.36, 12.00, 4.44, 0.47, 12.76, matSofaGreen));
            sofaKeenGroup.add(createBox(4.18, 0.47, 12.02, 4.44, 0.77, 12.74, matSofaCushion));
            sofaKeenGroup.add(createBox(4.40, 0.68, 12.01, 4.67, 0.98, 12.75, matSofaCushion));

            // Módulo Sul Keen (Z=12.76 a 13.53m, profundidade 108 cm)
            sofaKeenGroup.add(createBox(3.60, 0.03, 12.76, 4.44, 0.36, 13.53, matSofaGreen));
            sofaKeenGroup.add(createBox(3.60, 0.36, 12.76, 4.44, 0.47, 13.53, matSofaGreen));
            sofaKeenGroup.add(createBox(4.18, 0.47, 12.78, 4.44, 0.77, 13.51, matSofaCushion));
            sofaKeenGroup.add(createBox(4.40, 0.68, 12.77, 4.67, 0.98, 13.52, matSofaCushion));


            // ========================================================
            // OPÇÃO 2: SOFÁ EM U 4 LUGARES CRAIG COM PUFE E CAMA (333 x 209 x 93 cm)
            // ========================================================
            // Afastado da janela para criar passagem confortável de 73 cm até à varanda (Z=10.37 a 13.70m)
            // Pés Cónicos Stiletto em Nogueira Escura (altura 12 cm de Y=0 a 0.12m)
            sofaCraigGroup.add(createBox(2.62, 0.0, 10.40, 2.70, 0.12, 10.48, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(2.62, 0.0, 11.27, 2.70, 0.12, 11.35, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.80, 0.0, 11.95, 3.88, 0.12, 12.03, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 12.75, 3.18, 0.12, 12.83, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 13.60, 3.18, 0.12, 13.68, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 10.40, 4.63, 0.12, 10.48, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 13.60, 4.63, 0.12, 13.68, matSofaCraigLegs));

            // Apoio de Braço Norte (largura 15 cm: Z=10.37 a 10.52m, profundidade 89 cm: X=3.79 a 4.68m, altura 66 cm)
            sofaCraigGroup.add(createBox(3.79, 0.12, 10.37, 4.68, 0.66, 10.52, matSofaCraig));
            // Apoio de Braço Sul (largura 15 cm: Z=13.55 a 13.70m, profundidade 89 cm: X=3.79 a 4.68m, altura 66 cm)
            sofaCraigGroup.add(createBox(3.79, 0.12, 13.55, 4.68, 0.66, 13.70, matSofaCraig));

            // Estrutura traseira sólida encostada à parede Este (Z=10.52 a 13.70m, total 333 cm)
            sofaCraigGroup.add(createBox(4.46, 0.12, 10.52, 4.68, 0.68, 13.55, matSofaCraig));

            // A. LADO NORTE: CHAISE LONGUE PROFUNDA (208.5 cm de profundidade total: X=2.59 a 4.68m, Z=10.37 a 11.37m)
            sofaCraigGroup.add(createBox(2.59, 0.12, 10.52, 4.46, 0.38, 11.37, matSofaCraig)); // base
            sofaCraigGroup.add(createBox(2.59, 0.38, 10.52, 4.46, 0.505, 11.37, matSofaCraig)); // almofada assento
            sofaCraigGroup.add(createBox(4.20, 0.505, 10.54, 4.46, 0.93, 11.35, matSofaCraigCushion)); // almofada encosto macia

            // B. MÓDULO CENTRAL: 2 LUGARES RETOS (profundidade 89 cm: X=3.79 a 4.68m, Z=11.37 a 12.70m, largura 133 cm)
            sofaCraigGroup.add(createBox(3.79, 0.12, 11.37, 4.46, 0.38, 12.70, matSofaCraig)); // base
            sofaCraigGroup.add(createBox(3.79, 0.38, 11.37, 4.46, 0.505, 12.70, matSofaCraig)); // almofada assento (prof. 57 cm)
            // 2 Almofadas de encosto soltas macias (altura 93 cm)
            sofaCraigGroup.add(createBox(4.20, 0.505, 11.39, 4.46, 0.93, 12.02, matSofaCraigCushion));
            sofaCraigGroup.add(createBox(4.20, 0.505, 12.04, 4.46, 0.93, 12.68, matSofaCraigCushion));

            // C. LADO SUL: PUFE / CHAISE INTEGRADA (160 cm de profundidade total: X=3.08 a 4.68m, Z=12.70 a 13.55m)
            sofaCraigGroup.add(createBox(3.08, 0.12, 12.70, 4.46, 0.38, 13.55, matSofaCraig)); // base pufe
            sofaCraigGroup.add(createBox(3.08, 0.38, 12.70, 4.46, 0.505, 13.55, matSofaCraig)); // almofada assento pufe
            sofaCraigGroup.add(createBox(4.20, 0.505, 12.72, 4.46, 0.93, 13.53, matSofaCraigCushion)); // almofada encosto

            // Inicialmente o Craig fica oculto (Keen é o padrão ativo)
            sofaCraigGroup.visible = false;

            // C. MESA DE JANTAR OVAL EXTENSÍVEL NUVETA (SKLUM) - LARGURA TOTAL ESTENDIDA (280 x 110 x 76 cm)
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

            // 6 CADEIRAS DE JANTAR AURA (NORTHDECO - NOGAL / VERDE) ARRUMADAS DEBAIXO DA MESA
            // Encostos ajustados ligeiramente para trás (Z=8.05 a Norte e Z=9.45 a Sul) eliminando totalmente overlap com o tampo da mesa
            // Lado Norte (3 cadeiras debaixo do tampo viradas para Sul):
            looseFurnitureGroup.add(createAuraChair(1.50, 8.05, 0)); // Norte-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 8.05, 0)); // Norte-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 8.05, 0)); // Norte-Este

            // Lado Sul (3 cadeiras debaixo do tampo viradas para Norte):
            looseFurnitureGroup.add(createAuraChair(1.50, 9.45, Math.PI)); // Sul-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 9.45, Math.PI)); // Sul-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 9.45, Math.PI)); // Sul-Este'''

assert old_living_furniture in content, "old_living_furniture not found"
content = content.replace(old_living_furniture, new_living_furniture)

# --------------------------------------------------------------------------
# 5. Build Midea MDRF705BIE70 French Door Refrigerator Function & Interactive Click
# --------------------------------------------------------------------------
old_build_end = '''            // Monitor Ultrawide minimalista sobre a secretária
            looseFurnitureGroup.add(createBox(7.30, 0.77, 1.65, 7.35, 1.25, 2.25, matFrames));
            looseFurnitureGroup.add(createBox(7.28, 0.77, 1.90, 7.38, 0.90, 2.00, matInox));'''

new_fridge_code = '''            // Monitor Ultrawide minimalista sobre a secretária
            looseFurnitureGroup.add(createBox(7.30, 0.77, 1.65, 7.35, 1.25, 2.25, matFrames));
            looseFurnitureGroup.add(createBox(7.28, 0.77, 1.90, 7.38, 0.90, 2.00, matInox));

            // =========================================================================
            // 5. FRIGORÍFICO AMERICANO FRENCH DOOR MIDEA MDRF705BIE70 (INTERATIVO)
            // =========================================================================
            // Posicionado na parede à esquerda da porta da cozinha (X=5.90 a 6.733m, Z=9.45 a 10.05m)
            // Portas viradas a Sul para a varanda (eixo +Z). Dimensões oficiais: 83.3 cm Largura, 60 cm Profundidade, 191 cm Altura
            buildMideaFrenchDoorRefrigerator();'''

assert old_build_end in content, "old_build_end not found"
content = content.replace(old_build_end, new_fridge_code)

# Now define buildMideaFrenchDoorRefrigerator and interaction handlers before animate()
old_animate_anchor = '''        function animate() {
            requestAnimationFrame(animate);'''

new_fridge_definition = '''        // CONSTRUÇÃO DETALHADA DO FRIGORÍFICO MIDEA MDRF705BIE70
        function buildMideaFrenchDoorRefrigerator() {
            scene.add(fridgeMasterGroup);

            // Dimensões e cotas rigorosas Midea MDRF705BIE70:
            const X1 = 5.90, X2 = 6.733; // Largura: 83.3 cm
            const Z_BACK = 9.45, Z_FRONT_BODY = 9.995, Z_FRONT_DOOR = 10.05; // Profundidade 60.0 cm
            const Y_TOP = 1.91, Y_DIV = 0.86; // Altura: 191.0 cm

            // -------------------------------------------------------------
            // A. CARCAÇA EXTERIOR E ESTRUTURA FIXA (Dark Brushed Titanium)
            // -------------------------------------------------------------
            // Painel lateral esquerdo (junto à entrada da cozinha)
            fridgeMasterGroup.add(createBox(X1, 0.05, Z_BACK, X1 + 0.035, Y_TOP, Z_FRONT_BODY, matFridgeTitanium));
            // Painel lateral direito (encostado à coluna de fornos)
            fridgeMasterGroup.add(createBox(X2 - 0.035, 0.05, Z_BACK, X2, Y_TOP, Z_FRONT_BODY, matFridgeTitanium));
            // Teto superior com grelha de ventilação InstaFit
            fridgeMasterGroup.add(createBox(X1, Y_TOP - 0.035, Z_BACK, X2, Y_TOP, Z_FRONT_BODY, matFridgeTitanium));
            // Parede traseira com isolamento térmico
            fridgeMasterGroup.add(createBox(X1, 0.05, Z_BACK, X2, Y_TOP, Z_BACK + 0.04, matFridgeTitanium));
            // Rodapé inferior com grelha de ventilação frontal
            fridgeMasterGroup.add(createBox(X1, 0.0, Z_BACK, X2, 0.05, Z_FRONT_BODY - 0.03, matFridgeDarkTrim));
            fridgeMasterGroup.add(createBox(X1 + 0.04, 0.005, Z_FRONT_BODY - 0.03, X2 - 0.04, 0.045, Z_FRONT_BODY, matFridgeDarkTrim)); // grelha pés

            // Divisória horizontal isolante entre Frigorífico (cima) e Congelador (baixo)
            fridgeMasterGroup.add(createBox(X1 + 0.035, Y_DIV - 0.02, Z_BACK + 0.04, X2 - 0.035, Y_DIV + 0.015, Z_FRONT_BODY, matFridgeInteriorLiner));
            // Divisória estrutural entre as duas gavetas do congelador
            fridgeMasterGroup.add(createBox(X1 + 0.035, 0.45, Z_BACK + 0.04, X2 - 0.035, 0.465, Z_FRONT_BODY, matFridgeInteriorLiner));

            // -------------------------------------------------------------
            // B. INTERIOR DO FRIGORÍFICO (Zona Superior: Y=0.875 a 1.875m)
            // -------------------------------------------------------------
            // Revestimento interior branco higiénico
            fridgeMasterGroup.add(createBox(X1 + 0.035, Y_DIV + 0.015, Z_BACK + 0.04, X2 - 0.035, Y_TOP - 0.035, Z_BACK + 0.045, matFridgeInteriorLiner));
            // Painel central "Multi-Air Flow" em inox escovado com ranhuras de arrefecimento
            fridgeMasterGroup.add(createBox(6.21, Y_DIV + 0.06, Z_BACK + 0.045, 6.42, Y_TOP - 0.08, Z_BACK + 0.055, matInox));

            // 3 Prateleiras em Vidro Temperado com friso frontal em alumínio acetinado
            const shelfLevels = [1.18, 1.40, 1.62];
            shelfLevels.forEach(y => {
                const shelf = createBox(X1 + 0.04, y, Z_BACK + 0.05, X2 - 0.04, y + 0.012, Z_FRONT_BODY - 0.03, matFridgeGlassShelves);
                fridgeMasterGroup.add(shelf);
                const trim = createBox(X1 + 0.04, y, Z_FRONT_BODY - 0.03, X2 - 0.04, y + 0.014, Z_FRONT_BODY - 0.015, matInox);
                fridgeMasterGroup.add(trim);
            });

            // 2 Gavetas Inferiores de Frescura Transparente (Humidity Care & Fresh Zone)
            const cY1 = Y_DIV + 0.02, cY2 = Y_DIV + 0.28;
            // Gaveta Esquerda
            const crisperL = createBox(X1 + 0.045, cY1, Z_BACK + 0.06, 6.30, cY2, Z_FRONT_BODY - 0.02, matFridgeCrisper);
            fridgeMasterGroup.add(crisperL);
            fridgeMasterGroup.add(createBox(X1 + 0.06, cY2 - 0.03, Z_FRONT_BODY - 0.02, 6.28, cY2, Z_FRONT_BODY - 0.01, matInox)); // pega gaveta
            // Gaveta Direita
            const crisperR = createBox(6.33, cY1, Z_BACK + 0.06, X2 - 0.045, cY2, Z_FRONT_BODY - 0.02, matFridgeCrisper);
            fridgeMasterGroup.add(crisperR);
            fridgeMasterGroup.add(createBox(6.35, cY2 - 0.03, Z_FRONT_BODY - 0.02, X2 - 0.06, cY2, Z_FRONT_BODY - 0.01, matInox)); // pega gaveta

            // Barra de Luz LED Superior no teto do frigorífico
            const ledLamp = createBox(6.12, Y_TOP - 0.045, Z_BACK + 0.15, 6.51, Y_TOP - 0.036, Z_FRONT_BODY - 0.10, matFridgeLedLight);
            fridgeMasterGroup.add(ledLamp);

            // Ponto de luz dinâmico interior (acende gradualmente ao abrir o frigorífico)
            fridgeInteriorPointLight = new THREE.PointLight(0xEDF7FF, 0.0, 3.8, 2.0);
            fridgeInteriorPointLight.position.set(6.316, Y_TOP - 0.12, 9.75);
            fridgeMasterGroup.add(fridgeInteriorPointLight);

            // -------------------------------------------------------------
            // C. PORTAS FRANCESAS SUPERIORES (Abrir/Fechar com Rotação Y)
            // -------------------------------------------------------------
            const doorW = (X2 - X1) / 2 - 0.002; // 0.4145m cada folha
            const doorH = Y_TOP - Y_DIV - 0.01; // 1.04m

            // 1. Porta Francesa Esquerda (Pivot Hinge em X1=5.90, Z=10.00)
            fridgeDoorLeftGroup.position.set(X1, 0, Z_FRONT_BODY);
            fridgeMasterGroup.add(fridgeDoorLeftGroup);

            // Folha de porta esquerda (coordenadas locais relativas ao pivot)
            const doorLMesh = createBox(0.001, Y_DIV + 0.01, 0.0, doorW, Y_TOP - 0.005, 0.055, matFridgeTitanium);
            doorLMesh.userData = { type: 'fridge' };
            fridgeDoorLeftGroup.add(doorLMesh);
            fridgeClickableObjects.push(doorLMesh);

            // Puxador integrado vertical encastrado na aresta central interior
            fridgeDoorLeftGroup.add(createBox(doorW - 0.025, Y_DIV + 0.01, 0.01, doorW, Y_DIV + 0.45, 0.056, matFridgeDarkTrim));

            // Ecrã Digital Touch Screen LED elegante na face da porta esquerda (4°C / -18°C)
            const displayMesh = createBox(0.14, 1.42, 0.0555, 0.28, 1.62, 0.057, matFridgeDisplayPanel);
            displayMesh.userData = { type: 'fridge' };
            fridgeDoorLeftGroup.add(displayMesh);
            fridgeClickableObjects.push(displayMesh);

            // Indicador luminoso digital do ecrã
            const screenLed1 = createBox(0.16, 1.54, 0.0572, 0.26, 1.57, 0.058, matFridgeDisplayLed);
            fridgeDoorLeftGroup.add(screenLed1);
            const screenLed2 = createBox(0.16, 1.46, 0.0572, 0.24, 1.49, 0.058, matFridgeDisplayLed);
            fridgeDoorLeftGroup.add(screenLed2);

            // 3 Prateleiras/Balcões de porta interiores para garrafas e condimentos
            [0.94, 1.25, 1.56].forEach(by => {
                const b = createBox(0.03, by, -0.08, doorW - 0.03, by + 0.10, 0.0, matFridgeCrisper);
                fridgeDoorLeftGroup.add(b);
                const bEdge = createBox(0.03, by + 0.08, -0.085, doorW - 0.03, by + 0.10, -0.075, matInox);
                fridgeDoorLeftGroup.add(bEdge);
            });

            // 2. Porta Francesa Direita (Pivot Hinge em X2=6.733, Z=10.00)
            fridgeDoorRightGroup.position.set(X2, 0, Z_FRONT_BODY);
            fridgeMasterGroup.add(fridgeDoorRightGroup);

            // Folha de porta direita (coordenadas locais relativas ao pivot)
            const doorRMesh = createBox(-doorW, Y_DIV + 0.01, 0.0, -0.001, Y_TOP - 0.005, 0.055, matFridgeTitanium);
            doorRMesh.userData = { type: 'fridge' };
            fridgeDoorRightGroup.add(doorRMesh);
            fridgeClickableObjects.push(doorRMesh);

            // Puxador integrado vertical encastrado
            fridgeDoorRightGroup.add(createBox(-doorW, Y_DIV + 0.01, 0.01, -doorW + 0.025, Y_DIV + 0.45, 0.056, matFridgeDarkTrim));

            // Logótipo Midea cromado minimalista no topo da porta direita
            fridgeDoorRightGroup.add(createBox(-0.25, Y_TOP - 0.09, 0.0555, -0.16, Y_TOP - 0.075, 0.0565, matInox));

            // 3 Prateleiras/Balcões de porta interiores
            [0.94, 1.25, 1.56].forEach(by => {
                const b = createBox(-doorW + 0.03, by, -0.08, -0.03, by + 0.10, 0.0, matFridgeCrisper);
                fridgeDoorRightGroup.add(b);
                const bEdge = createBox(-doorW + 0.03, by + 0.08, -0.085, -0.03, by + 0.10, -0.075, matInox);
                fridgeDoorRightGroup.add(bEdge);
            });

            // -------------------------------------------------------------
            // D. GAVETAS DO CONGELADOR INFERIORES (Abrir/Fechar com Deslizamento Z)
            // -------------------------------------------------------------
            // 1. Gaveta Superior do Congelador (Y=0.465 a 0.845m)
            freezerDrawerTopGroup.position.set(0, 0, 0);
            fridgeMasterGroup.add(freezerDrawerTopGroup);

            const drawerTopFront = createBox(X1 + 0.002, 0.465, Z_FRONT_BODY, X2 - 0.002, 0.845, Z_FRONT_DOOR, matFridgeTitanium);
            drawerTopFront.userData = { type: 'freezer' };
            freezerDrawerTopGroup.add(drawerTopFront);
            fridgeClickableObjects.push(drawerTopFront);

            // Puxador integrado de gola na aresta superior da gaveta
            freezerDrawerTopGroup.add(createBox(X1 + 0.15, 0.815, Z_FRONT_BODY + 0.01, X2 - 0.15, 0.845, Z_FRONT_DOOR - 0.01, matFridgeDarkTrim));

            // Cesto interior de arrumação do congelador
            const basketTop = createBox(X1 + 0.05, 0.49, Z_BACK + 0.06, X2 - 0.05, 0.78, Z_FRONT_BODY - 0.01, matFridgeCrisper);
            freezerDrawerTopGroup.add(basketTop);

            // 2. Gaveta Inferior Profunda do Congelador (Y=0.055 a 0.445m)
            freezerDrawerBottomGroup.position.set(0, 0, 0);
            fridgeMasterGroup.add(freezerDrawerBottomGroup);

            const drawerBottomFront = createBox(X1 + 0.002, 0.055, Z_FRONT_BODY, X2 - 0.002, 0.445, Z_FRONT_DOOR, matFridgeTitanium);
            drawerBottomFront.userData = { type: 'freezer' };
            freezerDrawerBottomGroup.add(drawerBottomFront);
            fridgeClickableObjects.push(drawerBottomFront);

            // Puxador integrado de gola na aresta superior da gaveta
            freezerDrawerBottomGroup.add(createBox(X1 + 0.15, 0.415, Z_FRONT_BODY + 0.01, X2 - 0.15, 0.445, Z_FRONT_DOOR - 0.01, matFridgeDarkTrim));

            // Cesto interior fundo do congelador
            const basketBottom = createBox(X1 + 0.05, 0.08, Z_BACK + 0.06, X2 - 0.05, 0.39, Z_FRONT_BODY - 0.01, matFridgeCrisper);
            freezerDrawerBottomGroup.add(basketBottom);

            // Configurar interação por clique e hover nos componentes
            setupFridgeInteraction();
        }

        // Estado e Lógica de Abertura/Fecho Interativo
        let isFridgeOpen = false;
        let isFreezerOpen = false;

        function showFridgeToast(msg) {
            const toast = document.getElementById('fridge-toast');
            if (!toast) return;
            toast.textContent = msg;
            toast.style.opacity = '1';
            clearTimeout(window._fridgeToastTimer);
            window._fridgeToastTimer = setTimeout(() => {
                toast.style.opacity = '0';
            }, 2500);
        }

        function toggleFridge() {
            isFridgeOpen = !isFridgeOpen;
            const btn = document.getElementById('btn-toggle-fridge');
            if (btn) btn.classList.toggle('active', isFridgeOpen);
            showFridgeToast(isFridgeOpen ? '❄️ Frigorífico Midea MDRF705BIE70: Portas Abertas' : '❄️ Frigorífico Midea: Portas Fechadas');
        }

        function toggleFreezer() {
            isFreezerOpen = !isFreezerOpen;
            const btn = document.getElementById('btn-toggle-freezer');
            if (btn) btn.classList.toggle('active', isFreezerOpen);
            showFridgeToast(isFreezerOpen ? '🧊 Congelador Midea MDRF705BIE70: Gavetas Abertas' : '🧊 Congelador Midea: Gavetas Fechadas');
        }

        function setupFridgeInteraction() {
            const raycaster = new THREE.Raycaster();
            const mouse = new THREE.Vector2();
            let pDownX = 0, pDownY = 0;

            renderer.domElement.addEventListener('pointerdown', (e) => {
                pDownX = e.clientX;
                pDownY = e.clientY;
            });

            renderer.domElement.addEventListener('pointerup', (e) => {
                const dist = Math.hypot(e.clientX - pDownX, e.clientY - pDownY);
                if (dist > 6) return; // Movimento de arrasto da órbita 3D

                const rect = renderer.domElement.getBoundingClientRect();
                mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
                mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

                raycaster.setFromCamera(mouse, camera);
                const hits = raycaster.intersectObjects(fridgeClickableObjects, true);
                if (hits.length > 0) {
                    let cur = hits[0].object;
                    while (cur && !cur.userData?.type && cur.parent) cur = cur.parent;
                    if (cur?.userData?.type === 'fridge') {
                        toggleFridge();
                    } else if (cur?.userData?.type === 'freezer') {
                        toggleFreezer();
                    }
                }
            });

            renderer.domElement.addEventListener('pointermove', (e) => {
                const rect = renderer.domElement.getBoundingClientRect();
                mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
                mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

                raycaster.setFromCamera(mouse, camera);
                const hits = raycaster.intersectObjects(fridgeClickableObjects, true);
                container.style.cursor = hits.length > 0 ? 'pointer' : 'default';
            });
        }

        function animate() {
            requestAnimationFrame(animate);

            // Interpolação física suave (lerp) para abertura/fecho das portas e gavetas do Frigorífico Midea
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
            }'''

assert old_animate_anchor in content, "old_animate_anchor not found"
content = content.replace(old_animate_anchor, new_fridge_definition)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully updated index.html!")
