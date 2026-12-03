path = r'C:\Users\Investigador\.gemini\antigravity\brain\a23903a6-7bc7-471f-b7de-1a54cc748ef7\Dossier_Tecnico_Nova_Casa.md'

with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

target = '''  * **Zona de Estar / Cinema (Metade Sul, ~20 m²):** Sofá Keen de 3 Lugares com *Chaiselongue* e Arrumação (**3,00 m de largura total**: módulo chaise de 1,00 m com baú rebatível + 2 assentos deslizantes de 0,85 m cada para modo cama na mesma tonalidade verde musgo que o sofá + 2 braços de 0,15 m), complementado por um grande tapete em tecido bouclé/lã bege taupe mais escuro com padrão geométrico contemporâneo em losangos estilo Berber/Scandi (**3,40 m × 3,70 m**, de $X=1,30\\text{ a }4,70\\text{ m}$ e $Z=10,40\\text{ a }14,10\\text{ m}$). O sofá ($Z=10,75\\text{ a }13,75\\text{ m}$) fica **rigorosamente centrado** sobre o tapete com uma margem idêntica de $35\\text{ cm}$ tanto a Norte como a Sul, ancorando elegantemente todo o espaço de convívio entre o móvel de TV e o sofá. Todas as animações do sofá (baú da chaise e extensão da cama) funcionam exclusivamente por clique direto no modelo 3D.'''

replacement = '''  * **Zona de Estar / Cinema (Metade Sul, ~20 m²):** Sofá Keen de 3 Lugares com *Chaiselongue* e Arrumação (**3,00 m de largura total**: módulo chaise de 1,00 m com baú rebatível + 2 assentos deslizantes de 0,85 m cada para modo cama na mesma tonalidade verde musgo que o sofá + 2 braços de 0,15 m), complementado por um grande tapete em tecido bouclé/lã bege taupe com padrão geométrico contemporâneo em losangos estilo Berber/Scandi (**3,40 m × 3,70 m**, de $X=0,65\\text{ a }4,05\\text{ m}$ e $Z=10,40\\text{ a }14,10\\text{ m}$). O tapete fica **rigorosamente centrado entre as duas paredes da sala** (Parede Poente $X=0,00\\text{ m}$ e Parede Nascente $X=4,70\\text{ m}$, com margem simétrica de $65\\text{ cm}$ em ambas as extremidades e centro a $X=2,35\\text{ m}$), mantendo o sofá centrado no tapete em $Z$ com margens de $35\\text{ cm}$ a Norte e a Sul. Todas as animações do sofá (baú da chaise e extensão da cama) funcionam exclusivamente por clique direto no modelo 3D.
  * **Móvel Consola / Aparador de Apoio Atrás do Sofá:** Consola elegante em folha de freixo escuro (a condizer com o móvel de TV e a mesa Nuveta) com **18 cm de profundidade** ($X=4,52\\text{ a }4,70\\text{ m}$) e **3,00 m de comprimento** ($Z=10,75\\text{ a }13,75\\text{ m}$, idêntico ao comprimento do sofá), instalada encostada à parede Este imediatamente atrás do sofá, à altura de $70\\text{ cm}$ (alinhada com a estrutura posterior do sofá). Equipada com prateleira inferior de apoio e elementos decorativos (candeeiro nórdico, livros de arte e jarra cerâmica contemporânea).'''

assert target in text, "target not found in dossier"
text = text.replace(target, replacement, 1)

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Dossier updated successfully!")
