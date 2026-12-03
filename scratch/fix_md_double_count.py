with open(r'Credito\Analise_Comparativa_Santander_vs_Montepio.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Update MTIC and text
text = text.replace(
    '* **Poupança Global (MTIC Líquido):** O Montepio gera uma poupança total estimada de **~39.354 €** ao longo dos 40 anos face ao Santander.',
    '* **Poupança Global (MTIC):** O Montepio gera uma poupança total contratada de **36.094,39 €** ao longo dos 40 anos face ao Santander (639.349,38 € vs 675.443,77 €).'
)

text = text.replace(
    '| **MTIC Global Contratado** | **675.443,77 €** | **639.349,38 €** | **Montepio** (-36.094,39 €) |\n| **MTIC Líquido (abatendo devolução)**| **675.443,77 €** | **636.089,22 €** | **Montepio** (**-39.354,55 € de poupança total**) |',
    '| **MTIC Global Contratado (Quadro A FINE)** | **675.443,77 €** | **639.349,38 €** | **Montepio poupa 36.094,39 €** |'
)

text = text.replace(
    'Mais de 60% da poupança global do Montepio (23.645 € dos 39.354 € totais)',
    'Mais de 65% da poupança global do Montepio (23.645 € dos 36.094 € totais)'
)

text = text.replace(
    'menos 39.350 € de custo total',
    'menos 36.094 € de custo total no MTIC'
)

text = text.replace('~612.786 €', '~616.250 €')
text = text.replace('~62.658 €', '~59.193 €')
text = text.replace('~23.303 €', '~23.098 €')

# Clarify the 3.260€ strictly on fixed rate
text = text.replace(
    '* O Montepio devolve **137,50 €/mês em dinheiro vivo** na conta à ordem durante os 24 meses de taxa fixa (**total de 3.260,16 €**).',
    '* **Devolução de Spread (Exclusiva da Taxa Fixa):** O Montepio devolve **137,50 €/mês em dinheiro vivo** na conta à ordem durante os primeiros 24 meses (**total de 3.260,16 €**), reduzindo a prestação fixa real para **1.082,20 €/mês** (sem duplicações no MTIC global).'
)

with open(r'Credito\Analise_Comparativa_Santander_vs_Montepio.md', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated Credito/Analise_Comparativa_Santander_vs_Montepio.md successfully!')
