import sys
import shutil

sys.stdout.reconfigure(encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# --------------------------------------------------------------------------
# 1. Update Kitchen North Wall and Door:
#    Door from X=4.820 to 5.707 (encostada à esquerda, width 88.7 cm)
#    Fridge wall from X=5.707 to 6.620 (width 91.3 cm = 83.3cm + 8cm)
#    Cabinet back wall from X=6.620 to 7.220 (width 60.0 cm)
# --------------------------------------------------------------------------
old_kitchen_wall = '''            // ----------------------------------------------------
            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal
            // Porta da cozinha encostada à esquerda (vão livre amplo a partir de X=4.82m sem batente intermédio)
            // Verga superior da porta desde a divisória poente X=4.82 até à parede do frigorífico em X=6.307m
            fixedArchitectureGroup.add(createBox(4.82, DOOR_H, 9.43 - WT, 6.307, WALL_H, 9.43, matWallInterior)); // verga superior da porta (vão livre encostado à esquerda de 1.487m)
            // Parede sólida de encosto com o tamanho suficiente para o frigorífico caber (91.3 cm, de X=6.307 a 7.22m, folga de 4 cm de cada lado)
            fixedArchitectureGroup.add(createBox(6.307, 0.0, 9.43 - WT, 7.22, WALL_H, 9.43, matWallInterior)); // parede de encosto do frigorífico
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43, matWallInterior)); // divisória lavandaria'''

new_kitchen_wall = '''            // ----------------------------------------------------
            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal sala/cozinha
            // Porta da cozinha encostada à esquerda (vão livre a partir de X=4.82m até X=5.707m)
            fixedArchitectureGroup.add(createBox(4.82, DOOR_H, 9.43 - WT, 5.707, WALL_H, 9.43, matWallInterior)); // verga superior da porta (88.7 cm)
            // Parede sólida de encosto do frigorífico (91.3 cm, de X=5.707 a 6.620m, exatamente 8 cm mais larga que o frigorífico Midea)
            fixedArchitectureGroup.add(createBox(5.707, 0.0, 9.43 - WT, 6.620, WALL_H, 9.43, matWallInterior)); // parede de encosto do frigorífico
            // Parede sólida de fecho atrás da linha de móveis da cozinha (60 cm, de X=6.620 a 7.220m)
            fixedArchitectureGroup.add(createBox(6.620, 0.0, 9.43 - WT, 7.220, WALL_H, 9.43, matWallInterior)); // parede traseira dos móveis
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43, matWallInterior)); // divisória lavandaria'''

assert old_kitchen_wall in content, "old_kitchen_wall not found"
content = content.replace(old_kitchen_wall, new_kitchen_wall)

# --------------------------------------------------------------------------
# 2. Update Kitchen Cabinets (Right wall):
#    Coluna alta de despenseiro e fornos encostada à parede Norte de Z=9.43 a 10.60
#    Bancada de Z=10.60 a 14.30
# --------------------------------------------------------------------------
old_cabinets = '''            // ----------------------------------------------------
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

new_cabinets = '''            // ----------------------------------------------------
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

assert old_cabinets in content, "old_cabinets not found"
content = content.replace(old_cabinets, new_cabinets)

# --------------------------------------------------------------------------
# 3. Update Midea Fridge Coordinates:
#    X1 = 5.747, X2 = 6.580 (width 83.3 cm)
#    Placed on the left of kitchen cabinets (X=6.620 to 7.220) with 4 cm clearance
#    Centered on wall X=5.707 to 6.620 (91.3 cm)
# --------------------------------------------------------------------------
old_fridge_coords = '''            // Dimensões e cotas rigorosas Midea MDRF705BIE70:
            // Centrado rigorosamente na parede de encosto de 91.3 cm (X=6.307 a 7.220m com 4 cm de folga lateral)
            const X1 = 6.347, X2 = 7.180; // Largura: 83.3 cm
            const Z_BACK = 9.45, Z_FRONT_BODY = 9.995, Z_FRONT_DOOR = 10.05; // Profundidade 60.0 cm
            const Y_TOP = 1.91, Y_DIV = 0.86; // Altura: 191.0 cm
            const X_MID = (X1 + X2) / 2;'''

new_fridge_coords = '''            // Dimensões e cotas rigorosas Midea MDRF705BIE70:
            // Posicionado estritamente à esquerda dos móveis de cozinha da direita (X=6.620 a 7.220m), SEM qualquer sobreposição
            // Centrado na parede de encosto de 91.3 cm (X=5.707 a 6.620m com 4 cm de folga para os móveis e 4 cm para o vão da porta)
            const X1 = 5.747, X2 = 6.580; // Largura: 83.3 cm
            const Z_BACK = 9.45, Z_FRONT_BODY = 9.995, Z_FRONT_DOOR = 10.05; // Profundidade 60.0 cm
            const Y_TOP = 1.91, Y_DIV = 0.86; // Altura: 191.0 cm
            const X_MID = (X1 + X2) / 2;'''

assert old_fridge_coords in content, "old_fridge_coords not found"
content = content.replace(old_fridge_coords, new_fridge_coords)

# Save updated index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Synchronize with Visualizador_3D_Casa.html
shutil.copyfile('index.html', 'Visualizador_3D_Casa.html')
print("Successfully applied step 12 updates to index.html and Visualizador_3D_Casa.html!")
