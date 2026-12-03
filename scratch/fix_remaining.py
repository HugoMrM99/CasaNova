with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Floor planes replacement
old_floors_target = """            // Sala de Estar e Refeições
            fixedArchitectureGroup.add(createFloorPlane(0.0, 7.20, 4.70, 14.43, matFloorWood, 0.001));
            // Hall de Entrada da habitação (estende-se rigorosamente até à parede Este X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(4.70, 7.20, 7.22, 9.43, matFloorWood, 0.001));
            // Corredor Norte (entre quartos e instalações sanitárias, estendendo-se até X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(1.75, 3.85, 7.22, 5.25, matFloorWood, 0.001));
            // Corredor Nascente (ligação rigorosa entre quartos e Hall de Entrada, alinhado à parede Este X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 5.25, 7.22, 7.07, matFloorWood, 0.001));
            // Passagem do Corredor para o Hall de Entrada (entre as duas pequenas paredes/pilares de transição)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 7.07, 7.22, 7.20, matFloorWood, 0.001));
            // Suite (quarto)
            fixedArchitectureGroup.add(createFloorPlane(0.0, 0.0, 3.65, 3.85, matFloorWood, 0.001));
            // Quarto do Meio
            fixedArchitectureGroup.add(createFloorPlane(3.77, 0.0, 6.82, 3.92, matFloorWood, 0.001));
            // Quarto 2 (Nordeste / Direito)
            fixedArchitectureGroup.add(createFloorPlane(6.94, 0.0, 9.54, 4.54, matFloorWood, 0.001));

            // Cozinha (Mármore Calacatta Gold)
            fixedArchitectureGroup.add(createFloorPlane(4.82, 9.43, 7.22, 14.43, matFloorCalacatta, 0.002));"""

# Note: file might have encoding variations for comments, let's replace by line range or by exact code
with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    # Check floor planes start
    if 'fixedArchitectureGroup.add(createFloorPlane(0.0, 7.20, 4.70' in line:
        new_lines.append('            // Sala de Estar e Refeições\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(0.0, 7.20, 4.20, 14.43, matFloorWood, 0.001));\n')
        new_lines.append('            // Hall de Entrada da habitação (estende-se rigorosamente até à parede Este X=7.22)\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(4.20, 7.20, 7.22, 9.43, matFloorWood, 0.001));\n')
        new_lines.append('            // Corredor Norte (entre quartos e instalações sanitárias, estendendo-se até X=7.22)\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(1.75, 3.94, 7.22, 5.25, matFloorWood, 0.001));\n')
        new_lines.append('            // Corredor Nascente (ligação rigorosa entre quartos e Hall de Entrada, alinhado à parede Este X=7.22)\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(5.29, 5.25, 7.22, 7.07, matFloorWood, 0.001));\n')
        new_lines.append('            // Passagem do Corredor para o Hall de Entrada (entre as duas pequenas paredes/pilares de transição)\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(5.29, 7.07, 7.22, 7.20, matFloorWood, 0.001));\n')
        new_lines.append('            // Suite (quarto - 14,06 m² com proporções rigorosas da planta: 3.06m de largura interior de X=0.0 a 3.06)\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(0.0, 0.0, 3.06, 3.94, matFloorWood, 0.001));\n')
        new_lines.append('            // Quarto do Meio (11,95 m² - 3.06m de largura interior de X=3.18 a 6.24)\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(3.18, 0.0, 6.24, 3.94, matFloorWood, 0.001));\n')
        new_lines.append('            // Quarto 2 (Nordeste / Direito - 13,58 m²: quarto principal 3.06m de X=6.36 a 9.42 + nicho de roupeiro)\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(6.36, 0.0, 9.42, 3.94, matFloorWood, 0.001));\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(7.62, 3.94, 9.42, 4.54, matFloorWood, 0.001)); // nicho roupeiro Quarto 2\n')
        new_lines.append('\n')
        new_lines.append('            // Cozinha (Mármore Calacatta Gold)\n')
        new_lines.append('            fixedArchitectureGroup.add(createFloorPlane(4.32, 9.43, 7.22, 14.43, matFloorCalacatta, 0.002));\n')
        # Skip until after createFloorPlane(4.82, 9.43, 7.22, 14.43
        while i < len(lines) and 'matFloorCalacatta, 0.002));' not in lines[i]:
            i += 1
        i += 1 # advance past matFloorCalacatta line
        print('Floor planes replaced via line scan!')
        continue

    # Check North Facade start
    if 'fixedArchitectureGroup.add(createBox(0.0, 0.0, -EXT_WT, 0.90, WALL_H, 0.0, matWallExterior));' in line:
        new_lines.append('            fixedArchitectureGroup.add(createBox(0.0, 0.0, -EXT_WT, 0.63, WALL_H, 0.0, matWallExterior));\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(0.63, 0.0, -EXT_WT, 2.43, 0.90, 0.0, matWallExterior)); // Peitoril Janela Suite (centro X=1.53)\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(0.63, 2.30, -EXT_WT, 2.43, WALL_H, 0.0, matWallExterior)); // Verga\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(2.43, 0.0, -EXT_WT, 3.81, WALL_H, 0.0, matWallExterior)); // Parede sobre divisória 1 (X=3.06-3.18)\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(3.81, 0.0, -EXT_WT, 5.61, 0.90, 0.0, matWallExterior)); // Peitoril Quarto Meio (centro X=4.71)\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(3.81, 2.30, -EXT_WT, 5.61, WALL_H, 0.0, matWallExterior)); // Verga\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(5.61, 0.0, -EXT_WT, 6.99, WALL_H, 0.0, matWallExterior)); // Parede sobre divisória 2 (X=6.24-6.36)\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.99, 0.0, -EXT_WT, 8.79, 0.90, 0.0, matWallExterior)); // Peitoril Quarto 2 (centro X=7.89)\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.99, 2.30, -EXT_WT, 8.79, WALL_H, 0.0, matWallExterior)); // Verga\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(8.79, 0.0, -EXT_WT, 9.54, WALL_H, 0.0, matWallExterior));\n')
        new_lines.append('\n')
        new_lines.append('            // Vidros e Caixilharias Norte (alinhados ao centro exato de cada quarto)\n')
        new_lines.append('            for (let [x1, x2] of [[0.63, 2.43], [3.81, 5.61], [6.99, 8.79]]) {\n')
        new_lines.append('                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.15, x2, 2.30, -0.10, matGlass));\n')
        new_lines.append('                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x1 + 0.06, 2.30, -0.09, matFrames));\n')
        new_lines.append('                fixedArchitectureGroup.add(createBox(x2 - 0.06, 0.90, -0.16, x2, 2.30, -0.09, matFrames));\n')
        new_lines.append('                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x2, 0.96, -0.09, matFrames));\n')
        new_lines.append('                fixedArchitectureGroup.add(createBox(x1, 2.24, -0.16, x2, 2.30, -0.09, matFrames));\n')
        new_lines.append('                fixedArchitectureGroup.add(createBox((x1 + x2)/2 - 0.03, 0.90, -0.16, (x1 + x2)/2 + 0.03, 2.30, -0.09, matFrames));\n')
        new_lines.append('            }\n')
        # Skip until after the loop
        while i < len(lines) and '(x1 + x2)/2 - 0.03' not in lines[i]:
            i += 1
        # advance past the closing brace
        i += 2
        print('North windows replaced via line scan!')
        continue

    # Check South kitchen window
    if 'fixedArchitectureGroup.add(createBox(4.82, 0.0, 14.43, 6.62, 0.90, 14.43 + EXT_WT, matWallExterior));' in line:
        new_lines.append('            fixedArchitectureGroup.add(createBox(4.32, 0.0, 14.43, 6.62, 0.90, 14.43 + EXT_WT, matWallExterior)); // Peitoril\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(4.32, 2.30, 14.43, 6.62, WALL_H, 14.43 + EXT_WT, matWallExterior)); // Verga\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(4.32, 0.90, 14.43 + 0.05, 6.62, 2.30, 14.43 + 0.10, matGlass)); // Vidro\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(4.32, 0.90, 14.43 + 0.04, 4.38, 2.30, 14.43 + 0.11, matFrames)); // Aro esquerdo\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(6.56, 0.90, 14.43 + 0.04, 6.62, 2.30, 14.43 + 0.11, matFrames)); // Aro direito\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(4.32, 0.90, 14.43 + 0.04, 6.62, 0.96, 14.43 + 0.11, matFrames)); // Aro inferior\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(4.32, 2.24, 14.43 + 0.04, 6.62, 2.30, 14.43 + 0.11, matFrames)); // Aro superior\n')
        new_lines.append('            fixedArchitectureGroup.add(createBox(5.47 - 0.03, 0.90, 14.43 + 0.03, 5.47 + 0.03, 2.30, 14.43 + 0.12, matFrames)); // Prumo intermédio\n')
        while i < len(lines) and '5.72 + 0.03' not in lines[i]:
            i += 1
        i += 1
        print('South kitchen window replaced via line scan!')
        continue

    new_lines.append(line)
    i += 1

with open('index.html', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

with open('Visualizador_3D_Casa.html', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print('fix_remaining.py completed successfully!')
