with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Update ROOMS camera/target/label positions for suite, quarto_meio, quarto_direito
old_suite_room = '''                id: "suite",
                name: "Suite Principal",
                area: "14,06 m²",
                desc: "Quarto de casal com roupeiro embutido de 4 portas na parede Sul, vestíbulo privativo de entrada e casa de banho privativa.",
                tags: ["Quarto Casal", "Roupeiro Parede Sul", "WC Privativo"],
                cam: { x: 1.8, y: 3.8, z: 5.5 },
                target: { x: 1.8, y: 1.0, z: 1.9 },
                labelPos: { x: 1.8, y: 1.3, z: 1.9 }'''

# Let's find suite in ROOMS with regex or exact match
import re

suite_pattern = r'id:\s*"suite"[\s\S]*?labelPos:\s*\{\s*x:\s*[\d\.]+,\s*y:\s*[\d\.]+,\s*z:\s*[\d\.]+\s*\}'
new_suite_room = '''id: "suite",
                name: "Suite Principal",
                area: "14,06 m²",
                desc: "Quarto de casal com roupeiro embutido de 4 portas na parede Sul, vestíbulo privativo de entrada e casa de banho privativa. Dimensões estritas da planta (3.06m de largura).",
                tags: ["Quarto Casal (3.06m)", "Roupeiro Parede Sul", "WC Privativo"],
                cam: { x: 1.53, y: 3.8, z: 5.5 },
                target: { x: 1.53, y: 1.0, z: 1.9 },
                labelPos: { x: 1.53, y: 1.3, z: 1.9 }'''

quarto_meio_pattern = r'id:\s*"quarto_meio"[\s\S]*?labelPos:\s*\{\s*x:\s*[\d\.]+,\s*y:\s*[\d\.]+,\s*z:\s*[\d\.]+\s*\}'
new_quarto_meio_room = '''id: "quarto_meio",
                name: "Quarto 3 (Centro)",
                area: "11,95 m²",
                desc: "Quarto com roupeiro embutido na parede Sul e porta de batente no corredor. Dimensões estritas da planta (3.06m de largura). Teto falso com focos LED.",
                tags: ["11,95 m² (3.06m)", "Roupeiro Parede Sul", "Piso Carvalho"],
                cam: { x: 4.71, y: 3.8, z: 5.5 },
                target: { x: 4.71, y: 1.0, z: 1.9 },
                labelPos: { x: 4.71, y: 1.3, z: 1.9 }'''

quarto_direito_pattern = r'id:\s*"quarto_direito"[\s\S]*?labelPos:\s*\{\s*x:\s*[\d\.]+,\s*y:\s*[\d\.]+,\s*z:\s*[\d\.]+\s*\}'
new_quarto_direito_room = '''id: "quarto_direito",
                name: "Escritório / Quarto 2",
                area: "13,58 m²",
                desc: "Divisão ampla de 13,58m² (quarto 3.06m + nicho roupeiro a Sul) configurada como Escritório / Home Office, com secretária executiva e roupeiro embutido.",
                tags: ["13,58 m² (3.06m)", "Roupeiro Nicho Sul", "Porta Sul 0.86m"],
                cam: { x: 7.89, y: 3.8, z: 5.5 },
                target: { x: 7.89, y: 1.0, z: 1.9 },
                labelPos: { x: 7.89, y: 1.3, z: 1.9 }'''

text = re.sub(suite_pattern, new_suite_room, text, count=1)
text = re.sub(quarto_meio_pattern, new_quarto_meio_room, text, count=1)
text = re.sub(quarto_direito_pattern, new_quarto_direito_room, text, count=1)

# 2. Update Floor Planes
old_floors_pattern = r'// Hall de Entrada da habita[^\n]+\n\s*fixedArchitectureGroup\.add\(createFloorPlane\(4\.70[^\n]+\n\s*// Corredor Norte[^\n]+\n\s*fixedArchitectureGroup\.add\(createFloorPlane\(1\.75[^\n]+\n\s*// Corredor Nascente[^\n]+\n\s*fixedArchitectureGroup\.add\(createFloorPlane\(5\.29, 5\.25[^\n]+\n\s*// Passagem do Corredor[^\n]+\n\s*fixedArchitectureGroup\.add\(createFloorPlane\(5\.29, 7\.07[^\n]+\n\s*// Suite \(quarto\)[^\n]+\n\s*fixedArchitectureGroup\.add\(createFloorPlane\(0\.0, 0\.0, 3\.65[^\n]+\n\s*// Quarto do Meio[^\n]+\n\s*fixedArchitectureGroup\.add\(createFloorPlane\(3\.77, 0\.0, 6\.82[^\n]+\n\s*// Quarto 2 \(Nordeste / Direito\)[^\n]+\n\s*fixedArchitectureGroup\.add\(createFloorPlane\(6\.94, 0\.0, 9\.54[^\n]+\n'

new_floors = '''            // Hall de Entrada da habitação (estende-se rigorosamente até à parede Este X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(4.20, 7.20, 7.22, 9.43, matFloorWood, 0.001));
            // Corredor Norte (entre quartos e instalações sanitárias, estendendo-se até X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(1.75, 3.94, 7.22, 5.25, matFloorWood, 0.001));
            // Corredor Nascente (ligação rigorosa entre quartos e Hall de Entrada, alinhado à parede Este X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 5.25, 7.22, 7.07, matFloorWood, 0.001));
            // Passagem do Corredor para o Hall de Entrada (entre as duas pequenas paredes/pilares de transição)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 7.07, 7.22, 7.20, matFloorWood, 0.001));
            // Suite (quarto - 14,06 m² com proporções rigorosas da planta: 3.06m de largura interior de X=0.0 a 3.06)
            fixedArchitectureGroup.add(createFloorPlane(0.0, 0.0, 3.06, 3.94, matFloorWood, 0.001));
            // Quarto do Meio (11,95 m² - 3.06m de largura interior de X=3.18 a 6.24)
            fixedArchitectureGroup.add(createFloorPlane(3.18, 0.0, 6.24, 3.94, matFloorWood, 0.001));
            // Quarto 2 (Nordeste / Direito - 13,58 m²: quarto principal 3.06m de X=6.36 a 9.42 + nicho de roupeiro)
            fixedArchitectureGroup.add(createFloorPlane(6.36, 0.0, 9.42, 3.94, matFloorWood, 0.001));
            fixedArchitectureGroup.add(createFloorPlane(7.62, 3.94, 9.42, 4.54, matFloorWood, 0.001)); // nicho roupeiro Quarto 2
'''

sub_floors = re.sub(old_floors_pattern, new_floors, text, count=1)
if sub_floors != text:
    print('Floor planes replaced successfully!')
    text = sub_floors
else:
    print('WARNING: Floor planes pattern did not match!')

# 3. Update North Facade Windows
old_windows_pattern = r'// 3\. FACHADA NORTE \(JANELAS DOS 3 QUARTOS\)[\s\S]*?// Vidros e Caixilharias Norte[\s\S]*?for \(let \[x1, x2\] of \[\[0\.90, 2\.70\], \[4\.30, 6\.10\], \[7\.50, 9\.00\]\]\) \{[\s\S]*?fixedArchitectureGroup\.add\(createBox\(\(x1 \+ x2\) / 2 - 0\.025, 0\.90, -0\.18, \(x1 \+ x2\) / 2 \+ 0\.025, 2\.30, -0\.08, matFrames\)\);\s*\}'

new_windows = '''// 3. FACHADA NORTE (JANELAS DOS 3 QUARTOS - MÓDULOS DE 3.06M RIGOROSOS)
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(0.0, 0.0, -EXT_WT, 0.63, WALL_H, 0.0, matWallExterior));
            fixedArchitectureGroup.add(createBox(0.63, 0.0, -EXT_WT, 2.43, 0.90, 0.0, matWallExterior)); // Peitoril Janela Suite (centro X=1.53)
            fixedArchitectureGroup.add(createBox(0.63, 2.30, -EXT_WT, 2.43, WALL_H, 0.0, matWallExterior)); // Verga
            fixedArchitectureGroup.add(createBox(2.43, 0.0, -EXT_WT, 3.81, WALL_H, 0.0, matWallExterior)); // Parede sobre divisória 1 (X=3.06-3.18)
            fixedArchitectureGroup.add(createBox(3.81, 0.0, -EXT_WT, 5.61, 0.90, 0.0, matWallExterior)); // Peitoril Quarto Meio (centro X=4.71)
            fixedArchitectureGroup.add(createBox(3.81, 2.30, -EXT_WT, 5.61, WALL_H, 0.0, matWallExterior)); // Verga
            fixedArchitectureGroup.add(createBox(5.61, 0.0, -EXT_WT, 6.99, WALL_H, 0.0, matWallExterior)); // Parede sobre divisória 2 (X=6.24-6.36)
            fixedArchitectureGroup.add(createBox(6.99, 0.0, -EXT_WT, 8.79, 0.90, 0.0, matWallExterior)); // Peitoril Quarto 2 (centro X=7.89)
            fixedArchitectureGroup.add(createBox(6.99, 2.30, -EXT_WT, 8.79, WALL_H, 0.0, matWallExterior)); // Verga
            fixedArchitectureGroup.add(createBox(8.79, 0.0, -EXT_WT, 9.54, WALL_H, 0.0, matWallExterior));

            // Vidros e Caixilharias Norte (alinhados ao centro exato de cada quarto)
            for (let [x1, x2] of [[0.63, 2.43], [3.81, 5.61], [6.99, 8.79]]) {
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.15, x2, 2.30, -0.10, matGlass));
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x1 + 0.06, 2.30, -0.09, matFrames));
                fixedArchitectureGroup.add(createBox(x2 - 0.06, 0.90, -0.16, x2, 2.30, -0.09, matFrames));
                fixedArchitectureGroup.add(createBox(x1, 2.24, -0.16, x2, 2.30, -0.09, matFrames));
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x2, 0.96, -0.09, matFrames));
                fixedArchitectureGroup.add(createBox((x1 + x2) / 2 - 0.025, 0.90, -0.18, (x1 + x2) / 2 + 0.025, 2.30, -0.08, matFrames));
            }'''

sub_windows = re.sub(old_windows_pattern, new_windows, text, count=1)
if sub_windows != text:
    print('North windows replaced successfully!')
    text = sub_windows
else:
    print('WARNING: North windows pattern did not match!')

# 4. Update Bedroom Dividing Walls, Doors, and Wardrobes
old_div_pattern = r'// 6\. PAREDES INTERIORES & DIVIS[^\n]+\n\s*// ----------------------------------------------------\n\s*// Divis[^\n]+\(X=3\.65 a 3\.77[\s\S]*?fixedArchitectureGroup\.add\(createBox\(3\.65, 0\.0, 4\.95, 3\.65 \+ WT, WALL_H, 5\.25, matWallInterior\)\);'

new_div = '''// 6. PAREDES INTERIORES & DIVISÓRIAS DOS QUARTOS (CONFORME PLANTA: 3 MÓDULOS DE 3.06m)
            // ----------------------------------------------------
            // Divisória Suite / Quarto do Meio (X=3.06 a 3.18, Z=0.0 a 3.94)
            fixedArchitectureGroup.add(createBox(3.06, 0.0, 0.0, 3.18, WALL_H, 3.94, matWallInterior));
            // Divisória Quarto do Meio / Quarto 2 (X=6.24 a 6.36, Z=0.0 a 3.94)
            fixedArchitectureGroup.add(createBox(6.24, 0.0, 0.0, 6.36, WALL_H, 3.94, matWallInterior));

            // QUARTO DO MEIO (11,95 m²):
            // Vão livre da porta encostado à parede direita (X=5.26 a 6.24, largura de 0.98m - SEM folha de porta)
            fixedArchitectureGroup.add(createBox(5.26, DOOR_H, 3.94, 6.24, WALL_H, 3.94 + WT, matWallInterior)); // verga da porta
            // Pilar divisório entre roupeiro e porta (X=5.14 a 5.26)
            fixedArchitectureGroup.add(createBox(5.14, 0.0, 3.94, 5.26, WALL_H, 3.94 + WT, matWallInterior));
            // Roupeiro embutido encostado ao lado esquerdo (X=3.18 a 5.14, largura 1.96m, profundidade 0.60m)
            fixedArchitectureGroup.add(createBox(3.18, 0.0, 3.34, 5.14, WALL_H, 3.94, matWardrobe));

            // QUARTO 2 (NORDESTE - 13,58 m²):
            // Vão de entrada na parede Sul encostado à esquerda a partir do corredor (X=6.36 a 7.22, largura 0.86m - SEM folha de porta)
            fixedArchitectureGroup.add(createBox(6.36, DOOR_H, 3.94, 7.22, WALL_H, 3.94 + WT, matWallInterior)); // verga
            // Troço sólido a Este da porta até ao nicho (X=7.22 a 7.50)
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 3.94, 7.50, WALL_H, 3.94 + WT, matWallInterior));
            // Nicho do roupeiro embutido a Sul (junto à caixa de elevador)
            fixedArchitectureGroup.add(createBox(7.50, 0.0, 4.54, 9.54, WALL_H, 4.54 + EXT_WT, matWallExterior)); // fundo do nicho
            fixedArchitectureGroup.add(createBox(7.50, 0.0, 3.94, 7.62, WALL_H, 4.54, matWallInterior)); // lateral do nicho
            // Roupeiro embutido do Quarto 2 (X=7.62 a 9.40, profundidade Z=3.96 a 4.52)
            fixedArchitectureGroup.add(createBox(7.62, 0.0, 3.96, 9.40, WALL_H, 4.52, matWardrobe));

            // SUITE PRINCIPAL (14,06 m²):
            // Roupeiro embutido de 4 portas encostado ao LADO ESQUERDO da suite (X=0.0 a 2.00m, Z=3.34 a 3.94m, altura 2.60m)
            fixedArchitectureGroup.add(createBox(0.0, 0.0, 3.34, 2.00, WALL_H, 3.94, matWardrobe));
            // Verga superior da passagem aberta para o vestíbulo (X=2.00 a 3.06m)
            fixedArchitectureGroup.add(createBox(2.00, DOOR_H, 3.94, 3.06, WALL_H, 3.94 + WT, matWallInterior));
            // Parede Este do vestíbulo da suite com VÃO LIVRE da porta da Suite (X=3.06 a 3.18, Z=3.94 a 5.25 - SEM folha de porta)
            fixedArchitectureGroup.add(createBox(3.06, 0.0, 3.94, 3.18, WALL_H, 4.10, matWallInterior));
            fixedArchitectureGroup.add(createBox(3.06, DOOR_H, 3.94, 3.18, WALL_H, 4.95, matWallInterior)); // verga da porta
            fixedArchitectureGroup.add(createBox(3.06, 0.0, 4.95, 3.18, WALL_H, 5.25, matWallInterior));'''

sub_div = re.sub(old_div_pattern, new_div, text, count=1)
if sub_div != text:
    print('Dividing walls replaced successfully!')
    text = sub_div
else:
    print('WARNING: Dividing walls pattern did not match!')

# 5. Update Kitchen Walls, Structural Corner Pillar, and Oven Cabinet (virado para a esquerda)
old_kitchen_pattern = r'// 9\. PAREDE DIVIS[^\n]+\n\s*// ----------------------------------------------------\n\s*fixedArchitectureGroup\.add\(createBox\(4\.70, 0\.0, 9\.43, 4\.82[\s\S]*?fixedArchitectureGroup\.add\(createBox\(6\.90, 0\.93, 12\.37, 6\.94, 1\.25, 12\.43, matInox\)\);'

new_kitchen = '''// 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL & ENTRADA PRINCIPAL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.20, 0.0, 9.43, 4.32, WALL_H, 14.43, matWallInterior)); // divisória principal sala/cozinha

            // Porta da cozinha encostada à esquerda (vão livre de 75 cm, de X=4.32m até X=5.07m)
            fixedArchitectureGroup.add(createBox(4.32, DOOR_H, 9.43 - WT, 5.07, WALL_H, 9.43, matWallInterior)); // verga superior da porta

            // A. PAREDE DE ENCOSTO DA TRASEIRA DO FRIGORÍFICO (EXATAMENTE 95 CM: de X=5.07m a X=6.02m):
            fixedArchitectureGroup.add(createBox(5.07, 0.0, 9.43 - WT, 6.02, WALL_H, 9.43, matWallInterior));

            // B. PAREDE LATERAL DE ENCOSTO DO FRIGORÍFICO (EXATAMENTE 61 CM: de Z=9.43m a Z=10.04m a X=5.94 a 6.02m):
            fixedArchitectureGroup.add(createBox(5.94, 0.0, 9.43, 6.02, WALL_H, 10.04, matWallInterior));

            // C. PAREDE NORTE RECUADA 5.5 CM ATRÁS DO MÓVEL DO FORNO (Z=9.485m, de X=6.02m a X=6.62m):
            fixedArchitectureGroup.add(createBox(6.02, 0.0, 9.485 - WT, 6.62, WALL_H, 9.485, matWallInterior));
            // Retorno de 5.5 cm que liga a parede do frigorífico à parede recuada dos fornos:
            fixedArchitectureGroup.add(createBox(6.02 - 0.08, 0.0, 9.43 - WT, 6.02, WALL_H, 9.485, matWallInterior));

            // D. PILAR ESTRUTURAL DO CANTO DA COZINHA (CORREÇÃO ESTRITA: É UM PILAR NA REALIDADE, A ÁREA QUADRADA DO CANTO):
            // Pilar sólido de betão de 60x60 cm a X=6.62 a 7.22m, Z=9.485 a 10.085m, altura completa até ao teto (WALL_H=2.60m)
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 9.485, 7.22, WALL_H, 10.085, matWallInterior));

            // E. PAREDE ESTE DA COZINHA E LAVANDARIA (X=7.22 a 7.34m, de Z=9.485 a 14.43m):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.485, 7.34, WALL_H, 14.43, matWallInterior));

            // F. PAREDE ESTE DO HALL DE ENTRADA E PORTA DE ENTRADA PRINCIPAL DA HABITAÇÃO:
            // Alinhada no mesmo eixo horizontal da parede mais à direita da cozinha (X=7.22m):
            // Troço sólido a Norte da porta (Z=7.20 a 7.55m):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 7.20, 7.34, WALL_H, 7.55, matWallInterior));
            // Vão da Porta de Entrada Principal (largura 90 cm: Z=7.55 a 8.45m):
            fixedArchitectureGroup.add(createBox(7.22, DOOR_H, 7.55, 7.34, WALL_H, 8.45, matWallInterior)); // verga superior
            // Aro da porta blindada:
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 7.55, 7.30, DOOR_H, 7.59, matFrames));
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 8.41, 7.30, DOOR_H, 8.45, matFrames));
            fixedArchitectureGroup.add(createBox(7.22, DOOR_H - 0.04, 7.55, 7.30, DOOR_H, 8.45, matFrames));
            // Folha da porta de entrada de alta segurança:
            fixedArchitectureGroup.add(createBox(7.24, 0.02, 7.59, 7.29, DOOR_H - 0.01, 8.41, matDoor));
            // Puxador vertical em inox escovado:
            fixedArchitectureGroup.add(createBox(7.21, 0.95, 8.28, 7.24, 1.15, 8.32, matInox));
            // Troço sólido a Sul da porta até à cozinha (Z=8.45 a 9.485m):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 8.45, 7.34, WALL_H, 9.485, matWallInterior));

            // ----------------------------------------------------
            // 10. COZINHA EQUIPADA FIXA (FOTOGRAFIAS COZINHA_1 E COZINHA_2)
            // ----------------------------------------------------
            // Coluna alta de despenseiro e fornos embutidos (CORREÇÃO ESTRITA):
            // "O móvel do forno e microondas está mais à esquerda do pilar e virado para a esquerda (virado a Oeste)"
            // Ocupa X=6.02 a 6.62m, Z=9.485 a 10.085m, Y=0 a 2.30m (com a frente a X=6.02 virada para o interior / frigorífico):
            fixedArchitectureGroup.add(createBox(6.02, 0.0, 9.485, 6.62, 2.30, 10.085, matKitchenCabinets));

            // Forno e Micro-ondas embutidos na face Oeste da coluna (virados para a esquerda):
            // Vidro escuro do Forno embutido (Y=0.88 a 1.45m, Z=9.515 a 10.055m):
            fixedArchitectureGroup.add(createBox(6.012, 0.88, 9.515, 6.02, 1.45, 10.055, matFrames));
            fixedArchitectureGroup.add(createBox(5.98, 1.42, 9.595, 6.012, 1.44, 9.975, matInox)); // Puxador forno em inox
            // Vidro do Micro-ondas de encastrar (Y=1.50 a 1.88m, Z=9.515 a 10.055m):
            fixedArchitectureGroup.add(createBox(6.012, 1.50, 9.515, 6.02, 1.88, 10.055, matFrames));
            fixedArchitectureGroup.add(createBox(5.98, 1.82, 9.595, 6.012, 1.86, 9.975, matInox)); // Painel display / comando

            // Bancada inferior corrida na parede Este (X=6.62 a 7.22, Z=10.085 a 14.30)
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 10.085, 7.22, 0.88, 14.30, matKitchenCabinets));
            // Bancada de trabalho em compósito de quartzo claro
            fixedArchitectureGroup.add(createBox(6.60, 0.88, 10.085, 7.22, 0.92, 14.30, matKitchenCounter));
            // Placa de indução encastrada na bancada
            fixedArchitectureGroup.add(createBox(6.68, 0.92, 10.80, 7.16, 0.925, 11.40, matFrames));
            // Painel entre bancadas (Backsplash em tom areia/bege quente - idêntico a cozinha_1.jpeg)
            fixedArchitectureGroup.add(createBox(7.18, 0.92, 10.085, 7.22, 1.50, 14.30, matKitchenBacksplash));
            // Armários superiores suspensos em lacado branco
            fixedArchitectureGroup.add(createBox(6.87, 1.50, 10.085, 7.22, 2.30, 14.30, matKitchenCabinets));
            // Lava-louça em inox encastrado com torneira monocomando cromada
            fixedArchitectureGroup.add(createBox(6.70, 0.92, 12.10, 7.15, 0.93, 12.70, matInox));
            fixedArchitectureGroup.add(createBox(6.90, 0.93, 12.37, 6.94, 1.25, 12.43, matInox));'''

sub_kitchen = re.sub(old_kitchen_pattern, new_kitchen, text, count=1)
if sub_kitchen != text:
    print('Kitchen structure replaced successfully!')
    text = sub_kitchen
else:
    print('WARNING: Kitchen structure pattern did not match!')

# 6. Update Bedroom Loose Furniture (Quarto do Meio bed & Quarto 2 Desk)
old_furniture_pattern = r'// 3\. QUARTO DO MEIO: CAMA ENCOSTADA AO LADO ESQUERDO[\s\S]*?// Candeeiro de p[^\n]+\n\s*looseFurnitureGroup\.add\(createBox\(7\.05, 0\.0, 0\.40, 7\.25, 1\.80, 0\.60, matInox\)\);'

new_furniture = '''// 3. QUARTO DO MEIO: CAMA ENCOSTADA AO LADO ESQUERDO (X=3.18 a 6.24m)
            // ----------------------------------------------------
            looseFurnitureGroup.add(createBox(3.20, 0.0, 0.90, 3.30, 1.05, 2.50, matFurnitureFabric)); // cabeceira
            looseFurnitureGroup.add(createBox(3.30, 0.0, 1.00, 5.00, 0.52, 2.40, matBedLinen)); // colchão / estrutura cama
            looseFurnitureGroup.add(createBox(3.20, 0.0, 0.35, 3.65, 0.45, 0.85, matFloorWood)); // mesa de cabeceira

            // ----------------------------------------------------
            // 4. ESCRITÓRIO SIMPLIFICADO COM SECRETÁRIA ENCOSTADA À PAREDE ESQUERDA (X=6.36 a 9.42m)
            // ----------------------------------------------------
            // Secretária moderna minimalista encostada à parede esquerda (X=6.38 a 7.27m, Z=1.15 a 2.75m)
            looseFurnitureGroup.add(createBox(6.38, 0.74, 1.15, 7.27, 0.77, 2.75, matFloorWood)); // Tampo em carvalho
            // Estrutura metálica minimalista preta
            looseFurnitureGroup.add(createBox(6.40, 0.0, 1.17, 7.25, 0.74, 1.22, matFrames));
            looseFurnitureGroup.add(createBox(6.40, 0.0, 2.68, 7.25, 0.74, 2.73, matFrames));
            // Monitor Ultrawide minimalista sobre a secretária
            looseFurnitureGroup.add(createBox(6.70, 0.77, 1.65, 6.75, 1.25, 2.25, matFrames));
            looseFurnitureGroup.add(createBox(6.68, 0.77, 1.90, 6.78, 0.90, 2.00, matInox));

            // =========================================================================
            // 5. FRIGORÍFICO AMERICANO FRENCH DOOR MIDEA MDRF705BIE70 (INTERATIVO)
            // =========================================================================
            // Posicionado na parede de 95 cm à esquerda da coluna de fornos (X=5.07 a 6.02m)
            // Portas viradas a Sul para a varanda (eixo +Z). Dimensões oficiais: 83.3 cm Largura, 60 cm Profundidade, 191 cm Altura
            buildMideaFrenchDoorRefrigerator();
            looseFurnitureGroup.add(createBox(6.85, 0.77, 1.75, 7.05, 0.78, 2.15, matFurnitureFabric)); // teclado e rato
            // Cadeira de escritório ergonómica virada para a secretária (olhando para Oeste)
            looseFurnitureGroup.add(createBox(7.45, 0.44, 1.75, 7.85, 0.50, 2.15, matFurnitureFabric));
            looseFurnitureGroup.add(createBox(7.80, 0.50, 1.75, 7.85, 1.05, 2.15, matFurnitureFabric));
            looseFurnitureGroup.add(createBox(7.40, 0.0, 1.70, 7.90, 0.44, 2.20, matInox));

            // Candeeiro de pé elegante e moderno no canto
            looseFurnitureGroup.add(createBox(6.47, 0.0, 0.40, 6.67, 1.80, 0.60, matInox));'''

sub_furn = re.sub(old_furniture_pattern, new_furniture, text, count=1)
if sub_furn != text:
    print('Bedroom furniture replaced successfully!')
    text = sub_furn
else:
    print('WARNING: Bedroom furniture pattern did not match!')

# 7. Update Fridge dimensions in buildMideaFrenchDoorRefrigerator
old_fridge_coords = r'const X1 = 5\.688, X2 = 6\.521; // Largura rigorosa Midea: 83\.3 cm'
new_fridge_coords = 'const X1 = 5.138, X2 = 5.971; // Largura rigorosa Midea: 83.3 cm (centrado na parede de 95 cm: X=5.07 a 6.02m)'

sub_fridge = re.sub(old_fridge_coords, new_fridge_coords, text, count=1)
if sub_fridge != text:
    print('Fridge coordinates replaced successfully!')
    text = sub_fridge
else:
    print('WARNING: Fridge coordinates pattern did not match!')

# 8. Update Spotlights in ceiling
old_spots = r'\[1\.8, 2\.5, 1\.9\], \[0\.9, 2\.5, 5\.4\], \[5\.3, 2\.5, 1\.9\],\s*\[8\.2, 2\.5, 1\.9\]'
new_spots = '[1.53, 2.5, 1.9], [0.9, 2.5, 5.4], [4.71, 2.5, 1.9],\n            [7.89, 2.5, 1.9]'

sub_spots = re.sub(old_spots, new_spots, text, count=1)
if sub_spots != text:
    print('Ceiling spots replaced successfully!')
    text = sub_spots
else:
    print('WARNING: Ceiling spots pattern did not match!')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)

with open('Visualizador_3D_Casa.html', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated both index.html and Visualizador_3D_Casa.html!')
