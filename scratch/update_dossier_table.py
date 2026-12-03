with open('Dossier_Tecnico_Nova_Casa.md', 'r', encoding='utf-8') as f:
    text = f.read()

target = '* **Zona de Jantar (Metade Norte, ~14 m²):** Colocar uma mesa retangular de 1,80 m a 2,20 m (extensível até 8 ou 10 lugares) em carvalho ou tampo cerâmico, alinhada com a passagem para o hall de entrada e cozinha.'
replacement = '* **Zona de Jantar (Metade Norte, ~14 m²):** Mesa de Jantar Oval Extensível Nuveta (SKLUM) em freixo escuro com 2 configurações interativas: **Recolhida a 220 cm × 110 cm** (posição padrão inicial, com 2 cadeiras nos topos curvos Oeste/Este e 4 nas laterais) e **Estendida a 280 cm × 110 cm** (abertura central de 60 cm com 3 cadeiras alinhadas de cada lado a Norte e Sul). As 6 cadeiras Aura (Northdeco) deslizam dinamicamente entre as duas configurações e abrem/arrumam ao clique.'

if target in text:
    text = text.replace(target, replacement)
    with open('Dossier_Tecnico_Nova_Casa.md', 'w', encoding='utf-8') as f:
        f.write(text)
    art_path = r'C:\Users\Investigador\.gemini\antigravity\brain\a23903a6-7bc7-471f-b7de-1a54cc748ef7\Dossier_Tecnico_Nova_Casa.md'
    with open(art_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('Updated Dossier and Artifact successfully!')
else:
    print('Target not found!')
