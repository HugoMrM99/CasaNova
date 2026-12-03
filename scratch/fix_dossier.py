import re

path = r'C:\Users\Investigador\.gemini\antigravity\brain\a23903a6-7bc7-471f-b7de-1a54cc748ef7\Dossier_Tecnico_Nova_Casa.md'

with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

start_marker = '> [!NOTE]\n> **Configuração Arquitetónica Rigorosa do Corredor e Hall de Entrada'
end_marker = '---\n\n## 4. Caderno de Encargos'

new_section = '''> [!NOTE]
> **Configuração Arquitetónica Rigorosa do Corredor e Hall de Entrada (Conforme Planta Oficial):**
> * **Parede Este (Nascente):** Totalmente lisa e retilínea ($X = 7.22\\text{ m}$), mantendo o alinhamento unificado desde a fachada exterior da cozinha até aos quartos (sem saliências ou dentes).
> * **As Duas Pequenas Paredes do Lado Esquerdo (Poente):** São rigorosamente **paralelas entre si** e **seguem os alinhamentos da casa de banho (IS02)**, projetando-se apenas $0.54\\text{ m}$ ($54\\text{ cm}$) para Este a partir do recuo da IS02 ($X = 5.29\\text{ m}$ a $5.83\\text{ m}$), não abrangendo desnecessariamente o corredor:
>   1. *Pequena Parede Norte:* Prolongamento exato da parede Norte da IS02 ($X = 5.29\\text{ m}$ a $5.83\\text{ m}$, $Z = 5.25\\text{ m}$ a $5.37\\text{ m}$, comprimento $0.54\\text{ m}$).
>   2. *Pequena Parede Sul:* Prolongamento exato da parede Sul da IS02 / divisória da sala ($X = 5.29\\text{ m}$ a $5.83\\text{ m}$, $Z = 7.07\\text{ m}$ a $7.20\\text{ m}$, comprimento $0.54\\text{ m}$).
> * **Nicho da Casa de Banho e Circulação:** Entre estas duas paredes paralelas, a parede Este da IS02 ($X = 5.29\\text{ m}$) fica elegantemente recuada $54\\text{ cm}$, reproduzindo com exatidão o nicho desenhado no projeto oficial. A passagem entre o Hall de Entrada e o Corredor dos Quartos mantém uma largura desimpedida e ampla de $1.39\\text{ m}$ ($X = 5.83\\text{ m}$ a $7.22\\text{ m}$) encimada pela verga de transição a $Y = 2.10\\text{ m}$.

'''

# Find bounds
idx1 = text.find('> [!NOTE]')
idx2 = text.find('## 4. Caderno de Encargos')

text = text[:idx1] + new_section + text[idx2:]

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print('Cleanly updated Dossier!')
