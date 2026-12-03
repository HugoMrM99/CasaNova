with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
i = 0
while i < len(lines):
    line = lines[i]

    # 1. Floor planes: restore Sala, Hall, Cozinha
    if 'fixedArchitectureGroup.add(createFloorPlane(0.0, 7.20, 4.20, 14.43, matFloorWood, 0.001));' in line:
        new_lines.append('            // Sala de Estar e Refeições\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(0.0, 7.20, 4.70, 14.43, matFloorWood, 0.001));\n')
        new_lines.append('            // Hall de Entrada da habitação (estende-se rigorosamente até à parede Este X=7.22)\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(4.70, 7.20, 7.22, 9.43, matFloorWood, 0.001));\n')
        i += 1
        # Skip until after createFloorPlane(4.20, 7.20, 7.22, 9.43
        while i < len(lines) and 'createFloorPlane(4.20, 7.20, 7.22, 9.43' not in lines[i]:
            new_lines.append(lines[i])
            i += 1
        i += 1 # skip old hall line
        print('Restored Sala and Hall floor planes!')
        continue

    # Kitchen Calacatta floor plane
    if 'fixedArchitectureGroup.add(createFloorPlane(4.32, 9.43, 7.22, 14.43, matFloorCalacatta, 0.002));' in line:
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(4.82, 9.43, 7.22, 14.43, matFloorCalacatta, 0.002));\n')
        i += 1
        print('Restored Cozinha floor plane!')
        continue

    # 2. Section 9 and 10: Kitchen Architecture & Cabinets
    if '// 9. PAREDE DIVIS' in line:
        new_lines.append('            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL & ENTRADA PRINCIPAL\n')
        new_lines.append('            // ----------------------------------------------------\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal sala/cozinha\n')
        new_lines.append('\n')
        new_lines.append('            // Porta da cozinha encostada à esquerda (vão livre de 85 cm, de X=4.82m até X=5.67m)\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(4.82, DOOR_H, 9.43 - WT, 5.67, WALL_H, 9.43, matWallInterior)); // verga superior da porta\n')
        new_lines.append('\n')
        new_lines.append('            // A. PAREDE DE ENCOSTO DA TRASEIRA DO FRIGORÍFICO (EXATAMENTE 95 CM: de X=5.67m a X=6.62m):\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(5.67, 0.0, 9.43 - WT, 6.62, WALL_H, 9.43, matWallInterior));\n')
        new_lines.append('\n')
        new_lines.append('            // B. PAREDE LATERAL DE ENCOSTO DO FRIGORÍFICO (EXATAMENTE 61 CM: de Z=9.43m a Z=10.04m a X=6.54 a 6.62m):\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.54, 0.0, 9.43, 6.62, WALL_H, 10.04, matWallInterior));\n')
        new_lines.append('\n')
        new_lines.append('            // C. PILAR ESTRUTURAL DO CANTO DA COZINHA (CORREÇÃO ESTRITA: É UM PILAR NA REALIDADE, A ÁREA QUADRADA DO CANTO):\n')
        new_lines.append('            // Pilar sólido de betão de 60x61 cm a X=6.62 a 7.22m, Z=9.43 a 10.04m, altura completa até ao teto (WALL_H=2.60m)\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.62, 0.0, 9.43, 7.22, WALL_H, 10.04, matWallInterior));\n')
        new_lines.append('\n')
        new_lines.append('            // D. PAREDE ESTE DA COZINHA E LAVANDARIA (X=7.22 a 7.34m, de Z=9.43 a 14.43m):\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43, matWallInterior));\n')
        new_lines.append('\n')
        new_lines.append('            // E. PAREDE ESTE DO HALL DE ENTRADA E PORTA DE ENTRADA PRINCIPAL DA HABITAÇÃO:\n')
        new_lines.append('            // Alinhada no mesmo eixo horizontal da parede mais à direita da cozinha (X=7.22m):\n')
        new_lines.append('            // Troço sólido a Norte da porta (Z=7.20 a 7.55m):\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.22, 0.0, 7.20, 7.34, WALL_H, 7.55, matWallInterior));\n')
        new_lines.append('            // Vão da Porta de Entrada Principal (largura 90 cm: Z=7.55 a 8.45m):\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.22, DOOR_H, 7.55, 7.34, WALL_H, 8.45, matWallInterior)); // verga superior\n')
        new_lines.append('            // Aro da porta blindada:\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.22, 0.0, 7.55, 7.30, DOOR_H, 7.59, matFrames));\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.22, 0.0, 8.41, 7.30, DOOR_H, 8.45, matFrames));\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.22, DOOR_H - 0.04, 7.55, 7.30, DOOR_H, 8.45, matFrames));\n')
        new_lines.append('            // Folha da porta de entrada de alta segurança:\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.24, 0.02, 7.59, 7.29, DOOR_H - 0.01, 8.41, matDoor));\n')
        new_lines.append('            // Puxador vertical em inox escovado:\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.21, 0.95, 8.28, 7.24, 1.15, 8.32, matInox));\n')
        new_lines.append('            // Troço sólido a Sul da porta até à cozinha (Z=8.45 a 9.43m):\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.22, 0.0, 8.45, 7.34, WALL_H, 9.43, matWallInterior));\n')
        new_lines.append('\n')
        new_lines.append('            // ----------------------------------------------------\n')
        new_lines.append('            // 10. COZINHA EQUIPADA FIXA (FOTOGRAFIAS COZINHA_1 E COZINHA_2)\n')
        new_lines.append('            // ----------------------------------------------------\n')
        new_lines.append('            // Coluna alta de despenseiro, forno e micro-ondas embutidos (CORREÇÃO ESTRITA):\n')
        new_lines.append('            // "A coluna de forno e microondas deve estar a SUL do pilar estrutural e virada para a esquerda (virada a Oeste)"\n')
        new_lines.append('            // Encostada à face Sul do pilar (Z=10.04m) e encostada à parede Este (X=6.62 a 7.22m), Y=0 a 2.30m, profundidade 60 cm (Z=10.04 a 10.64m):\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.62, 0.0, 10.04, 7.22, 2.30, 10.64, matKitchenCabinets));\n')
        new_lines.append('\n')
        new_lines.append('            // Forno e Micro-ondas embutidos na face Oeste da coluna (virados para a esquerda / interior da cozinha):\n')
        new_lines.append('            // Vidro escuro do Forno embutido (Y=0.88 a 1.45m, Z=10.07 a 10.61m, frente a X=6.62):\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.612, 0.88, 10.07, 6.62, 1.45, 10.61, matFrames));\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.58, 1.42, 10.14, 6.612, 1.44, 10.54, matInox)); // Puxador forno em inox\n')
        new_lines.append('            // Vidro do Micro-ondas de encastrar (Y=1.50 a 1.88m, Z=10.07 a 10.61m):\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.612, 1.50, 10.07, 6.62, 1.88, 10.61, matFrames));\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.58, 1.82, 10.14, 6.612, 1.86, 10.54, matInox)); // Painel display / comando\n')
        new_lines.append('\n')
        new_lines.append('            // Bancada inferior corrida na parede Este (a Sul da coluna de fornos: X=6.62 a 7.22, Z=10.64 a 14.30)\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.62, 0.0, 10.64, 7.22, 0.88, 14.30, matKitchenCabinets));\n')
        new_lines.append('            // Bancada de trabalho em compósito de quartzo claro\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.60, 0.88, 10.64, 7.22, 0.92, 14.30, matKitchenCounter));\n')
        new_lines.append('            // Placa de indução encastrada na bancada\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.68, 0.92, 11.10, 7.16, 0.925, 11.70, matFrames));\n')
        new_lines.append('            // Painel entre bancadas (Backsplash em tom areia/bege quente - idêntico a cozinha_1.jpeg)\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(7.18, 0.92, 10.64, 7.22, 1.50, 14.30, matKitchenBacksplash));\n')
        new_lines.append('            // Armários superiores suspensos em lacado branco\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.87, 1.50, 10.64, 7.22, 2.30, 14.30, matKitchenCabinets));\n')
        new_lines.append('            // Lava-louça em inox encastrado com torneira monocomando cromada\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.70, 0.92, 12.30, 7.15, 0.93, 12.90, matInox));\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.90, 0.93, 12.57, 6.94, 1.25, 12.63, matInox));\n')

        # Skip all lines until buildFixedArchitecture()
        while i < len(lines) and 'buildFixedArchitecture();' not in lines[i]:
            i += 1
        print('Kitchen architecture and cabinets updated!')
        continue

    # 3. Fridge description in buildLooseFurniture
    if 'buildMideaFrenchDoorRefrigerator();' in line:
        new_lines.append('            // =========================================================================\n')
        new_lines.append('            // 5. FRIGORÍFICO AMERICANO FRENCH DOOR MIDEA MDRF705BIE70 (INTERATIVO)\n')
        new_lines.append('            // =========================================================================\n')
        new_lines.append('            // Posicionado na parede de 95 cm à esquerda da porta da cozinha (X=5.67 a 6.62m, Z=9.45 a 10.05m)\n')
        new_lines.append('            // Portas viradas a Sul para a varanda (eixo +Z). Dimensões oficiais: 83.3 cm Largura, 60 cm Profundidade, 191 cm Altura\n')
        new_lines.append('            buildMideaFrenchDoorRefrigerator();\n')
        i += 1
        continue

    # 4. Fridge coordinates in buildMideaFrenchDoorRefrigerator()
    if 'const X1 = 5.138, X2 = 5.971;' in line:
        new_lines.append('            const X1 = 5.718, X2 = 6.551; // Largura rigorosa Midea: 83.3 cm (centrado na parede de 95 cm: X=5.67 a 6.62m)\n')
        i += 1
        print('Updated fridge X1, X2 coordinates!')
        continue

    new_lines.append(line)
    i += 1

with open('index.html', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

with open('Visualizador_3D_Casa.html', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print('Updated both index.html and Visualizador_3D_Casa.html successfully!')
