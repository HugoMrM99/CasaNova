with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

def print_range(start_str, end_str):
    in_range = False
    for i, line in enumerate(lines):
        if start_str in line:
            in_range = True
            print(f'=== START (line {i+1}) ===')
        if in_range:
            print(f'{i+1}: {line}', end='')
            if end_str in line:
                print(f'=== END (line {i+1}) ===\n')
                break

print_range('id: "suite",', 'id: "quarto_direito",')
print_range('createFloorPlane(4.70, 7.20,', 'createFloorPlane(6.94, 0.0,')
print_range('// 3. FACHADA NORTE (JANELAS DOS 3 QUARTOS)', '// 5. FACHADA SUL')
print_range('// 6. PAREDES INTERIORES & DIVIS', '// 7 & 8. PAREDE CONT')
print_range('// 9. PAREDE DIVIS', '// 1. SALA COMUM')
