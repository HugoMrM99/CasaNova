import os

def update_files():
    for filename in ['index.html', 'Visualizador_3D_Casa.html']:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        # Target 1: Floor plane update
        old_floor = '''            // Passagem do Corredor para o Hall de Entrada (vão livre de 90 cm entre a parede esquerda e a parede Este)
            fixedArchitectureGroup.add(createFloorPlane(6.32, 7.07, 7.22, 7.20, matFloorWood, 0.001));'''
        
        new_floor = '''            // Passagem do Corredor para o Hall de Entrada (vão livre entre a pequena parede Sul e a parede Este)
            fixedArchitectureGroup.add(createFloorPlane(5.83, 7.07, 7.22, 7.20, matFloorWood, 0.001));'''

        assert old_floor in content, f"old_floor not found in {filename}"
        content = content.replace(old_floor, new_floor, 1)

        # Target 2: Walls update
        old_walls = '''            // CORREDOR DOS QUARTOS & PORTAL DE TRANSIÇÃO (AS DUAS PEQUENAS PAREDES DO LADO ESQUERDO CONFORME PLANTA):
            // Alinhamento estrito com a planta: a parede direita segue o eixo horizontal da parede mais à direita da cozinha (X=7.22m) 100% contínua e sem dentes.
            // As duas pequenas paredes situam-se rigorosamente no LADO ESQUERDO (Poente), enquadrando o vão de 90 cm da porta:
            // 1. Pequena parede 1 Poente (troço horizontal que prolonga a parede da IS02 de X=5.29 até X=6.32m, Z=7.07 a 7.20m):
            fixedArchitectureGroup.add(createBox(5.29, 0.0, 7.07, 6.32, WALL_H, 7.20, matWallInterior));
            // 2. Pequena parede 2 Poente (retorno vertical a Norte que enquadra o vão da porta: X=6.20 a 6.32m, Z=6.69 a 7.07m):
            fixedArchitectureGroup.add(createBox(6.20, 0.0, 6.69, 6.32, WALL_H, 7.07, matWallInterior));
            // 3. Verga superior do vão livre de passagem (largura 90 cm: de X=6.32m à parede Este X=7.22m):
            fixedArchitectureGroup.add(createBox(6.32, DOOR_H, 7.07, 7.22, WALL_H, 7.20, matWallInterior));
            // 4. Parede Nascente do corredor (lisa e 100% contínua a X=7.22 a 7.34m, de Z=3.94 a 7.07m, alinhada com o Hall e Cozinha):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 3.94, 7.34, WALL_H, 7.07, matWallInterior));'''

        new_walls = '''            // CORREDOR DOS QUARTOS & NICHO DA CASA DE BANHO CONFORME PLANTA:
            // As duas pequenas paredes do lado esquerdo (Poente) são rigorosamente PARALELAS e SEGUEM as paredes da casa de banho (IS02):
            // 1. Pequena parede Norte (prolongamento exato da parede Norte da IS02: X=5.29 a 5.83m, Z=5.25 a 5.37m, comprimento 0.54m):
            fixedArchitectureGroup.add(createBox(5.29, 0.0, 5.25, 5.83, WALL_H, 5.37, matWallInterior));
            // 2. Pequena parede Sul (prolongamento exato da parede Sul da IS02: X=5.29 a 5.83m, Z=7.07 a 7.20m, comprimento 0.54m):
            fixedArchitectureGroup.add(createBox(5.29, 0.0, 7.07, 5.83, WALL_H, 7.20, matWallInterior));
            // 3. Verga superior da passagem aberta entre o Corredor dos Quartos e o Hall de Entrada (X=5.83m à parede Este X=7.22m):
            fixedArchitectureGroup.add(createBox(5.83, DOOR_H, 7.07, 7.22, WALL_H, 7.20, matWallInterior));
            // 4. Parede Nascente do corredor (lisa e 100% contínua a X=7.22 a 7.34m, de Z=3.94 a 7.07m, alinhada com o Hall e Cozinha):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 3.94, 7.34, WALL_H, 7.07, matWallInterior));'''

        assert old_walls in content, f"old_walls not found in {filename}"
        content = content.replace(old_walls, new_walls, 1)

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Successfully updated {filename}")

if __name__ == '__main__':
    update_files()
