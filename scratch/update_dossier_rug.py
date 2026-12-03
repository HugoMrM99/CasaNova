with open('Dossier_Tecnico_Nova_Casa.md', 'r', encoding='utf-8') as f:
    text = f.read()

target1 = "As 6 cadeiras Aura (Northdeco) deslizam dinamicamente entre as duas configurações e abrem/arrumam ao clique."
replacement1 = "As 6 cadeiras Aura (Northdeco) com estofo em tecido bege areia/lino claro e estrutura em nogueira deslizam dinamicamente entre as duas configurações e abrem/arrumam ao clique."

target2 = "* **Zona de Estar / Cinema (Metade Sul, ~20 m²):** Sofá em L ou com *chaiselongue* voltado para a parede da cozinha (onde se monta o móvel de TV minimalista) ou voltado em ângulo aberto para a varanda, tirando partido das vistas panorâmicas."
replacement2 = "* **Zona de Estar / Cinema (Metade Sul, ~20 m²):** Sofá em L ou com *chaiselongue* voltado para a parede da cozinha (onde se monta o móvel de TV minimalista), complementado por um grande tapete em tecido bouclé/lã bege texturado (3,00 m × 3,10 m) que ancora confortavelmente todo o espaço de convívio entre o móvel de TV e o sofá."

if target1 in text and target2 in text:
    text = text.replace(target1, replacement1)
    text = text.replace(target2, replacement2)
    with open('Dossier_Tecnico_Nova_Casa.md', 'w', encoding='utf-8') as f:
        f.write(text)
    art_path = r'C:\Users\Investigador\.gemini\antigravity\brain\a23903a6-7bc7-471f-b7de-1a54cc748ef7\Dossier_Tecnico_Nova_Casa.md'
    with open(art_path, 'w', encoding='utf-8') as f:
        f.write(text)
    print('Updated Dossier and Artifact successfully!')
else:
    print('Target not found:', target1 in text, target2 in text)
