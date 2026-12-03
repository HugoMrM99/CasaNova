path = r'C:\Users\Investigador\.gemini\antigravity\brain\a23903a6-7bc7-471f-b7de-1a54cc748ef7\Dossier_Tecnico_Nova_Casa.md'

with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

target = '''  * **Zona de Jantar (Metade Norte, ~14 m²):** Mesa de Jantar Oval Extensível Nuveta (SKLUM) em freixo escuro com 2 configurações interativas: **Recolhida a 220 cm × 110 cm** (posição padrão inicial, com 2 cadeiras nos topos curvos Oeste/Este e 4 nas laterais) e **Estendida a 280 cm × 110 cm** (abertura central de 60 cm com 3 cadeiras alinhadas de cada lado a Norte e Sul). As 6 cadeiras Aura (Northdeco) com estofo em tecido bege areia/lino claro e estrutura em nogueira deslizam dinamicamente entre as duas configurações e abrem/arrumam ao clique.'''

replacement = '''  * **Zona de Jantar (Metade Norte, ~14 m²):**
    * **Mesa de Jantar Oval Extensível Nuveta (SKLUM):** Em freixo escuro com 2 configurações interativas: **Recolhida a 220 cm × 110 cm** (posição padrão inicial, com 2 cadeiras nos topos curvos Oeste/Este e 4 nas laterais) e **Estendida a 280 cm × 110 cm** (abertura central de 60 cm com 3 cadeiras alinhadas de cada lado a Norte e Sul). As 6 cadeiras Aura (Northdeco) com estofo em tecido bege areia/lino claro e estrutura em nogueira deslizam dinamicamente entre as duas configurações e abrem/arrumam ao clique.
    * **Aparador Tides 170 Nogueira (Kenay Home):** Posicionado paralelamente à mesa de jantar, encostado à parede Norte da sala ($Z = 7,20\\text{ a }7,60\\text{ m}$, $X = 1,65\\text{ a }3,35\\text{ m}$). Dimensões oficiais: **170 cm (largura) × 40 cm (profundidade) × 80 cm (altura)**, com pés metálicos de 15 cm, corpo em madeira de nogueira (*Terra Walnut*) e 4 portas com o acabamento ripado de riscas assimétricas característico da coleção Tides da Kenay Home. Dispõe de botão interativo na barra lateral para adicionar/remover o móvel na simulação e resposta tátil ao clique no modelo 3D.'''

assert target in text, "target not found in dossier"
text = text.replace(target, replacement, 1)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Dossier updated successfully!")
