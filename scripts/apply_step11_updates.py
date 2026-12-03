import sys
import shutil

sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# --------------------------------------------------------------------------
# 1. Update UI: Add sofa animation buttons under "Modelo de Sofá"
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
                    <div class="btn-group" style="margin-top: 8px;">
                        <button class="btn" id="btn-sofa-chaise" onclick="toggleSofaChaise()">📦 Baú Chaise</button>
                        <button class="btn" id="btn-sofa-bed" onclick="toggleSofaBed()">🛏️ Abrir Cama</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Clica diretamente no sofá no 3D: na chaise para o baú, ou nos assentos para a cama.
                    </div>
                </div>'''

assert old_sofa_ui in content, "old_sofa_ui not found"
content = content.replace(old_sofa_ui, new_sofa_ui)

# --------------------------------------------------------------------------
# 2. Kitchen Wall & Door:
#    Door encostada à esquerda (sem batente de 58.7 cm)
#    Vão livre desde X=4.82 até X=6.307 (verga superior)
#    Parede do frigorífico de X=6.307 a 7.22 (91.3 cm)
# --------------------------------------------------------------------------
old_kitchen_wall = '''            // ----------------------------------------------------
            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal
            // Parede de encosto do Frigorífico: exatamente 8 cm mais larga que o frigorífico Midea (83.3 + 8 = 91.3 cm de X=6.307 a 7.22m)
            // A porta da cozinha ajusta-se a esta dimensão mantendo a área e dimensão total da cozinha inalterada:
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 9.43 - WT, 5.407, WALL_H, 9.43, matWallInterior)); // batente poente (58.7 cm)
            fixedArchitectureGroup.add(createBox(5.407, DOOR_H, 9.43 - WT, 6.307, WALL_H, 9.43, matWallInterior)); // verga da porta da cozinha (vão livre standard 90 cm)
            fixedArchitectureGroup.add(createBox(6.307, 0.0, 9.43 - WT, 7.22, WALL_H, 9.43, matWallInterior)); // parede de encosto do frigorífico (91.3 cm)
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43, matWallInterior)); // divisória lavandaria'''

new_kitchen_wall = '''            // ----------------------------------------------------
            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal
            // Porta da cozinha encostada à esquerda (vão livre amplo a partir de X=4.82m sem batente intermédio)
            // Verga superior da porta desde a divisória poente X=4.82 até à parede do frigorífico em X=6.307m
            fixedArchitectureGroup.add(createBox(4.82, DOOR_H, 9.43 - WT, 6.307, WALL_H, 9.43, matWallInterior)); // verga superior da porta (vão livre encostado à esquerda de 1.487m)
            // Parede sólida de encosto com o tamanho suficiente para o frigorífico caber (91.3 cm, de X=6.307 a 7.22m, folga de 4 cm de cada lado)
            fixedArchitectureGroup.add(createBox(6.307, 0.0, 9.43 - WT, 7.22, WALL_H, 9.43, matWallInterior)); // parede de encosto do frigorífico
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43, matWallInterior)); // divisória lavandaria'''

assert old_kitchen_wall in content, "old_kitchen_wall not found"
content = content.replace(old_kitchen_wall, new_kitchen_wall)

# --------------------------------------------------------------------------
# 3. Update Sofa Construction and ensure ALL parts are clickable & tagged
# --------------------------------------------------------------------------
old_sofas = '''            // ========================================================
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

new_sofas = '''            // ========================================================
            // OPÇÃO 1: SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN (273 x 160 x 98 cm)
            // Com animação interativa do Baú de Arrumação e Extensão da Cama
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

            // Pés estruturais do sofá Keen
            sofaKeenGroup.add(createBox(3.62, 0.0, 10.97, 3.72, 0.03, 11.07, matSofaFeet));
            sofaKeenGroup.add(createBox(3.10, 0.0, 11.12, 3.20, 0.03, 11.22, matSofaFeet));
            sofaKeenGroup.add(createBox(3.10, 0.0, 11.88, 3.20, 0.03, 11.98, matSofaFeet));
            sofaKeenGroup.add(createBox(3.62, 0.0, 13.56, 3.72, 0.03, 13.66, matSofaFeet));
            sofaKeenGroup.add(createBox(4.55, 0.0, 10.97, 4.65, 0.03, 11.07, matSofaFeet));
            sofaKeenGroup.add(createBox(4.55, 0.0, 13.56, 4.65, 0.03, 13.66, matSofaFeet));

            // Apoios de Braço Keen (Norte=Chaise, Sul=Cama)
            sofaKeenGroup.add(regKeenChaise(createBox(3.60, 0.03, 10.95, 4.68, 0.60, 11.10, matSofaGreen)));
            sofaKeenGroup.add(regKeenBed(createBox(3.60, 0.03, 13.53, 4.68, 0.60, 13.68, matSofaGreen)));

            // Encosto principal traseiro encostado à parede Este
            sofaKeenGroup.add(regKeenChaise(createBox(4.44, 0.03, 11.10, 4.68, 0.70, 12.00, matSofaGreen)));
            sofaKeenGroup.add(regKeenBed(createBox(4.44, 0.03, 12.00, 4.68, 0.70, 13.53, matSofaGreen)));

            // Módulo Chaise-longue Keen: Base Oca com Baú de Arrumação (Z=11.10 a 12.00m)
            sofaKeenGroup.add(regKeenChaise(createBox(3.08, 0.03, 11.10, 4.44, 0.06, 12.00, matSofaGreen))); // fundo interior
            sofaKeenGroup.add(regKeenChaise(createBox(3.08, 0.06, 11.10, 3.12, 0.36, 12.00, matSofaGreen))); // lateral frente
            sofaKeenGroup.add(regKeenChaise(createBox(4.40, 0.06, 11.10, 4.44, 0.36, 12.00, matSofaGreen))); // lateral trás
            sofaKeenGroup.add(regKeenChaise(createBox(3.12, 0.06, 11.10, 4.40, 0.36, 11.14, matSofaGreen))); // lateral norte
            sofaKeenGroup.add(regKeenChaise(createBox(3.12, 0.06, 11.96, 4.40, 0.36, 12.00, matSofaGreen))); // lateral sul
            // Arrumação interior no baú: edredão dobrado e almofadas
            sofaKeenGroup.add(regKeenChaise(createBox(3.18, 0.06, 11.18, 4.34, 0.26, 11.92, matBedLinen)));
            sofaKeenGroup.add(regKeenChaise(createBox(3.28, 0.26, 11.24, 3.88, 0.33, 11.86, matBedLinen)));

            // Tampa rebatível da Chaise-longue Keen (Pivot no eixo posterior X=4.42, Y=0.36, Z=11.55)
            sofaKeenChaiseLid.position.set(4.42, 0.36, 11.55);
            sofaKeenChaiseLid.userData = { type: 'sofa-chaise', isOpen: false, targetRotZ: 0.0 };
            sofaKeenGroup.add(sofaKeenChaiseLid);

            // Almofadas da tampa rebatível da chaise (coordenadas locais relativas ao pivot)
            const keenChaiseCushion = createBox(-1.34, 0.0, -0.45, 0.02, 0.11, 0.45, matSofaGreen);
            keenChaiseCushion.userData = { type: 'sofa-chaise' };
            sofaKeenChaiseLid.add(keenChaiseCushion);
            sofaClickableObjects.push(keenChaiseCushion);

            const keenChaiseTab = createBox(-1.36, 0.02, -0.05, -1.34, 0.05, 0.05, matSofaFeet);
            keenChaiseTab.userData = { type: 'sofa-chaise' };
            sofaKeenChaiseLid.add(keenChaiseTab);
            sofaClickableObjects.push(keenChaiseTab);

            const keenChaiseLumbar = createBox(-0.24, 0.11, -0.43, 0.02, 0.41, 0.43, matSofaCushion);
            keenChaiseLumbar.userData = { type: 'sofa-chaise' };
            sofaKeenChaiseLid.add(keenChaiseLumbar);
            sofaClickableObjects.push(keenChaiseLumbar);

            sofaKeenGroup.add(regKeenChaise(createBox(4.40, 0.68, 11.11, 4.67, 0.98, 11.99, matSofaCushion))); // encosto fixo topo

            // Base estrutural fixa sob os 2 assentos normais Keen
            sofaKeenGroup.add(regKeenBed(createBox(3.64, 0.03, 12.00, 4.44, 0.34, 13.53, matSofaGreen)));
            // Colchão de extensão de cama suplementar fixo (revelado quando os assentos deslizam para a frente)
            sofaKeenGroup.add(regKeenBed(createBox(3.64, 0.22, 12.02, 4.40, 0.46, 13.51, matBedLinen)));
            // Almofadas de encosto fixas
            sofaKeenGroup.add(regKeenBed(createBox(4.18, 0.47, 12.02, 4.44, 0.77, 12.74, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.40, 0.68, 12.01, 4.67, 0.98, 12.75, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.18, 0.47, 12.78, 4.44, 0.77, 13.51, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.40, 0.68, 12.77, 4.67, 0.98, 13.52, matSofaCushion)));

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
            addKeenSlidingMesh(createBox(3.58, 0.04, 12.02, 4.42, 0.36, 13.51, matSofaGreen));
            addKeenSlidingMesh(createBox(3.60, 0.36, 12.00, 4.44, 0.47, 12.76, matSofaGreen)); // assento central
            addKeenSlidingMesh(createBox(3.60, 0.36, 12.76, 4.44, 0.47, 13.53, matSofaGreen)); // assento sul
            addKeenSlidingMesh(createBox(3.55, 0.20, 12.65, 3.58, 0.24, 12.85, matSofaFeet)); // fita de puxar


            // ========================================================
            // OPÇÃO 2: SOFÁ EM U 4 LUGARES CRAIG COM PUFE E CAMA (333 x 209 x 93 cm)
            // Com animação interativa do Baú de Arrumação e Extensão da Cama
            // ========================================================
            function regCraigChaise(m) {
                m.userData = { type: 'sofa-chaise' };
                sofaClickableObjects.push(m);
                return m;
            }
            function regCraigBed(m) {
                m.userData = { type: 'sofa-bed' };
                sofaClickableObjects.push(m);
                return m;
            }

            sofaCraigGroup.add(createBox(2.62, 0.0, 10.40, 2.70, 0.12, 10.48, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(2.62, 0.0, 11.27, 2.70, 0.12, 11.35, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.80, 0.0, 11.95, 3.88, 0.12, 12.03, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 12.75, 3.18, 0.12, 12.83, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 13.60, 3.18, 0.12, 13.68, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 10.40, 4.63, 0.12, 10.48, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 13.60, 4.63, 0.12, 13.68, matSofaCraigLegs));

            // Apoio de Braço Norte e Sul
            sofaCraigGroup.add(regCraigChaise(createBox(3.79, 0.12, 10.37, 4.68, 0.66, 10.52, matSofaCraig)));
            sofaCraigGroup.add(regCraigBed(createBox(3.79, 0.12, 13.55, 4.68, 0.66, 13.70, matSofaCraig)));
            sofaCraigGroup.add(regCraigBed(createBox(4.46, 0.12, 10.52, 4.68, 0.68, 13.55, matSofaCraig)));

            // A. LADO NORTE: CHAISE LONGUE CRAIG COM BAÚ DE ARRUMAÇÃO
            sofaCraigGroup.add(regCraigChaise(createBox(2.59, 0.12, 10.52, 4.46, 0.15, 11.37, matSofaCraig))); // fundo do baú
            sofaCraigGroup.add(regCraigChaise(createBox(2.59, 0.15, 10.52, 2.63, 0.38, 11.37, matSofaCraig))); // frente
            sofaCraigGroup.add(regCraigChaise(createBox(4.42, 0.15, 10.52, 4.46, 0.38, 11.37, matSofaCraig))); // trás
            sofaCraigGroup.add(regCraigChaise(createBox(2.63, 0.15, 10.52, 4.42, 0.38, 10.56, matSofaCraig))); // norte
            sofaCraigGroup.add(regCraigChaise(createBox(2.63, 0.15, 11.33, 4.42, 0.38, 11.37, matSofaCraig))); // sul
            // Lençóis e almofadas no baú Craig
            sofaCraigGroup.add(regCraigChaise(createBox(2.68, 0.15, 10.60, 4.34, 0.32, 11.30, matBedLinen)));

            // Tampa móvel da Chaise-longue Craig (Pivot em X=4.44, Y=0.38, Z=10.95)
            sofaCraigChaiseLid.position.set(4.44, 0.38, 10.95);
            sofaCraigChaiseLid.userData = { type: 'sofa-chaise', isOpen: false, targetRotZ: 0.0 };
            sofaCraigGroup.add(sofaCraigChaiseLid);

            const craigChaiseCushion = createBox(2.59 - 4.44, 0.0, 10.52 - 10.95, 4.46 - 4.44, 0.505 - 0.38, 11.37 - 10.95, matSofaCraig);
            craigChaiseCushion.userData = { type: 'sofa-chaise' };
            sofaCraigChaiseLid.add(craigChaiseCushion);
            sofaClickableObjects.push(craigChaiseCushion);

            const craigChaiseBack = createBox(4.20 - 4.44, 0.505 - 0.38, 10.54 - 10.95, 4.46 - 4.44, 0.93 - 0.38, 11.35 - 10.95, matSofaCraigCushion);
            craigChaiseBack.userData = { type: 'sofa-chaise' };
            sofaCraigChaiseLid.add(craigChaiseBack);
            sofaClickableObjects.push(craigChaiseBack);

            // B. MÓDULO CENTRAL: 2 LUGARES RETOS CRAIG COM CAMA DESLIZANTE
            sofaCraigGroup.add(regCraigBed(createBox(3.83, 0.12, 11.37, 4.46, 0.36, 12.70, matSofaCraig))); // base fixa
            sofaCraigGroup.add(regCraigBed(createBox(3.81, 0.22, 11.41, 4.42, 0.49, 12.66, matBedLinen))); // extensão cama fixa
            sofaCraigGroup.add(regCraigBed(createBox(4.20, 0.505, 11.39, 4.46, 0.93, 12.02, matSofaCraigCushion)));
            sofaCraigGroup.add(regCraigBed(createBox(4.20, 0.505, 12.04, 4.46, 0.93, 12.68, matSofaCraigCushion)));

            // Assento central deslizante (Modo Cama)
            sofaCraigSlidingSeats.position.set(0, 0, 0);
            sofaCraigSlidingSeats.userData = { type: 'sofa-bed', isOpen: false, targetX: 0.0 };
            sofaCraigGroup.add(sofaCraigSlidingSeats);

            const craigBedFront = createBox(3.77, 0.12, 11.39, 3.83, 0.38, 12.68, matSofaCraig);
            craigBedFront.userData = { type: 'sofa-bed' };
            sofaCraigSlidingSeats.add(craigBedFront);
            sofaClickableObjects.push(craigBedFront);

            const craigBedCushion = createBox(3.79, 0.38, 11.37, 4.46, 0.505, 12.70, matSofaCraig);
            craigBedCushion.userData = { type: 'sofa-bed' };
            sofaCraigSlidingSeats.add(craigBedCushion);
            sofaClickableObjects.push(craigBedCushion);

            // C. LADO SUL: PUFE / CHAISE INTEGRADA
            sofaCraigGroup.add(regCraigBed(createBox(3.08, 0.12, 12.70, 4.46, 0.38, 13.55, matSofaCraig)));
            sofaCraigGroup.add(regCraigBed(createBox(3.08, 0.38, 12.70, 4.46, 0.505, 13.55, matSofaCraig)));
            sofaCraigGroup.add(regCraigBed(createBox(4.20, 0.505, 12.72, 4.46, 0.93, 13.53, matSofaCraigCushion)));'''

assert old_sofas in content, "old_sofas not found"
content = content.replace(old_sofas, new_sofas)

# --------------------------------------------------------------------------
# 4. Fix sofa model variables & update switchSofaModel
# --------------------------------------------------------------------------
old_switch = '''        // Alternar entre o Sofá KEEN e o Sofá CRAIG
        let activeSofaModel = 'keen';
        function switchSofaModel(model) {
            activeSofaModel = model;
            const isKeen = model === 'keen';
            const btnKeen = document.getElementById('btn-sofa-keen');
            const btnCraig = document.getElementById('btn-sofa-craig');
            if (btnKeen) btnKeen.classList.toggle('active', isKeen);
            if (btnCraig) btnCraig.classList.toggle('active', !isKeen);
            
            if (sofaKeenGroup) sofaKeenGroup.visible = isKeen;
            if (sofaCraigGroup) sofaCraigGroup.visible = !isKeen;
        }'''

new_switch = '''        // Alternar entre o Sofá KEEN e o Sofá CRAIG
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
            const isKeen = (activeSofaModel === 'keen');
            const isChaiseOpen = isKeen ? !!sofaKeenChaiseLid?.userData?.isOpen : !!sofaCraigChaiseLid?.userData?.isOpen;
            const isBedOpen = isKeen ? !!sofaKeenSlidingSeats?.userData?.isOpen : !!sofaCraigSlidingSeats?.userData?.isOpen;
            const btnChaise = document.getElementById('btn-sofa-chaise');
            const btnBed = document.getElementById('btn-sofa-bed');
            if (btnChaise) btnChaise.classList.toggle('active', isChaiseOpen);
            if (btnBed) btnBed.classList.toggle('active', isBedOpen);
        }'''

assert old_switch in content, "old_switch not found"
content = content.replace(old_switch, new_switch)

# --------------------------------------------------------------------------
# 5. Fix toggleSofaChaise & toggleSofaBed logic and raycast interaction
# --------------------------------------------------------------------------
old_toggle_funcs = '''        function toggleSofaChaise() {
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
        }'''

new_toggle_funcs = '''        function toggleSofaChaise() {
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

assert old_toggle_funcs in content, "old_toggle_funcs not found"
content = content.replace(old_toggle_funcs, new_toggle_funcs)

# Save updated index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Synchronize with Visualizador_3D_Casa.html
shutil.copyfile('index.html', 'Visualizador_3D_Casa.html')
print("Successfully applied step 11 fixes to index.html and Visualizador_3D_Casa.html!")
