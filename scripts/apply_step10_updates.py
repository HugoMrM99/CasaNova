import sys
import shutil

sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# --------------------------------------------------------------------------
# 1. Remove fridge buttons from sidebar panel
# --------------------------------------------------------------------------
old_sidebar_fridge = '''                <div>
                    <div class="section-title">Frigorífico Midea MDRF705BIE70</div>
                    <div class="btn-group">
                        <button class="btn" id="btn-toggle-fridge" onclick="toggleFridge()">❄️ Frigorífico</button>
                        <button class="btn" id="btn-toggle-freezer" onclick="toggleFreezer()">🧊 Congelador</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Clica diretamente nas portas ou gavetas no modelo 3D para abrir e fechar.
                    </div>
                </div>'''

assert old_sidebar_fridge in content, "old_sidebar_fridge not found"
content = content.replace(old_sidebar_fridge, '')

# --------------------------------------------------------------------------
# 2. Update createAuraChair function to support click animation & state
# --------------------------------------------------------------------------
old_chair_func = '''        // Função para construir a Cadeira de Jantar AURA (Northdeco - Nogal/Verde)
        function createAuraChair(cx, cz, facingAngleRad) {
            const chairGroup = new THREE.Group();
            chairGroup.position.set(cx, 0, cz);
            chairGroup.rotation.y = facingAngleRad;

            // Pernas em metal com efeito nogueira (4 pernas)
            // Dianteiras (altura 41 cm)
            chairGroup.add(createBox(-0.21, 0.0, 0.16, -0.17, 0.41, 0.20, matAuraLegs));
            chairGroup.add(createBox(0.17, 0.0, 0.16, 0.21, 0.41, 0.20, matAuraLegs));
            // Traseiras (sobem do chão até à base do encosto: 65 cm)
            chairGroup.add(createBox(-0.19, 0.0, -0.19, -0.15, 0.65, -0.15, matAuraLegs));
            chairGroup.add(createBox(0.15, 0.0, -0.19, 0.19, 0.65, -0.15, matAuraLegs));
            // Estrutura de travessa sob o assento
            chairGroup.add(createBox(-0.18, 0.38, -0.16, 0.18, 0.41, 0.17, matAuraLegs));

            // Assento redondo almofadado em tecido verde (altura do assento = 46 cm)
            const seatGeo = new THREE.CylinderGeometry(0.24, 0.24, 0.06, 24);
            seatGeo.scale(1.0, 1.0, 0.95);
            const seatMesh = new THREE.Mesh(seatGeo, matAuraFabric);
            seatMesh.position.set(0, 0.43, 0.01);
            seatMesh.castShadow = true;
            seatMesh.receiveShadow = true;
            chairGroup.add(seatMesh);

            // Encosto curvo envolvente característico da cadeira Aura (altura 77 cm)
            // Centro acolchoado
            chairGroup.add(createBox(-0.19, 0.62, -0.19, 0.19, 0.77, -0.12, matAuraFabric));
            // Abas curvas laterais envolventes
            chairGroup.add(createBox(-0.24, 0.62, -0.16, -0.18, 0.77, -0.07, matAuraFabric));
            chairGroup.add(createBox(0.18, 0.62, -0.16, 0.24, 0.77, -0.07, matAuraFabric));

            return chairGroup;
        }'''

new_chair_func = '''        // Arrays para objetos clicáveis e animados
        const animatedChairs = [];
        const chairClickableObjects = [];
        const sofaClickableObjects = [];
        const sofaKeenChaiseLid = new THREE.Group();
        const sofaKeenSlidingSeats = new THREE.Group();
        const sofaCraigChaiseLid = new THREE.Group();
        const sofaCraigSlidingSeats = new THREE.Group();

        // Função para construir a Cadeira de Jantar AURA (Northdeco - Nogal/Verde)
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
        }'''

assert old_chair_func in content, "old_chair_func not found"
content = content.replace(old_chair_func, new_chair_func)

# --------------------------------------------------------------------------
# 3. Update buildFixedArchitecture:
#    - Corridor East wall and Entrance portal little walls (Request 5)
#    - Kitchen wall where fridge is backed: 8cm wider than fridge (Request 1)
# --------------------------------------------------------------------------
old_corridor_floor = '''            // Corredor Nascente (ligação ao Hall de Entrada, a nascente da IS02 - ZERO sobreposição com o WC!)
            fixedArchitectureGroup.add(createFloorPlane(5.17, 5.25, 6.94, 7.20, matFloorWood, 0.001));'''

new_corridor_floor = '''            // Corredor Nascente (ligação rigorosa entre quartos e Hall de Entrada, a nascente da IS02)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 5.25, 6.25, 7.07, matFloorWood, 0.001));
            // Passagem do Corredor para o Hall de Entrada (entre as duas pequenas paredes/pilares)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 7.07, 6.18, 7.20, matFloorWood, 0.001));'''

assert old_corridor_floor in content, "old_corridor_floor not found"
content = content.replace(old_corridor_floor, new_corridor_floor)

# Add the two little walls and the corridor east wall in buildFixedArchitecture
old_wc_hall_walls = '''            // Parede Este 100% SÓLIDA (X=5.17 a 5.29, Z=5.25 a 7.20 - fecha perfeitamente o canto Sudeste sem falhas):
            fixedArchitectureGroup.add(createBox(5.17, 0.0, 5.25, 5.29, WALL_H, 7.20, matWallInterior));
            // Parede Norte (com calha de porta de correr embutida e vão livre de passagem):
            fixedArchitectureGroup.add(createBox(1.87, 0.0, 5.25, 4.25, WALL_H, 5.37, matWallInterior)); // gaveta da calha embutida
            fixedArchitectureGroup.add(createBox(4.25, DOOR_H, 5.25, 5.10, WALL_H, 5.37, matWallInterior)); // verga do vão de entrada
            fixedArchitectureGroup.add(createBox(5.10, 0.0, 5.25, 5.17, WALL_H, 5.37, matWallInterior)); // batente direito'''

new_wc_hall_walls = '''            // Parede Este 100% SÓLIDA da IS02 (X=5.17 a 5.29, Z=5.25 a 7.07):
            fixedArchitectureGroup.add(createBox(5.17, 0.0, 5.25, 5.29, WALL_H, 7.07, matWallInterior));
            // Parede Norte (com calha de porta de correr embutida e vão livre de passagem):
            fixedArchitectureGroup.add(createBox(1.87, 0.0, 5.25, 4.25, WALL_H, 5.37, matWallInterior)); // gaveta da calha embutida
            fixedArchitectureGroup.add(createBox(4.25, DOOR_H, 5.25, 5.10, WALL_H, 5.37, matWallInterior)); // verga do vão de entrada
            fixedArchitectureGroup.add(createBox(5.10, 0.0, 5.25, 5.17, WALL_H, 5.37, matWallInterior)); // batente direito

            // CORREDOR DOS QUARTOS & PORTAL DE TRANSIÇÃO (AS DUAS PEQUENAS PAREDES DO CORREDOR):
            // 1. Pequena parede Poente (pilar/retorno de transição junto à IS02):
            fixedArchitectureGroup.add(createBox(5.17, 0.0, 7.07, 5.29, WALL_H, 7.35, matWallInterior));
            // 2. Pequena parede Nascente (pilar/retorno de transição oposto):
            fixedArchitectureGroup.add(createBox(6.18, 0.0, 7.07, 6.30, WALL_H, 7.20, matWallInterior));
            // 3. Verga superior do vão livre de passagem entre as duas pequenas paredes:
            fixedArchitectureGroup.add(createBox(5.29, DOOR_H, 7.07, 6.18, WALL_H, 7.20, matWallInterior));
            // 4. Parede Nascente do corredor (junto à caixa de elevador do edifício, de Z=5.25 a 7.07):
            fixedArchitectureGroup.add(createBox(6.25, 0.0, 5.25, 6.37, WALL_H, 7.07, matWallInterior));'''

assert old_wc_hall_walls in content, "old_wc_hall_walls not found"
content = content.replace(old_wc_hall_walls, new_wc_hall_walls)

# Update kitchen wall where fridge is backed (8 cm wider than fridge, keeping kitchen size identical)
old_kitchen_wall = '''            // ----------------------------------------------------
            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 9.43 - WT, 5.00, WALL_H, 9.43, matWallInterior));
            fixedArchitectureGroup.add(createBox(5.00, DOOR_H, 9.43 - WT, 5.85, WALL_H, 9.43, matWallInterior)); // verga da porta da cozinha
            fixedArchitectureGroup.add(createBox(5.85, 0.0, 9.43 - WT, 7.22, WALL_H, 9.43, matWallInterior));
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43, matWallInterior)); // divisória lavandaria'''

new_kitchen_wall = '''            // ----------------------------------------------------
            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal
            // Parede de encosto do Frigorífico: exatamente 8 cm mais larga que o frigorífico Midea (83.3 + 8 = 91.3 cm de X=6.307 a 7.22m)
            // A porta da cozinha ajusta-se a esta dimensão mantendo a área e dimensão total da cozinha inalterada:
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 9.43 - WT, 5.407, WALL_H, 9.43, matWallInterior)); // batente poente (58.7 cm)
            fixedArchitectureGroup.add(createBox(5.407, DOOR_H, 9.43 - WT, 6.307, WALL_H, 9.43, matWallInterior)); // verga da porta da cozinha (vão livre standard 90 cm)
            fixedArchitectureGroup.add(createBox(6.307, 0.0, 9.43 - WT, 7.22, WALL_H, 9.43, matWallInterior)); // parede de encosto do frigorífico (91.3 cm)
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43, matWallInterior)); // divisória lavandaria'''

assert old_kitchen_wall in content, "old_kitchen_wall not found"
content = content.replace(old_kitchen_wall, new_kitchen_wall)

# --------------------------------------------------------------------------
# 4. Update Sofas: Baú com arrumação na Chaise-longue + Cama deslizante
# --------------------------------------------------------------------------
old_sofa_blocks = '''            // ========================================================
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
            sofaCraigGroup.add(createBox(4.20, 0.505, 12.72, 4.46, 0.93, 13.53, matSofaCraigCushion)); // almofada encosto'''

new_sofa_blocks = '''            // ========================================================
            // OPÇÃO 1: SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN (273 x 160 x 98 cm)
            // Com animação interativa do Baú de Arrumação e Extensão da Cama
            // ========================================================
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

            // Módulo Chaise-longue Keen: Base Oca com Baú de Arrumação (Z=11.10 a 12.00m)
            sofaKeenGroup.add(createBox(3.08, 0.03, 11.10, 4.44, 0.06, 12.00, matSofaGreen)); // fundo interior
            sofaKeenGroup.add(createBox(3.08, 0.06, 11.10, 3.12, 0.36, 12.00, matSofaGreen)); // lateral frente
            sofaKeenGroup.add(createBox(4.40, 0.06, 11.10, 4.44, 0.36, 12.00, matSofaGreen)); // lateral trás
            sofaKeenGroup.add(createBox(3.12, 0.06, 11.10, 4.40, 0.36, 11.14, matSofaGreen)); // lateral norte
            sofaKeenGroup.add(createBox(3.12, 0.06, 11.96, 4.40, 0.36, 12.00, matSofaGreen)); // lateral sul
            // Arrumação interior no baú: edredão dobrado e almofadas
            sofaKeenGroup.add(createBox(3.18, 0.06, 11.18, 4.34, 0.26, 11.92, matBedLinen));
            sofaKeenGroup.add(createBox(3.28, 0.26, 11.24, 3.88, 0.33, 11.86, matBedLinen));

            // Tampa rebatível da Chaise-longue Keen (Pivot no eixo posterior X=4.42, Y=0.36, Z=11.55)
            sofaKeenChaiseLid.position.set(4.42, 0.36, 11.55);
            sofaKeenChaiseLid.userData = { type: 'sofa-chaise', isOpen: false, targetRotZ: 0.0 };
            sofaKeenGroup.add(sofaKeenChaiseLid);

            function addKeenChaiseMesh(m) {
                m.userData = { type: 'sofa-chaise' };
                sofaKeenChaiseLid.add(m);
                sofaClickableObjects.push(m);
                return m;
            }
            // Almofada do assento da chaise (relativa ao pivot)
            addKeenChaiseMesh(createBox(-1.34, 0.0, -0.45, 0.02, 0.11, 0.45, matSofaGreen));
            addKeenChaiseMesh(createBox(-1.36, 0.02, -0.05, -1.34, 0.05, 0.05, matSofaFeet)); // puxador
            addKeenChaiseMesh(createBox(-0.24, 0.11, -0.43, 0.02, 0.41, 0.43, matSofaCushion)); // almofada lombar
            sofaKeenGroup.add(createBox(4.40, 0.68, 11.11, 4.67, 0.98, 11.99, matSofaCushion)); // encosto fixo topo

            // Base estrutural fixa sob os 2 assentos normais Keen
            sofaKeenGroup.add(createBox(3.64, 0.03, 12.00, 4.44, 0.34, 13.53, matSofaGreen));
            // Almofadas de encosto fixas
            sofaKeenGroup.add(createBox(4.18, 0.47, 12.02, 4.44, 0.77, 12.74, matSofaCushion));
            sofaKeenGroup.add(createBox(4.40, 0.68, 12.01, 4.67, 0.98, 12.75, matSofaCushion));
            sofaKeenGroup.add(createBox(4.18, 0.47, 12.78, 4.44, 0.77, 13.51, matSofaCushion));
            sofaKeenGroup.add(createBox(4.40, 0.68, 12.77, 4.67, 0.98, 13.52, matSofaCushion));

            // Assentos deslizantes Keen (Extensão da Cama para a frente em -X ao clicar)
            sofaKeenSlidingSeats.position.set(0, 0, 0);
            sofaKeenSlidingSeats.userData = { type: 'sofa-bed', isOpen: false, targetX: 0.0 };
            sofaKeenGroup.add(sofaKeenSlidingSeats);

            function addKeenBedMesh(m) {
                m.userData = { type: 'sofa-bed' };
                sofaKeenSlidingSeats.add(m);
                sofaClickableObjects.push(m);
                return m;
            }
            // Gavetão e almofadas deslizantes dos assentos
            addKeenBedMesh(createBox(3.58, 0.04, 12.02, 4.42, 0.36, 13.51, matSofaGreen));
            addKeenBedMesh(createBox(3.60, 0.36, 12.00, 4.44, 0.47, 12.76, matSofaGreen)); // assento central
            addKeenBedMesh(createBox(3.60, 0.36, 12.76, 4.44, 0.47, 13.53, matSofaGreen)); // assento sul
            addKeenBedMesh(createBox(3.55, 0.20, 12.65, 3.58, 0.24, 12.85, matSofaFeet)); // fita de puxar
            addKeenBedMesh(createBox(3.62, 0.14, 12.06, 4.38, 0.44, 13.47, matBedLinen)); // colchão de cama suplementar


            // ========================================================
            // OPÇÃO 2: SOFÁ EM U 4 LUGARES CRAIG COM PUFE E CAMA (333 x 209 x 93 cm)
            // Com animação interativa do Baú de Arrumação e Extensão da Cama
            // ========================================================
            sofaCraigGroup.add(createBox(2.62, 0.0, 10.40, 2.70, 0.12, 10.48, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(2.62, 0.0, 11.27, 2.70, 0.12, 11.35, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.80, 0.0, 11.95, 3.88, 0.12, 12.03, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 12.75, 3.18, 0.12, 12.83, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 13.60, 3.18, 0.12, 13.68, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 10.40, 4.63, 0.12, 10.48, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 13.60, 4.63, 0.12, 13.68, matSofaCraigLegs));

            // Apoio de Braço Norte e Sul
            sofaCraigGroup.add(createBox(3.79, 0.12, 10.37, 4.68, 0.66, 10.52, matSofaCraig));
            sofaCraigGroup.add(createBox(3.79, 0.12, 13.55, 4.68, 0.66, 13.70, matSofaCraig));
            sofaCraigGroup.add(createBox(4.46, 0.12, 10.52, 4.68, 0.68, 13.55, matSofaCraig));

            // A. LADO NORTE: CHAISE LONGUE CRAIG COM BAÚ DE ARRUMAÇÃO
            sofaCraigGroup.add(createBox(2.59, 0.12, 10.52, 4.46, 0.15, 11.37, matSofaCraig)); // fundo do baú
            sofaCraigGroup.add(createBox(2.59, 0.15, 10.52, 2.63, 0.38, 11.37, matSofaCraig)); // frente
            sofaCraigGroup.add(createBox(4.42, 0.15, 10.52, 4.46, 0.38, 11.37, matSofaCraig)); // trás
            sofaCraigGroup.add(createBox(2.63, 0.15, 10.52, 4.42, 0.38, 10.56, matSofaCraig)); // norte
            sofaCraigGroup.add(createBox(2.63, 0.15, 11.33, 4.42, 0.38, 11.37, matSofaCraig)); // sul
            // Lençóis e almofadas no baú Craig
            sofaCraigGroup.add(createBox(2.68, 0.15, 10.60, 4.34, 0.32, 11.30, matBedLinen));

            // Tampa móvel da Chaise-longue Craig (Pivot em X=4.44, Y=0.38, Z=10.95)
            sofaCraigChaiseLid.position.set(4.44, 0.38, 10.95);
            sofaCraigChaiseLid.userData = { type: 'sofa-chaise', isOpen: false, targetRotZ: 0.0 };
            sofaCraigGroup.add(sofaCraigChaiseLid);

            function addCraigChaiseMesh(m) {
                m.userData = { type: 'sofa-chaise' };
                sofaCraigChaiseLid.add(m);
                sofaClickableObjects.push(m);
                return m;
            }
            addCraigChaiseMesh(createBox(2.59 - 4.44, 0.0, 10.52 - 10.95, 4.46 - 4.44, 0.505 - 0.38, 11.37 - 10.95, matSofaCraig));
            addCraigChaiseMesh(createBox(4.20 - 4.44, 0.505 - 0.38, 10.54 - 10.95, 4.46 - 4.44, 0.93 - 0.38, 11.35 - 10.95, matSofaCraigCushion));

            // B. MÓDULO CENTRAL: 2 LUGARES RETOS CRAIG COM CAMA DESLIZANTE
            sofaCraigGroup.add(createBox(3.83, 0.12, 11.37, 4.46, 0.36, 12.70, matSofaCraig)); // base fixa
            sofaCraigGroup.add(createBox(4.20, 0.505, 11.39, 4.46, 0.93, 12.02, matSofaCraigCushion));
            sofaCraigGroup.add(createBox(4.20, 0.505, 12.04, 4.46, 0.93, 12.68, matSofaCraigCushion));

            // Assento central deslizante (Modo Cama)
            sofaCraigSlidingSeats.position.set(0, 0, 0);
            sofaCraigSlidingSeats.userData = { type: 'sofa-bed', isOpen: false, targetX: 0.0 };
            sofaCraigGroup.add(sofaCraigSlidingSeats);

            function addCraigBedMesh(m) {
                m.userData = { type: 'sofa-bed' };
                sofaCraigSlidingSeats.add(m);
                sofaClickableObjects.push(m);
                return m;
            }
            addCraigBedMesh(createBox(3.77, 0.12, 11.39, 3.83, 0.38, 12.68, matSofaCraig));
            addCraigBedMesh(createBox(3.79, 0.38, 11.37, 4.46, 0.505, 12.70, matSofaCraig));
            addCraigBedMesh(createBox(3.81, 0.22, 11.41, 4.42, 0.49, 12.66, matBedLinen)); // extensão cama

            // C. LADO SUL: PUFE / CHAISE INTEGRADA
            sofaCraigGroup.add(createBox(3.08, 0.12, 12.70, 4.46, 0.38, 13.55, matSofaCraig));
            sofaCraigGroup.add(createBox(3.08, 0.38, 12.70, 4.46, 0.505, 13.55, matSofaCraig));
            sofaCraigGroup.add(createBox(4.20, 0.505, 12.72, 4.46, 0.93, 13.53, matSofaCraigCushion));'''

assert old_sofa_blocks in content, "old_sofa_blocks not found"
content = content.replace(old_sofa_blocks, new_sofa_blocks)

# --------------------------------------------------------------------------
# 5. Update Dining Chairs Placement:
#    Closer to the table (Z=8.16 North, Z=9.34 South)
# --------------------------------------------------------------------------
old_chairs_placement = '''            // 6 CADEIRAS DE JANTAR AURA (NORTHDECO - NOGAL / VERDE) ARRUMADAS DEBAIXO DA MESA
            // Encostos ajustados ligeiramente para trás (Z=8.05 a Norte e Z=9.45 a Sul) eliminando totalmente overlap com o tampo da mesa
            // Lado Norte (3 cadeiras debaixo do tampo viradas para Sul):
            looseFurnitureGroup.add(createAuraChair(1.50, 8.05, 0)); // Norte-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 8.05, 0)); // Norte-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 8.05, 0)); // Norte-Este

            // Lado Sul (3 cadeiras debaixo do tampo viradas para Norte):
            looseFurnitureGroup.add(createAuraChair(1.50, 9.45, Math.PI)); // Sul-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 9.45, Math.PI)); // Sul-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 9.45, Math.PI)); // Sul-Este'''

new_chairs_placement = '''            // 6 CADEIRAS DE JANTAR AURA (NORTHDECO - NOGAL / VERDE) INTERATIVAS
            // Mais próximas da mesa (Z=8.16 a Norte e Z=9.34 a Sul) com animação suave de deslizar ao clicar
            // Lado Norte (3 cadeiras debaixo do tampo viradas para Sul):
            looseFurnitureGroup.add(createAuraChair(1.50, 8.16, 0, true)); // Norte-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 8.16, 0, true)); // Norte-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 8.16, 0, true)); // Norte-Este

            // Lado Sul (3 cadeiras debaixo do tampo viradas para Norte):
            looseFurnitureGroup.add(createAuraChair(1.50, 9.34, Math.PI, false)); // Sul-Oeste
            looseFurnitureGroup.add(createAuraChair(2.50, 9.34, Math.PI, false)); // Sul-Centro
            looseFurnitureGroup.add(createAuraChair(3.50, 9.34, Math.PI, false)); // Sul-Este'''

assert old_chairs_placement in content, "old_chairs_placement not found"
content = content.replace(old_chairs_placement, new_chairs_placement)

# --------------------------------------------------------------------------
# 6. Update Midea Fridge Coordinates to center on the 91.3 cm wall:
#    X1 = 6.347, X2 = 7.180 (centered on wall X=6.307 to 7.220 with 4 cm margin on each side)
# --------------------------------------------------------------------------
old_fridge_coords = '''            // Dimensões e cotas rigorosas Midea MDRF705BIE70:
            const X1 = 5.90, X2 = 6.733; // Largura: 83.3 cm
            const Z_BACK = 9.45, Z_FRONT_BODY = 9.995, Z_FRONT_DOOR = 10.05; // Profundidade 60.0 cm
            const Y_TOP = 1.91, Y_DIV = 0.86; // Altura: 191.0 cm'''

new_fridge_coords = '''            // Dimensões e cotas rigorosas Midea MDRF705BIE70:
            // Centrado rigorosamente na parede de encosto de 91.3 cm (X=6.307 a 7.220m com 4 cm de folga lateral)
            const X1 = 6.347, X2 = 7.180; // Largura: 83.3 cm
            const Z_BACK = 9.45, Z_FRONT_BODY = 9.995, Z_FRONT_DOOR = 10.05; // Profundidade 60.0 cm
            const Y_TOP = 1.91, Y_DIV = 0.86; // Altura: 191.0 cm
            const X_MID = (X1 + X2) / 2;'''

assert old_fridge_coords in content, "old_fridge_coords not found"
content = content.replace(old_fridge_coords, new_fridge_coords)

# Update internal fridge details that used hardcoded X values
old_fridge_internals = '''            // Painel central "Multi-Air Flow" em inox escovado com ranhuras de arrefecimento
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
            fridgeInteriorPointLight.position.set(6.316, Y_TOP - 0.12, 9.75);'''

new_fridge_internals = '''            // Painel central "Multi-Air Flow" em inox escovado com ranhuras de arrefecimento
            fridgeMasterGroup.add(createBox(X_MID - 0.105, Y_DIV + 0.06, Z_BACK + 0.045, X_MID + 0.105, Y_TOP - 0.08, Z_BACK + 0.055, matInox));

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
            const crisperL = createBox(X1 + 0.045, cY1, Z_BACK + 0.06, X_MID - 0.015, cY2, Z_FRONT_BODY - 0.02, matFridgeCrisper);
            fridgeMasterGroup.add(crisperL);
            fridgeMasterGroup.add(createBox(X1 + 0.06, cY2 - 0.03, Z_FRONT_BODY - 0.02, X_MID - 0.03, cY2, Z_FRONT_BODY - 0.01, matInox)); // pega gaveta
            // Gaveta Direita
            const crisperR = createBox(X_MID + 0.015, cY1, Z_BACK + 0.06, X2 - 0.045, cY2, Z_FRONT_BODY - 0.02, matFridgeCrisper);
            fridgeMasterGroup.add(crisperR);
            fridgeMasterGroup.add(createBox(X_MID + 0.03, cY2 - 0.03, Z_FRONT_BODY - 0.02, X2 - 0.06, cY2, Z_FRONT_BODY - 0.01, matInox)); // pega gaveta

            // Barra de Luz LED Superior no teto do frigorífico
            const ledLamp = createBox(X_MID - 0.20, Y_TOP - 0.045, Z_BACK + 0.15, X_MID + 0.20, Y_TOP - 0.036, Z_FRONT_BODY - 0.10, matFridgeLedLight);
            fridgeMasterGroup.add(ledLamp);

            // Ponto de luz dinâmico interior (acende gradualmente ao abrir o frigorífico)
            fridgeInteriorPointLight = new THREE.PointLight(0xEDF7FF, 0.0, 3.8, 2.0);
            fridgeInteriorPointLight.position.set(X_MID, Y_TOP - 0.12, 9.75);'''

assert old_fridge_internals in content, "old_fridge_internals not found"
content = content.replace(old_fridge_internals, new_fridge_internals)

# --------------------------------------------------------------------------
# 7. Update Interaction and Animation:
#    Unify Raycasting for Fridge, Chairs, and Sofas
# --------------------------------------------------------------------------
old_interaction = '''        function toggleFridge() {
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
        }'''

new_interaction = '''        function toggleFridge() {
            isFridgeOpen = !isFridgeOpen;
            showFridgeToast(isFridgeOpen ? '❄️ Frigorífico Midea MDRF705BIE70: Portas Abertas' : '❄️ Frigorífico Midea: Portas Fechadas');
        }

        function toggleFreezer() {
            isFreezerOpen = !isFreezerOpen;
            showFridgeToast(isFreezerOpen ? '🧊 Congelador Midea MDRF705BIE70: Gavetas Abertas' : '🧊 Congelador Midea: Gavetas Fechadas');
        }

        function toggleSofaChaise() {
            if (currentSofaModel === 'keen' && sofaKeenChaiseLid) {
                sofaKeenChaiseLid.userData.isOpen = !sofaKeenChaiseLid.userData.isOpen;
                sofaKeenChaiseLid.userData.targetRotZ = sofaKeenChaiseLid.userData.isOpen ? -0.65 : 0.0;
                showFridgeToast(sofaKeenChaiseLid.userData.isOpen ? '📦 Baú da Chaise-longue Keen Aberto (Arrumação)' : '📦 Baú da Chaise-longue Keen Fechado');
            } else if (currentSofaModel === 'craig' && sofaCraigChaiseLid) {
                sofaCraigChaiseLid.userData.isOpen = !sofaCraigChaiseLid.userData.isOpen;
                sofaCraigChaiseLid.userData.targetRotZ = sofaCraigChaiseLid.userData.isOpen ? -0.65 : 0.0;
                showFridgeToast(sofaCraigChaiseLid.userData.isOpen ? '📦 Baú da Chaise-longue Craig Aberto (Arrumação)' : '📦 Baú da Chaise-longue Craig Fechado');
            }
        }

        function toggleSofaBed() {
            if (currentSofaModel === 'keen' && sofaKeenSlidingSeats) {
                sofaKeenSlidingSeats.userData.isOpen = !sofaKeenSlidingSeats.userData.isOpen;
                sofaKeenSlidingSeats.userData.targetX = sofaKeenSlidingSeats.userData.isOpen ? -0.48 : 0.0;
                showFridgeToast(sofaKeenSlidingSeats.userData.isOpen ? '🛏️ Cama do Sofá Keen Estendida (Modo Cama)' : '🛏️ Sofá Keen Recolhido');
            } else if (currentSofaModel === 'craig' && sofaCraigSlidingSeats) {
                sofaCraigSlidingSeats.userData.isOpen = !sofaCraigSlidingSeats.userData.isOpen;
                sofaCraigSlidingSeats.userData.targetX = sofaCraigSlidingSeats.userData.isOpen ? -0.55 : 0.0;
                showFridgeToast(sofaCraigSlidingSeats.userData.isOpen ? '🛏️ Cama do Sofá Craig Estendida (Modo Cama)' : '🛏️ Sofá Craig Recolhido');
            }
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
                const allClickables = [...fridgeClickableObjects, ...chairClickableObjects, ...sofaClickableObjects];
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
                const allClickables = [...fridgeClickableObjects, ...chairClickableObjects, ...sofaClickableObjects];
                const hits = raycaster.intersectObjects(allClickables, true);
                container.style.cursor = hits.length > 0 ? 'pointer' : 'default';
            });
        }'''

assert old_interaction in content, "old_interaction not found"
content = content.replace(old_interaction, new_interaction)

# --------------------------------------------------------------------------
# 8. Update animate() loop to interpolate chair positions and sofa parts
# --------------------------------------------------------------------------
old_animate_fridge = '''            if (freezerDrawerTopGroup && freezerDrawerBottomGroup) {
                const targetZTop = isFreezerOpen ? 0.36 : 0.0;
                const targetZBottom = isFreezerOpen ? 0.30 : 0.0;
                freezerDrawerTopGroup.position.z = THREE.MathUtils.lerp(freezerDrawerTopGroup.position.z, targetZTop, 0.09);
                freezerDrawerBottomGroup.position.z = THREE.MathUtils.lerp(freezerDrawerBottomGroup.position.z, targetZBottom, 0.09);
            }'''

new_animate_fridge = '''            if (freezerDrawerTopGroup && freezerDrawerBottomGroup) {
                const targetZTop = isFreezerOpen ? 0.36 : 0.0;
                const targetZBottom = isFreezerOpen ? 0.30 : 0.0;
                freezerDrawerTopGroup.position.z = THREE.MathUtils.lerp(freezerDrawerTopGroup.position.z, targetZTop, 0.09);
                freezerDrawerBottomGroup.position.z = THREE.MathUtils.lerp(freezerDrawerBottomGroup.position.z, targetZBottom, 0.09);
            }

            // Animação suave (lerp) das 6 cadeiras de jantar Aura ao serem puxadas/arrumadas
            for (let i = 0; i < animatedChairs.length; i++) {
                const c = animatedChairs[i];
                c.position.z = THREE.MathUtils.lerp(c.position.z, c.userData.targetZ, 0.12);
            }

            // Animação suave (lerp) do baú da chaise-longue e cama do sofá Keen
            if (sofaKeenChaiseLid) {
                sofaKeenChaiseLid.rotation.z = THREE.MathUtils.lerp(sofaKeenChaiseLid.rotation.z, sofaKeenChaiseLid.userData.targetRotZ || 0, 0.10);
            }
            if (sofaKeenSlidingSeats) {
                sofaKeenSlidingSeats.position.x = THREE.MathUtils.lerp(sofaKeenSlidingSeats.position.x, sofaKeenSlidingSeats.userData.targetX || 0, 0.10);
            }

            // Animação suave (lerp) do baú da chaise-longue e cama do sofá Craig
            if (sofaCraigChaiseLid) {
                sofaCraigChaiseLid.rotation.z = THREE.MathUtils.lerp(sofaCraigChaiseLid.rotation.z, sofaCraigChaiseLid.userData.targetRotZ || 0, 0.10);
            }
            if (sofaCraigSlidingSeats) {
                sofaCraigSlidingSeats.position.x = THREE.MathUtils.lerp(sofaCraigSlidingSeats.position.x, sofaCraigSlidingSeats.userData.targetX || 0, 0.10);
            }'''

assert old_animate_fridge in content, "old_animate_fridge not found"
content = content.replace(old_animate_fridge, new_animate_fridge)

# Save updated index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Synchronize with Visualizador_3D_Casa.html
shutil.copyfile('index.html', 'Visualizador_3D_Casa.html')
print("Successfully applied all step 10 changes to index.html and Visualizador_3D_Casa.html!")
