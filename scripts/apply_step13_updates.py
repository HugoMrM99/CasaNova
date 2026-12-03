import sys
import shutil

sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# ==============================================================================
# 1. UPDATE FLOORS IN buildFixedArchitecture()
#    - Entrance Hall floor extends to X=7.22 (meeting the East entrance wall)
#    - Corridor East floor extends to X=7.22
#    - Corridor Transition floor extends to X=7.22
#    - Corridor North floor extends to X=7.22
# ==============================================================================
old_floors = '''            // Hall de Entrada da habitação
            fixedArchitectureGroup.add(createFloorPlane(4.70, 7.20, 6.80, 9.43, matFloorWood, 0.001));
            // Corredor Norte (entre quartos e instalações sanitárias)
            fixedArchitectureGroup.add(createFloorPlane(1.75, 3.85, 6.94, 5.25, matFloorWood, 0.001));
            // Corredor Nascente (ligação rigorosa entre quartos e Hall de Entrada, a nascente da IS02)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 5.25, 6.25, 7.07, matFloorWood, 0.001));
            // Passagem do Corredor para o Hall de Entrada (entre as duas pequenas paredes/pilares)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 7.07, 6.18, 7.20, matFloorWood, 0.001));'''

new_floors = '''            // Hall de Entrada da habitação (estende-se rigorosamente até à parede Este X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(4.70, 7.20, 7.22, 9.43, matFloorWood, 0.001));
            // Corredor Norte (entre quartos e instalações sanitárias, estendendo-se até X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(1.75, 3.85, 7.22, 5.25, matFloorWood, 0.001));
            // Corredor Nascente (ligação rigorosa entre quartos e Hall de Entrada, alinhado à parede Este X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 5.25, 7.22, 7.07, matFloorWood, 0.001));
            // Passagem do Corredor para o Hall de Entrada (entre as duas pequenas paredes/pilares de transição)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 7.07, 7.22, 7.20, matFloorWood, 0.001));'''

assert old_floors in content, "old_floors not found in content"
content = content.replace(old_floors, new_floors)
print("1. Successfully updated floor planes!")

# ==============================================================================
# 2. UPDATE CORRIDOR EAST WALL, TRANSITION PORTAL, AND ENTRANCE DOOR
#    - Corridor East wall sits at X=7.22 to 7.34 (following the East kitchen wall)
#    - Entrance Hall East wall sits at X=7.22 to 7.34
#    - Main Apartment Entrance Door sits in this East wall at X=7.22 (Z=7.55 to 8.45)
# ==============================================================================
old_corridor_and_entrance = '''            // CORREDOR DOS QUARTOS & PORTAL DE TRANSIÇÃO (AS DUAS PEQUENAS PAREDES DO CORREDOR):
            // 1. Pequena parede Poente (pilar/retorno de transição junto à IS02):
            fixedArchitectureGroup.add(createBox(5.17, 0.0, 7.07, 5.29, WALL_H, 7.35, matWallInterior));
            // 2. Pequena parede Nascente (pilar/retorno de transição oposto):
            fixedArchitectureGroup.add(createBox(6.18, 0.0, 7.07, 6.30, WALL_H, 7.20, matWallInterior));
            // 3. Verga superior do vão livre de passagem entre as duas pequenas paredes:
            fixedArchitectureGroup.add(createBox(5.29, DOOR_H, 7.07, 6.18, WALL_H, 7.20, matWallInterior));
            // 4. Parede Nascente do corredor (junto à caixa de elevador do edifício, de Z=5.25 a 7.07):
            fixedArchitectureGroup.add(createBox(6.25, 0.0, 5.25, 6.37, WALL_H, 7.07, matWallInterior));'''

new_corridor_and_entrance = '''            // CORREDOR DOS QUARTOS & PORTAL DE TRANSIÇÃO (AS DUAS PEQUENAS PAREDES DO CORREDOR):
            // Alinhamento estrito com a planta: a parede direita segue o eixo horizontal da parede mais à direita da cozinha (X=7.22m)
            // 1. Pequena parede Poente (pilar/retorno de transição junto à IS02):
            fixedArchitectureGroup.add(createBox(5.17, 0.0, 7.07, 5.29, WALL_H, 7.20, matWallInterior));
            // 2. Pequena parede Nascente (pilar/retorno de transição oposto, encostado à parede Este X=7.22):
            fixedArchitectureGroup.add(createBox(7.10, 0.0, 7.07, 7.22, WALL_H, 7.20, matWallInterior));
            // 3. Verga superior do vão livre de passagem entre as duas pequenas paredes:
            fixedArchitectureGroup.add(createBox(5.29, DOOR_H, 7.07, 7.10, WALL_H, 7.20, matWallInterior));
            // 4. Parede Nascente do corredor (alinhada a X=7.22 a 7.34m, de Z=3.94 a 7.07m):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 3.94, 7.34, WALL_H, 7.07, matWallInterior));'''

assert old_corridor_and_entrance in content, "old_corridor_and_entrance not found in content"
content = content.replace(old_corridor_and_entrance, new_corridor_and_entrance)
print("2. Successfully updated corridor East wall and transition portal!")

# ==============================================================================
# 3. UPDATE KITCHEN WALLS, NICHE (95cm x 61cm), ENTRANCE DOOR & RECESSED OVEN WALL
#    - Fridge back wall: 95 cm wide (X=5.67 to 6.62)
#    - Fridge lateral wall: 61 cm depth (Z=9.43 to 10.04)
#    - Kitchen door: encostada à esquerda (X=4.82 to 5.67, width 85 cm)
#    - Recessed wall behind oven/microwave: recessed 5.5 cm (Z=9.485, X=6.62 to 7.22)
#    - Main entrance door: in East wall at X=7.22 (Z=7.55 to 8.45, with frame and door leaf)
# ==============================================================================
old_kitchen_walls = '''            // ----------------------------------------------------
            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal sala/cozinha
            // Porta da cozinha encostada à esquerda (vão livre a partir de X=4.82m até X=5.707m)
            fixedArchitectureGroup.add(createBox(4.82, DOOR_H, 9.43 - WT, 5.707, WALL_H, 9.43, matWallInterior)); // verga superior da porta (88.7 cm)
            // Parede sólida de encosto do frigorífico (91.3 cm, de X=5.707 a 6.620m, exatamente 8 cm mais larga que o frigorífico Midea)
            fixedArchitectureGroup.add(createBox(5.707, 0.0, 9.43 - WT, 6.620, WALL_H, 9.43, matWallInterior)); // parede de encosto do frigorífico
            // Parede sólida de fecho atrás da linha de móveis da cozinha (60 cm, de X=6.620 a 7.220m)
            fixedArchitectureGroup.add(createBox(6.620, 0.0, 9.43 - WT, 7.220, WALL_H, 9.43, matWallInterior)); // parede traseira dos móveis
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43, matWallInterior)); // divisória lavandaria
            // Verga da porta de entrada principal (Hall)
            fixedArchitectureGroup.add(createBox(5.60, DOOR_H, 7.18, 6.45, WALL_H, 7.24, matWallInterior));'''

new_kitchen_walls = '''            // ----------------------------------------------------
            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL & ENTRADA PRINCIPAL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal sala/cozinha

            // Porta da cozinha encostada à esquerda (vão livre de 85 cm, de X=4.82m até X=5.67m)
            fixedArchitectureGroup.add(createBox(4.82, DOOR_H, 9.43 - WT, 5.67, WALL_H, 9.43, matWallInterior)); // verga superior da porta

            // A. PAREDE DE ENCOSTO DA TRASEIRA DO FRIGORÍFICO (EXATAMENTE 95 CM: de X=5.67m a X=6.62m):
            fixedArchitectureGroup.add(createBox(5.67, 0.0, 9.43 - WT, 6.62, WALL_H, 9.43, matWallInterior));

            // B. PAREDE LATERAL DE ENCOSTO DO FRIGORÍFICO (EXATAMENTE 61 CM: de Z=9.43m a Z=10.04m a X=6.54 a 6.62m):
            fixedArchitectureGroup.add(createBox(6.54, 0.0, 9.43, 6.62, WALL_H, 10.04, matWallInterior));

            // C. PAREDE ONDE SE ENCONTRA O FORNO E MICRO-ONDAS (RECUADA 5.5 CM: Z=9.485m, de X=6.62m a X=7.22m):
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 9.485 - WT, 7.22, WALL_H, 9.485, matWallInterior));
            // Retorno de 5.5 cm que liga a parede do frigorífico à parede recuada dos fornos:
            fixedArchitectureGroup.add(createBox(6.62 - 0.08, 0.0, 9.43 - WT, 6.62, WALL_H, 9.485, matWallInterior));

            // D. PAREDE ESTE DA COZINHA E LAVANDARIA (X=7.22 a 7.34m, de Z=9.485 a 14.43m):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.485, 7.34, WALL_H, 14.43, matWallInterior));

            // E. PAREDE ESTE DO HALL DE ENTRADA E PORTA DE ENTRADA PRINCIPAL DA HABITAÇÃO:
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
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 8.45, 7.34, WALL_H, 9.485, matWallInterior));'''

assert old_kitchen_walls in content, "old_kitchen_walls not found in content"
content = content.replace(old_kitchen_walls, new_kitchen_walls)
print("3. Successfully updated kitchen walls and entrance door!")

# ==============================================================================
# 4. UPDATE KITCHEN CABINETS & OVEN/MICROWAVE COLUMN
#    - Oven & microwave backed against recessed wall at Z=9.485 (depth 60 cm: Z=9.485 to 10.085)
#    - "acostados ao lado direito da parede onde se encontram" (X=6.62 to 7.22)
#    - Facing South into the kitchen, perfectly aligned with the 61 cm lateral wall
#    - Kitchen counter running from Z=10.085 to Z=14.30
# ==============================================================================
old_cabinets = '''            // ----------------------------------------------------
            // 10. COZINHA EQUIPADA FIXA (FOTOGRAFIAS COZINHA_1 E COZINHA_2)
            // ----------------------------------------------------
            // Coluna alta de despenseiro e fornos embutidos (X=6.62 a 7.22, Z=9.43 a 10.60, Y=0 a 2.30m)
            // À direita do Frigorífico Midea, perfeitamente alinhada e SEM qualquer sobreposição
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 9.43, 7.22, 2.30, 10.60, matKitchenCabinets));
            // Vidro escuro do Forno embutido
            fixedArchitectureGroup.add(createBox(6.61, 0.88, 9.70, 6.62, 1.45, 10.30, matFrames));
            fixedArchitectureGroup.add(createBox(6.60, 1.42, 9.75, 6.61, 1.44, 10.25, matInox)); // Puxador forno
            // Vidro do Micro-ondas de encastrar
            fixedArchitectureGroup.add(createBox(6.61, 1.50, 9.70, 6.62, 1.88, 10.30, matFrames));

            // Bancada inferior corrida (X=6.62 a 7.22, Z=10.60 a 14.30)
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 10.60, 7.22, 0.88, 14.30, matKitchenCabinets));
            // Bancada de trabalho em compósito de quartzo claro
            fixedArchitectureGroup.add(createBox(6.60, 0.88, 10.60, 7.22, 0.92, 14.30, matKitchenCounter));
            // Painel entre bancadas (Backsplash em tom areia/bege quente - idêntico a cozinha_1.jpeg)
            fixedArchitectureGroup.add(createBox(7.18, 0.92, 10.60, 7.22, 1.50, 14.30, matKitchenBacksplash));
            // Armários superiores suspensos em lacado branco
            fixedArchitectureGroup.add(createBox(6.87, 1.50, 10.60, 7.22, 2.30, 14.30, matKitchenCabinets));
            // Lava-louça em inox encastrado com torneira monocomando cromada
            fixedArchitectureGroup.add(createBox(6.70, 0.92, 12.10, 7.15, 0.93, 12.70, matInox));
            fixedArchitectureGroup.add(createBox(6.90, 0.93, 12.37, 6.94, 1.25, 12.43, matInox));'''

new_cabinets = '''            // ----------------------------------------------------
            // 10. COZINHA EQUIPADA FIXA (FOTOGRAFIAS COZINHA_1 E COZINHA_2)
            // ----------------------------------------------------
            // Coluna alta de despenseiro e fornos embutidos:
            // "Na cozinha o forno e microondas estao acostados ao lado direito da parede onde se encontram essa parede nao esta no mesmo eixo horizontal do frigorifico , est recuado 5,5 cm"
            // Encostada à parede Norte recuada (Z=9.485m) e encostada ao lado direito (X=6.62 a 7.22m), Y=0 a 2.30m, profundidade 60 cm (Z=9.485 a 10.085m):
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 9.485, 7.22, 2.30, 10.085, matKitchenCabinets));

            // Forno e Micro-ondas embutidos na face Sul da coluna (virados para o interior da cozinha):
            // Vidro escuro do Forno embutido (Y=0.88 a 1.45m):
            fixedArchitectureGroup.add(createBox(6.64, 0.88, 10.085, 7.20, 1.45, 10.095, matFrames));
            fixedArchitectureGroup.add(createBox(6.72, 1.42, 10.095, 7.12, 1.44, 10.125, matInox)); // Puxador forno
            // Vidro do Micro-ondas de encastrar (Y=1.50 a 1.88m):
            fixedArchitectureGroup.add(createBox(6.64, 1.50, 10.085, 7.20, 1.88, 10.095, matFrames));
            fixedArchitectureGroup.add(createBox(6.70, 1.82, 10.095, 7.14, 1.86, 10.098, matInox)); // Painel display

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

assert old_cabinets in content, "old_cabinets not found in content"
content = content.replace(old_cabinets, new_cabinets)
print("4. Successfully updated kitchen cabinets, oven, and microwave!")

# ==============================================================================
# 5. UPDATE MIDEA REFRIGERATOR COORDINATES & SIZING
#    - Centered in the 95 cm wall (X=5.67 to 6.62), width 83.3 cm: X1=5.688, X2=6.521
#    - Backed against North wall Z_BACK=9.45
#    - Flush with 61 cm lateral wall ending at Z=10.04 (Z_FRONT_BODY=9.995, Z_FRONT_DOOR=10.05)
# ==============================================================================
old_fridge_coords = '''            // Dimensões e cotas rigorosas Midea MDRF705BIE70:
            // Posicionado estritamente à esquerda dos móveis de cozinha da direita (X=6.620 a 7.220m), SEM qualquer sobreposição
            // Centrado na parede de encosto de 91.3 cm (X=5.707 a 6.620m com 4 cm de folga para os móveis e 4 cm para o vão da porta)
            const X1 = 5.747, X2 = 6.580; // Largura: 83.3 cm
            const Z_BACK = 9.45, Z_FRONT_BODY = 9.995, Z_FRONT_DOOR = 10.05; // Profundidade 60.0 cm
            const Y_TOP = 1.91, Y_DIV = 0.86; // Altura: 191.0 cm
            const X_MID = (X1 + X2) / 2;'''

new_fridge_coords = '''            // Dimensões e cotas rigorosas Midea MDRF705BIE70:
            // Posicionado no nicho da parede de 95 cm (X=5.67m a 6.62m), encostado à parede lateral de 61 cm (X=6.54 a 6.62m)
            // Centrado com precisão milimétrica: folga de ~1.8 cm para a abertura da porta e ~1.9 cm para a parede lateral
            const X1 = 5.688, X2 = 6.521; // Largura rigorosa Midea: 83.3 cm
            const Z_BACK = 9.45, Z_FRONT_BODY = 9.995, Z_FRONT_DOOR = 10.05; // Profundidade 60.0 cm
            const Y_TOP = 1.91, Y_DIV = 0.86; // Altura: 191.0 cm
            const X_MID = (X1 + X2) / 2;'''

assert old_fridge_coords in content, "old_fridge_coords not found in content"
content = content.replace(old_fridge_coords, new_fridge_coords)
print("5. Successfully updated fridge coordinates!")

# Save to index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Synchronize with Visualizador_3D_Casa.html
shutil.copyfile('index.html', 'Visualizador_3D_Casa.html')
print("6. Successfully synchronized index.html and Visualizador_3D_Casa.html!")
