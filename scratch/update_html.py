import re

with open('comparador_credito.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Add IDs to dynamic parts of Santander Card
santander_old = """            <!-- Prestações Santander -->
            <div class="bg-slate-950/60 rounded-xl p-4 border border-slate-800/80 space-y-2">
              <div class="flex justify-between items-center text-sm">
                <span class="text-slate-400">Prestação Anos 1 a 3 (Fixa 2,75%):</span>
                <span class="font-bold text-white font-mono text-base">1.134,30 €</span>
              </div>
              <div class="flex justify-between items-center text-sm">
                <span class="text-slate-400">Seguros Iniciais (Mês 1):</span>
                <span class="font-mono text-slate-300">~69,69 €</span>
              </div>
              <div class="border-t border-slate-800 pt-2 flex justify-between items-center text-sm">
                <span class="text-slate-300 font-medium">Esforço Mensal Inicial Total:</span>
                <span class="font-bold text-white font-mono text-base">~1.203,99 €</span>
              </div>
              <div class="border-t border-slate-800/60 pt-2 flex justify-between items-center text-xs text-slate-400">
                <span>Prestação a partir do Ano 4 (Variável Euribor 6M):</span>
                <span class="font-mono font-bold text-amber-400">1.255,12 € (+121 €)</span>
              </div>
            </div>"""

santander_new = """            <!-- Prestações Santander -->
            <div class="bg-slate-950/60 rounded-xl p-4 border border-slate-800/80 space-y-2">
              <div class="flex justify-between items-center text-sm">
                <span class="text-slate-400">Prestação Anos 1 a 3 (Fixa 2,75%):</span>
                <span class="font-bold text-white font-mono text-base" id="card-sant-prestacao">1.134,30 €</span>
              </div>
              <div class="flex justify-between items-center text-sm">
                <span class="text-slate-400" id="card-sant-seguro-lbl">Seguros Iniciais (Aegon):</span>
                <span class="font-mono text-slate-300" id="card-sant-seguro-val">~69,69 €</span>
              </div>
              <div class="border-t border-slate-800 pt-2 flex justify-between items-center text-sm">
                <span class="text-slate-300 font-medium">Esforço Mensal Inicial Total:</span>
                <span class="font-bold text-white font-mono text-base" id="card-sant-esforco-val">~1.203,99 €</span>
              </div>
              <div class="border-t border-slate-800/60 pt-2 flex justify-between items-center text-xs text-slate-400">
                <span id="card-sant-var-lbl">Prestação a partir do Ano 4 (Euribor 6M):</span>
                <span class="font-mono font-bold text-amber-400" id="card-sant-var-val">1.255,12 € (+121 €)</span>
              </div>
              <div id="card-sant-alert-ext" class="hidden text-[11px] p-2 rounded-lg bg-amber-500/10 border border-amber-500/30 text-amber-300 mt-2">
                ⚠️ <strong>Atenção no Santander:</strong> O banco exige seguros na Aegon para bonificar o spread. Se agravar o spread em +0,40% por tirar o seguro de vida, a prestação sobe para 1.332 €, anulando a poupança do seguro!
              </div>
            </div>"""

html = html.replace(santander_old, santander_new)

# 2. Add IDs to dynamic parts of Santander Footer
sant_footer_old = """          <div class="mt-6 pt-4 border-t border-slate-800 flex items-center justify-between">
            <div>
              <span class="text-[11px] text-slate-500 uppercase tracking-wider block">MTIC Global (40 Anos)</span>
              <span class="text-xl font-black text-white font-mono">675.443,77 €</span>
            </div>
            <div class="text-right">
              <span class="text-[11px] text-slate-500 uppercase tracking-wider block">TAEG Contratada</span>
              <span class="text-lg font-bold text-red-400 font-mono">4,10%</span>
            </div>
          </div>"""

sant_footer_new = """          <div class="mt-6 pt-4 border-t border-slate-800 flex items-center justify-between">
            <div>
              <span class="text-[11px] text-slate-500 uppercase tracking-wider block" id="card-sant-mtic-lbl">MTIC Global (40 Anos)</span>
              <span class="text-xl font-black text-white font-mono" id="card-sant-mtic-val">675.443,77 €</span>
            </div>
            <div class="text-right">
              <span class="text-[11px] text-slate-500 uppercase tracking-wider block">TAEG Contratada</span>
              <span class="text-lg font-bold text-red-400 font-mono" id="card-sant-taeg-val">4,10%</span>
            </div>
          </div>"""

html = html.replace(sant_footer_old, sant_footer_new)

# 3. Add IDs to dynamic parts of Montepio Card
montepio_old = """            <!-- Prestações Montepio -->
            <div class="bg-slate-950/60 rounded-xl p-4 border border-slate-800/80 space-y-2">
              <div class="flex justify-between items-center text-sm">
                <span class="text-slate-400">Prestação Nominal (Taxa 3,20%):</span>
                <span class="text-slate-300 font-mono">1.219,70 €</span>
              </div>
              <div class="flex justify-between items-center text-sm text-emerald-400 font-medium">
                <span>Devolução Mensal de Spread:</span>
                <span class="font-mono font-bold">-137,50 € / mês</span>
              </div>
              <div class="border-t border-slate-800 pt-2 flex justify-between items-center text-sm">
                <span class="text-white font-bold">Prestação Líquida Efetiva (Anos 1-2):</span>
                <span class="font-bold text-emerald-400 font-mono text-base">1.082,20 €</span>
              </div>
              <div class="flex justify-between items-center text-xs text-slate-400">
                <span>Seguros Iniciais + Conta (Mês 1):</span>
                <span class="font-mono text-slate-300">~62,62 €</span>
              </div>
              <div class="border-t border-slate-800/60 pt-2 flex justify-between items-center text-xs text-slate-300 font-medium">
                <span>Esforço Mensal Líquido Real Inicial:</span>
                <span class="font-bold text-emerald-400 font-mono">~1.144,82 €</span>
              </div>
              <div class="border-t border-slate-800/60 pt-2 flex justify-between items-center text-xs text-slate-400">
                <span>Prestação a partir do Ano 3 (Euribor 3M 2,635% + 0,50%):</span>
                <span class="font-mono font-bold text-blue-400">1.219,70 €</span>
              </div>
            </div>"""

montepio_new = """            <!-- Prestações Montepio -->
            <div class="bg-slate-950/60 rounded-xl p-4 border border-slate-800/80 space-y-2">
              <div class="flex justify-between items-center text-sm">
                <span class="text-slate-400">Prestação Nominal (Taxa 3,20%):</span>
                <span class="text-slate-300 font-mono">1.219,70 €</span>
              </div>
              <div class="flex justify-between items-center text-sm text-emerald-400 font-medium">
                <span>Devolução Mensal de Spread:</span>
                <span class="font-mono font-bold">-137,50 € / mês</span>
              </div>
              <div class="border-t border-slate-800 pt-2 flex justify-between items-center text-sm">
                <span class="text-white font-bold">Prestação Líquida Efetiva (Anos 1-2):</span>
                <span class="font-bold text-emerald-400 font-mono text-base">1.082,20 €</span>
              </div>
              <div class="flex justify-between items-center text-xs text-slate-400">
                <span id="card-mont-seguro-lbl">Seguros Iniciais + Conta (Mês 1):</span>
                <span class="font-mono text-slate-300" id="card-mont-seguro-val">~62,62 €</span>
              </div>
              <div class="border-t border-slate-800/60 pt-2 flex justify-between items-center text-xs text-slate-300 font-medium">
                <span>Esforço Mensal Líquido Real Inicial:</span>
                <span class="font-bold text-emerald-400 font-mono text-base" id="card-mont-esforco-val">~1.144,82 €</span>
              </div>
              <div class="border-t border-slate-800/60 pt-2 flex justify-between items-center text-xs text-slate-400">
                <span>Prestação a partir do Ano 3 (Euribor 3M + 0,50%):</span>
                <span class="font-mono font-bold text-blue-400" id="card-mont-var-val">1.219,70 €</span>
              </div>
              <div id="card-mont-alert-ext" class="hidden text-[11px] p-2 rounded-lg bg-emerald-500/10 border border-emerald-500/30 text-emerald-300 mt-2">
                ✅ <strong>Garantia 100% no Montepio:</strong> Spread de 0,50% mantido sem qualquer penalização (cumpre com Quota Mutualista de 2 €/mês). Poupa 23.300 € face ao próprio Montepio!
              </div>
            </div>"""

html = html.replace(montepio_old, montepio_new)

# 4. Add IDs to Montepio Footer
mont_footer_old = """          <div class="mt-6 pt-4 border-t border-slate-800 flex items-center justify-between">
            <div>
              <span class="text-[11px] text-slate-500 uppercase tracking-wider block">MTIC Líquido Real</span>
              <span class="text-xl font-black text-emerald-400 font-mono">636.089,22 €</span>
              <span class="text-[10px] text-emerald-500 block">Poupança total: ~39.354 €</span>
            </div>
            <div class="text-right">
              <span class="text-[11px] text-slate-500 uppercase tracking-wider block">TAEG Contratada</span>
              <span class="text-lg font-bold text-emerald-400 font-mono">3,80%</span>
            </div>
          </div>"""

mont_footer_new = """          <div class="mt-6 pt-4 border-t border-slate-800 flex items-center justify-between">
            <div>
              <span class="text-[11px] text-slate-500 uppercase tracking-wider block" id="card-mont-mtic-lbl">MTIC Líquido Real</span>
              <span class="text-xl font-black text-emerald-400 font-mono" id="card-mont-mtic-val">636.089,22 €</span>
              <span class="text-[10px] text-emerald-500 block font-bold" id="card-mont-poup-val">Poupança total: ~39.354 €</span>
            </div>
            <div class="text-right">
              <span class="text-[11px] text-slate-500 uppercase tracking-wider block">TAEG Contratada</span>
              <span class="text-lg font-bold text-emerald-400 font-mono" id="card-mont-taeg-val">3,80%</span>
            </div>
          </div>"""

html = html.replace(mont_footer_old, mont_footer_new)

# 5. Insert Toggle Banner at top of tab-comparativo if not already there
toggle_banner = """      <!-- BANNER DE CONTROLO DO CENÁRIO SEGURO EXTERNO -->
      <div class="bg-gradient-to-r from-emerald-950/80 via-slate-900 to-blue-950/80 border-2 border-emerald-500/50 rounded-2xl p-4 sm:p-5 flex flex-col md:flex-row items-start md:items-center justify-between gap-4 shadow-xl">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-xl bg-emerald-500/20 text-emerald-400 flex items-center justify-center text-xl shrink-0 border border-emerald-500/30">
            💡
          </div>
          <div>
            <div class="flex items-center gap-2">
              <h4 class="text-sm sm:text-base font-bold text-white">Cenário Especial: Seguro de Vida Externo a 30,00 € / mês (Hugo + Inês)</h4>
              <span class="text-[10px] font-bold px-2 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">Proposta Concreta</span>
            </div>
            <p class="text-xs text-slate-300">Ative este cenário para ver a prestação real, a proteção contra o spread e o novo MTIC com seguro de vida a 30 €/mês para o casal.</p>
          </div>
        </div>
        <div class="flex items-center gap-3 shrink-0">
          <label class="relative inline-flex items-center cursor-pointer">
            <input type="checkbox" id="toggle-seguro-externo" class="sr-only peer" onchange="toggleSeguroExterno(this.checked)">
            <div class="w-11 h-6 bg-slate-700 peer-focus:outline-none rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-slate-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-emerald-500"></div>
            <span id="label-toggle-externo" class="ml-3 text-xs font-bold text-slate-200">Ativar Cenário 30 €/mês</span>
          </label>
        </div>
      </div>
"""

if 'id="toggle-seguro-externo"' not in html:
    html = html.replace(
        '<div id="tab-comparativo" class="tab-content space-y-6">\n\n      <!-- CARDS LADO A LADO -->',
        '<div id="tab-comparativo" class="tab-content space-y-6">\n' + toggle_banner + '\n      <!-- CARDS LADO A LADO -->'
    )

# 6. Add dedicated comparative section on Seguro 30€/mês in Tab 1 right after the table
section_30euro_tab1 = """      <!-- DESTAQUE COMPARATIVO: CENÁRIO SEGURO A 30€/MÊS -->
      <div class="bg-gradient-to-r from-slate-900 via-emerald-950/40 to-slate-900 border border-emerald-500/30 rounded-2xl p-6 shadow-xl">
        <div class="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 mb-4 pb-4 border-b border-slate-800">
          <div>
            <div class="flex items-center gap-2">
              <span class="text-base font-bold text-white">Impacto da Proposta Externa a 30,00 € / Mês para Ambos</span>
              <span class="text-xs px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/30 font-semibold">Análise aprofundada</span>
            </div>
            <p class="text-xs text-slate-400 mt-1">Confronto direto: Manter o seguro no banco vs Contratar a apólice externa de 30 €/mês para o Hugo e a Inês.</p>
          </div>
          <div class="text-right">
            <span class="text-xs text-slate-400 block">Poupança Mensal no Seguro</span>
            <span class="text-lg font-black text-emerald-400 font-mono">~50 € a 90 € / mês</span>
          </div>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">

          <!-- Bloco Montepio com Seguro 30€ -->
          <div class="bg-slate-950 p-5 rounded-xl border-2 border-emerald-500/40 space-y-3">
            <div class="flex justify-between items-center">
              <span class="text-xs font-bold px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">Cenário Ideal • 100% Seguro</span>
              <span class="text-xs font-mono text-emerald-400 font-bold">MONTEPIO + SEGURO 30€</span>
            </div>
            <h4 class="text-sm font-bold text-white">Banco Montepio com Seguro Externo (30 €/mês)</h4>
            <p class="text-xs text-slate-300">
              O Montepio exige 4 de 6 produtos. O seguro de vida da Lusitania é substituído pela Quota de Associado Mutualista (24 €/ano = 2 €/mês). <strong>O spread bonificado de 0,50% mantém-se rigorosamente intocado!</strong>
            </p>
            <div class="space-y-1.5 text-xs text-slate-300 pt-2 border-t border-slate-800">
              <div class="flex justify-between">
                <span class="text-slate-400">Prestação Líquida Anos 1 e 2:</span>
                <span class="font-mono font-bold text-emerald-400">1.082,20 € / mês</span>
              </div>
              <div class="flex justify-between">
                <span class="text-slate-400">MR Lusitania (18,35€) + Vida Ext (30€) + DO (5,41€) + Quota (2€):</span>
                <span class="font-mono text-slate-300">55,76 € / mês</span>
              </div>
              <div class="flex justify-between font-bold border-t border-slate-800/80 pt-1 text-white">
                <span>Desembolso Mensal Líquido Real (Anos 1-2):</span>
                <span class="font-mono text-emerald-400">1.137,96 € / mês</span>
              </div>
              <div class="flex justify-between text-slate-400">
                <span>Desembolso Mensal a partir do Ano 3:</span>
                <span class="font-mono text-blue-400 font-semibold">1.275,46 € / mês</span>
              </div>
              <div class="flex justify-between border-t border-slate-800 pt-2">
                <span class="text-slate-400">MTIC Líquido Final Estimado:</span>
                <span class="font-mono font-black text-emerald-400 text-sm">~612.786 €</span>
              </div>
            </div>
            <div class="bg-emerald-950/60 p-2.5 rounded-lg border border-emerald-500/30 text-xs text-emerald-300 text-center font-bold">
              🎉 Poupança brutal de ~62.658 € face ao Santander original!
            </div>
          </div>

          <!-- Bloco Santander com Seguro 30€ -->
          <div class="bg-slate-950 p-5 rounded-xl border border-slate-800 space-y-3">
            <div class="flex justify-between items-center">
              <span class="text-xs font-bold px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 border border-amber-500/30">Cenário Condicionado a Negociação</span>
              <span class="text-xs font-mono text-slate-400">SANTANDER + SEGURO 30€</span>
            </div>
            <h4 class="text-sm font-bold text-white">Banco Santander com Seguro Externo (30 €/mês)</h4>
            <p class="text-xs text-slate-300">
              O Santander exige expressamente "manutenção dos seguros obrigatórios no banco" para ter a taxa de 2,75% e spread 0,50%. Retirar o seguro de vida sem autorização tem alto risco de penalização.
            </p>
            <div class="space-y-1.5 text-xs text-slate-300 pt-2 border-t border-slate-800">
              <div class="flex justify-between">
                <span class="text-slate-400">Cenário A: Se Santander autorizar s/ penalizar spread:</span>
                <span class="font-mono font-bold text-white">1.197,75 € / mês (Anos 1-3)</span>
              </div>
              <div class="flex justify-between">
                <span class="text-slate-400">Cenário B: Se Santander penalizar spread (+0,40%):</span>
                <span class="font-mono font-bold text-amber-400">1.396,25 € / mês (+77 € de juros)</span>
              </div>
              <div class="flex justify-between">
                <span class="text-slate-400">Cenário C: Se aplicar spread base (1,90%):</span>
                <span class="font-mono font-bold text-red-400">1.614,19 € / mês (+295 € de juros)</span>
              </div>
              <div class="flex justify-between border-t border-slate-800 pt-2">
                <span class="text-slate-400">MTIC no Melhor Cenário (A):</span>
                <span class="font-mono font-bold text-slate-200">~631.844 €</span>
              </div>
            </div>
            <div class="bg-amber-950/60 p-2.5 rounded-lg border border-amber-500/30 text-xs text-amber-300 text-center">
              ⚠️ <strong>Conclusão:</strong> Só compensa no Santander se o gestor der garantia escrita de que mantém a taxa de 2,75% e o spread de 0,50%!
            </div>
          </div>

        </div>
      </div>
"""

html = html.replace(
    '      <!-- TABELA COMPARATIVA COMPLETA DE PARÂMETROS -->',
    section_30euro_tab1 + '\n      <!-- TABELA COMPARATIVA COMPLETA DE PARÂMETROS -->'
)

# 7. Add dedicated section in Tab 2 on the 30€ quote
section_30euro_tab2 = """      <!-- CARD DA COTAÇÃO ESPECÍFICA DE 30€/MÊS -->
      <div class="bg-gradient-to-r from-emerald-950/80 via-slate-900 to-slate-900 border-2 border-emerald-500/40 rounded-2xl p-6 space-y-4">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-3">
            <span class="p-2 rounded-xl bg-emerald-500/20 text-emerald-400 font-bold text-xl">🎯</span>
            <div>
              <h4 class="text-base font-bold text-white">Análise da Proposta Concreta: Seguro de Vida a 30,00 € / Mês para Ambos</h4>
              <p class="text-xs text-slate-400">Titulares: Hugo (28 anos) + Inês (27 anos) • Capital: 330.000 € decrescente</p>
            </div>
          </div>
          <span class="px-3 py-1 rounded-full text-xs font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
            Excelente Cotação de Mercado
          </span>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 text-xs">
          <div class="bg-slate-950 p-4 rounded-xl border border-slate-800">
            <span class="text-slate-400 block mb-1">Custo Médio no Montepio (Lusitania)</span>
            <span class="text-base font-bold text-slate-300 font-mono">80,12 € / mês</span>
            <span class="text-[10px] text-slate-500 block mt-1">~961 € / ano</span>
          </div>
          <div class="bg-slate-950 p-4 rounded-xl border border-slate-800">
            <span class="text-slate-400 block mb-1">Custo Médio no Santander (Aegon)</span>
            <span class="text-base font-bold text-red-400 font-mono">120,87 € / mês</span>
            <span class="text-[10px] text-slate-500 block mt-1">~1.450 € / ano</span>
          </div>
          <div class="bg-slate-950 p-4 rounded-xl border border-emerald-500/40">
            <span class="text-emerald-400 font-bold block mb-1">A Proposta Externa Obtida</span>
            <span class="text-lg font-black text-emerald-400 font-mono">30,00 € / mês</span>
            <span class="text-[10px] text-emerald-500 block mt-1">Apenas 360 € / ano (ambos!)</span>
          </div>
        </div>

        <div class="bg-slate-950/80 rounded-xl p-4 border border-slate-800 space-y-2 text-xs text-slate-300">
          <p>
            <strong>Recomendações cruciais antes de assinar esta apólice de 30 €:</strong>
          </p>
          <ul class="list-disc list-inside space-y-1 text-slate-400">
            <li><strong class="text-white">Confirmar se é ITP a 60% ou 65%:</strong> Garanta que a apólice tem cobertura de <em>Invalidez Total e Permanente (ITP)</em> e não apenas <em>Invalidez Absoluta e Definitiva (IAD)</em>. Se tiver ITP 60% ou 65% a 30 €/mês para o casal, é uma proposta de topo absoluto!</li>
            <li><strong class="text-white">Capital Decrescente e Idade Limite:</strong> Certifique-se de que a cobertura de ITP é válida pelo menos até aos 65 ou 67 anos e que o capital segue a amortização do empréstimo.</li>
            <li><strong class="text-white">Banco como Credor Hipotecário:</strong> Solicite à seguradora o certificado com os direitos de credor hipotecário em nome do banco antes da escritura.</li>
          </ul>
        </div>
      </div>
"""

html = html.replace(
    '      <!-- POUPANÇA COMPARADA ESTIMADA -->',
    section_30euro_tab2 + '\n      <!-- POUPANÇA COMPARADA ESTIMADA -->'
)

# 8. Add checkbox in Tab 3 Simulator
sim_check_html = """          <div class="md:col-span-3 flex items-center gap-3 p-3 rounded-xl bg-slate-950 border border-slate-800">
            <label class="flex items-center gap-2.5 text-xs font-semibold text-slate-200 cursor-pointer">
              <input type="checkbox" id="sim-use-externo" class="rounded w-4 h-4 accent-emerald-500 cursor-pointer" onchange="recalcSimulator()">
              <span>Aplicar Cenário de Seguro de Vida Externo a <strong>30,00 € / mês</strong> para Ambos</span>
            </label>
            <span class="text-[10px] text-slate-400 hidden sm:inline">(Ajusta seguros do Montepio para 55,76 € e Santander para 63,45 €)</span>
          </div>"""

html = html.replace(
    '        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">',
    '        <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">\n' + sim_check_html
)

# 9. Update JavaScript functions
js_update = """    let isSeguroExternoActive = false;

    function toggleSeguroExterno(checked) {
      isSeguroExternoActive = checked;
      const chk = document.getElementById('toggle-seguro-externo');
      if (chk) chk.checked = checked;
      const lbl = document.getElementById('label-toggle-externo');
      if (lbl) lbl.innerText = checked ? 'Seguro a 30 €/mês ATIVADO' : 'Ativar Seguro a 30 €/mês';

      // Sincronizar com simulador
      const simChk = document.getElementById('sim-use-externo');
      if (simChk) { simChk.checked = checked; }

      // Atualizar Card Santander
      const santSegLbl = document.getElementById('card-sant-seguro-lbl');
      const santSegVal = document.getElementById('card-sant-seguro-val');
      const santEsfVal = document.getElementById('card-sant-esforco-val');
      const santVarVal = document.getElementById('card-sant-var-val');
      const santAlert = document.getElementById('card-sant-alert-ext');
      const santMticVal = document.getElementById('card-sant-mtic-val');
      const santMticLbl = document.getElementById('card-sant-mtic-lbl');

      if (checked) {
        if (santSegLbl) santSegLbl.innerText = 'Seguros (MR Aegon 33€ + Vida Ext 30€):';
        if (santSegVal) santSegVal.innerText = '63,45 €';
        if (santEsfVal) santEsfVal.innerText = '~1.197,75 €';
        if (santVarVal) santVarVal.innerText = '1.255,12 € (+63€ = 1.318€ se spread 0,5%)';
        if (santAlert) santAlert.classList.remove('hidden');
        if (santMticLbl) santMticLbl.innerText = 'MTIC Estimado c/ Vida Ext (se s/ penalização)';
        if (santMticVal) santMticVal.innerText = '~631.844 €';
      } else {
        if (santSegLbl) santSegLbl.innerText = 'Seguros Iniciais (Aegon):';
        if (santSegVal) santSegVal.innerText = '~69,69 €';
        if (santEsfVal) santEsfVal.innerText = '~1.203,99 €';
        if (santVarVal) santVarVal.innerText = '1.255,12 € (+121 €)';
        if (santAlert) santAlert.classList.add('hidden');
        if (santMticLbl) santMticLbl.innerText = 'MTIC Global (40 Anos)';
        if (santMticVal) santMticVal.innerText = '675.443,77 €';
      }

      // Atualizar Card Montepio
      const montSegLbl = document.getElementById('card-mont-seguro-lbl');
      const montSegVal = document.getElementById('card-mont-seguro-val');
      const montEsfVal = document.getElementById('card-mont-esforco-val');
      const montVarVal = document.getElementById('card-mont-var-val');
      const montAlert = document.getElementById('card-mont-alert-ext');
      const montMticVal = document.getElementById('card-mont-mtic-val');
      const montPoupVal = document.getElementById('card-mont-poup-val');

      if (checked) {
        if (montSegLbl) montSegLbl.innerText = 'MR Lusitania + Vida Ext (30€) + DO + Quota:';
        if (montSegVal) montSegVal.innerText = '55,76 €';
        if (montEsfVal) montEsfVal.innerText = '1.137,96 € (Líquido Anos 1-2)';
        if (montVarVal) montVarVal.innerText = '1.219,70 € (+56€ = 1.275,46€ Ano 3+)';
        if (montAlert) montAlert.classList.remove('hidden');
        if (montMticVal) montMticVal.innerText = '~612.786 €';
        if (montPoupVal) montPoupVal.innerText = 'Poupança Total: ~62.658 € vs Santander orig.!';
      } else {
        if (montSegLbl) montSegLbl.innerText = 'Seguros Iniciais + Conta (Mês 1):';
        if (montSegVal) montSegVal.innerText = '~62,62 €';
        if (montEsfVal) montEsfVal.innerText = '~1.144,82 €';
        if (montVarVal) montVarVal.innerText = '1.219,70 €';
        if (montAlert) montAlert.classList.add('hidden');
        if (montMticVal) montMticVal.innerText = '636.089,22 €';
        if (montPoupVal) montPoupVal.innerText = 'Poupança total: ~39.354 €';
      }

      recalcSimulator();
    }

    // Função de cálculo de prestação francesa (PMT)
    function pmt(rate, nper, pv) {
      if (rate === 0) return -(pv / nper);
      const pvif = Math.pow(1 + rate, nper);
      return -(rate * pv * pvif) / (pvif - 1);
    }

    function recalcSimulator() {
      const capital = parseFloat(document.getElementById('sim-capital').value) || 330000;
      const meses = parseInt(document.getElementById('sim-meses').value) || 480;
      const euriborBase = parseFloat(document.getElementById('sim-euribor').value) || 2.65;
      const useExterno = document.getElementById('sim-use-externo') ? document.getElementById('sim-use-externo').checked : isSeguroExternoActive;

      document.getElementById('label-euribor').innerText = euriborBase.toFixed(2).replace('.', ',') + ' %';

      // Santander: Euribor 6M (~ EuriborBase + 0.20%) + spread 0.50%
      const euribor6M = euriborBase + 0.20;
      const tanSantander = euribor6M + 0.50;
      const rSant = (tanSantander / 100) / 12;
      const prestacaoSant = Math.abs(pmt(rSant, meses, capital));
      const segurosSant = useExterno ? 63.45 : 154.25;
      const totalSant = prestacaoSant + segurosSant;

      // Montepio: Euribor 3M (~ EuriborBase) + spread 0.50%
      const euribor3M = euriborBase;
      const tanMontepio = euribor3M + 0.50;
      const rMont = (tanMontepio / 100) / 12;
      const prestacaoMont = Math.abs(pmt(rMont, meses, capital));
      const segurosMont = useExterno ? 55.76 : 98.47;
      const totalMont = prestacaoMont + segurosMont;

      const diff = totalSant - totalMont;

      document.getElementById('res-santander-tan').innerText = tanSantander.toFixed(3).replace('.', ',') + ' %';
      document.getElementById('res-santander-prestacao').innerText = prestacaoSant.toFixed(2).replace('.', ',') + ' €';
      document.getElementById('res-santander-total').innerText = '~' + totalSant.toFixed(2).replace('.', ',') + ' €';

      document.getElementById('res-montepio-tan').innerText = tanMontepio.toFixed(3).replace('.', ',') + ' %';
      document.getElementById('res-montepio-prestacao').innerText = prestacaoMont.toFixed(2).replace('.', ',') + ' €';
      document.getElementById('res-montepio-total').innerText = '~' + totalMont.toFixed(2).replace('.', ',') + ' €';

      document.getElementById('res-diff').innerText = '~' + diff.toFixed(2).replace('.', ',') + ' € / mês a favor do Montepio';
    }"""

old_js_block = """    // Função de cálculo de prestação francesa (PMT)
    function pmt(rate, nper, pv) {
      if (rate === 0) return -(pv / nper);
      const pvif = Math.pow(1 + rate, nper);
      return -(rate * pv * pvif) / (pvif - 1);
    }

    function recalcSimulator() {
      const capital = parseFloat(document.getElementById('sim-capital').value) || 330000;
      const meses = parseInt(document.getElementById('sim-meses').value) || 480;
      const euriborBase = parseFloat(document.getElementById('sim-euribor').value) || 2.65;

      document.getElementById('label-euribor').innerText = euriborBase.toFixed(2).replace('.', ',') + ' %';

      // Santander: Euribor 6M (~ EuriborBase + 0.20%) + spread 0.50%
      const euribor6M = euriborBase + 0.20;
      const tanSantander = euribor6M + 0.50;
      const rSant = (tanSantander / 100) / 12;
      const prestacaoSant = Math.abs(pmt(rSant, meses, capital));
      const segurosSant = 154.25;
      const totalSant = prestacaoSant + segurosSant;

      // Montepio: Euribor 3M (~ EuriborBase) + spread 0.50%
      const euribor3M = euriborBase;
      const tanMontepio = euribor3M + 0.50;
      const rMont = (tanMontepio / 100) / 12;
      const prestacaoMont = Math.abs(pmt(rMont, meses, capital));
      const segurosMont = 98.47;
      const totalMont = prestacaoMont + segurosMont;

      const diff = totalSant - totalMont;

      document.getElementById('res-santander-tan').innerText = tanSantander.toFixed(3).replace('.', ',') + ' %';
      document.getElementById('res-santander-prestacao').innerText = prestacaoSant.toFixed(2).replace('.', ',') + ' €';
      document.getElementById('res-santander-total').innerText = '~' + totalSant.toFixed(2).replace('.', ',') + ' €';

      document.getElementById('res-montepio-tan').innerText = tanMontepio.toFixed(3).replace('.', ',') + ' %';
      document.getElementById('res-montepio-prestacao').innerText = prestacaoMont.toFixed(2).replace('.', ',') + ' €';
      document.getElementById('res-montepio-total').innerText = '~' + totalMont.toFixed(2).replace('.', ',') + ' €';

      document.getElementById('res-diff').innerText = '~' + diff.toFixed(2).replace('.', ',') + ' € / mês a favor do Montepio';
    }"""

html = html.replace(old_js_block, js_update)

with open('comparador_credito.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Updated comparador_credito.html successfully!')
