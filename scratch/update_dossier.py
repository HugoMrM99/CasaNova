with open('Dossier_Tecnico_Nova_Casa.md', 'r', encoding='utf-8') as f:
    text = f.read()

target = '* **Equipamento Audiovisual / Cinema (TV OLED):**\n  * Dimensão recomendada de **pelo menos 65 polegadas** (distância de visualização de 3,0 m a 3,5 m).'
replacement = '* **Equipamento Audiovisual / Cinema (TV OLED 65" vs 75"):**\n  * O modelo 3D disponibiliza alternância interativa imediata entre **65 polegadas** (144 cm × 81 cm, diagonal 165 cm) e **75 polegadas** (166 cm × 93,5 cm, diagonal 190,5 cm), permitindo avaliar diretamente o impacto espacial e a ergonomia visual para a distância de visualização de 3,0 m a 3,5 m.'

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
