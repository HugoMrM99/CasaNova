import re

with open('comparador_credito.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Update Header badge and Banner
html = html.replace(
    'Veredito: Montepio Vence por ~39.354 €',
    'Veredito: Montepio Vence por 36.094 €'
)

html = html.replace(
    'poupança líquida de ~39.354 €',
    'poupança no MTIC de 36.094 €'
)

html = html.replace(
    """          <div class="bg-slate-900/80 border border-slate-800 rounded-xl p-3 text-center">
            <span class="text-xs text-slate-400 block">Poupança MTIC Líquido</span>
            <span class="text-lg font-black text-emerald-400">~39.354 €</span>
          </div>""",
    """          <div class="bg-slate-900/80 border border-slate-800 rounded-xl p-3 text-center">
            <span class="text-xs text-slate-400 block">Poupança MTIC (FINE)</span>
            <span class="text-lg font-black text-emerald-400">36.094 €</span>
          </div>"""
)

html = html.replace(
    """          <div class="bg-slate-900/80 border border-slate-800 rounded-xl p-3 text-center">
            <span class="text-xs text-slate-400 block">Reembolso Spread</span>
            <span class="text-lg font-black text-blue-400">3.260 € <span class="text-xs font-normal text-slate-400">(dinheiro)</span></span>
          </div>""",
    """          <div class="bg-slate-900/80 border border-slate-800 rounded-xl p-3 text-center">
            <span class="text-xs text-slate-400 block">Devolução Spread (Taxa Fixa)</span>
            <span class="text-lg font-black text-blue-400">137,50 €/mês <span class="text-xs font-normal text-slate-400">(3.260 € nos 2 anos)</span></span>
          </div>"""
)

# 2. Update Montepio Card in Tab 1
html = html.replace(
    """              <span class="text-[11px] text-slate-500 uppercase tracking-wider block" id="card-mont-mtic-lbl">MTIC Líquido Real</span>
              <span class="text-xl font-black text-emerald-400 font-mono" id="card-mont-mtic-val">636.089,22 €</span>
              <span class="text-[10px] text-emerald-500 block font-bold" id="card-mont-poup-val">Poupança total: ~39.354 €</span>""",
    """              <span class="text-[11px] text-slate-500 uppercase tracking-wider block" id="card-mont-mtic-lbl">MTIC Contratado (FINE)</span>
              <span class="text-xl font-black text-emerald-400 font-mono" id="card-mont-mtic-val">639.349,38 €</span>
              <span class="text-[10px] text-emerald-500 block font-bold" id="card-mont-poup-val">Poupança total: 36.094,39 €</span>"""
)

html = html.replace(
    'Poupança total: ~39.354 €',
    'Poupança total: 36.094,39 €'
)

# 3. Update Table Row for MTIC in Tab 1
html = html.replace(
    """              <tr class="bg-slate-950 font-semibold text-white">
                <td class="py-4 px-4 text-sm">MTIC Líquido Efetivo (Total a Pagar)</td>
                <td class="py-4 px-4 font-mono text-base text-red-300">675.443,77 €</td>
                <td class="py-4 px-4 font-mono text-base text-emerald-400">636.089,22 €</td>
                <td class="py-4 px-4 font-bold text-emerald-400 text-sm">Montepio Poupa 39.354,55 €</td>
              </tr>""",
    """              <tr class="bg-slate-950 font-semibold text-white">
                <td class="py-4 px-4 text-sm">MTIC Contratado Oficial (Quadro A da FINE)</td>
                <td class="py-4 px-4 font-mono text-base text-red-300">675.443,77 €</td>
                <td class="py-4 px-4 font-mono text-base text-emerald-400">639.349,38 €</td>
                <td class="py-4 px-4 font-bold text-emerald-400 text-sm">Montepio Poupa 36.094,39 €</td>
              </tr>"""
)

# 4. Update the 30€ scenario calculations in Tab 1
html = html.replace('~612.786 €', '~616.250 €')
html = html.replace('~62.658 €', '~59.193 €')

# 5. Clarify the explanation of 3260€ in Tab 1
clarification_note = """            <p class="text-xs text-slate-300">
              O Montepio exige 4 de 6 produtos. O seguro de vida da Lusitania é substituído pela Quota de Associado Mutualista (24 €/ano = 2 €/mês). <strong>O spread bonificado de 0,50% mantém-se intocado.</strong> A devolução de spread de 137,50 €/mês (3.260 € nos 2 anos) é aplicada estritamente no período de taxa fixa, reduzindo o esforço mensal real para 1.082,20 € (sem duplicação no MTIC).
            </p>"""

html = re.sub(
    r'<p class="text-xs text-slate-300">\s*O Montepio exige 4 de 6 produtos\..*?intocado!.*?</p>',
    clarification_note,
    html,
    flags=re.DOTALL
)

# 6. Update JavaScript toggleSeguroExterno function
js_old = """      // Atualizar Card Montepio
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
      }"""

js_new = """      // Atualizar Card Montepio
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
        if (montEsfVal) montEsfVal.innerText = '1.137,96 € (Líquido Anos 1-2 c/ devolução)';
        if (montVarVal) montVarVal.innerText = '1.219,70 € (+56€ = 1.275,46€ Ano 3+)';
        if (montAlert) montAlert.classList.remove('hidden');
        if (montMticVal) montMticVal.innerText = '~616.250 €';
        if (montPoupVal) montPoupVal.innerText = 'Poupança Total: ~59.193 € vs Santander orig.!';
      } else {
        if (montSegLbl) montSegLbl.innerText = 'Seguros Iniciais + Conta (Mês 1):';
        if (montSegVal) montSegVal.innerText = '~62,62 €';
        if (montEsfVal) montEsfVal.innerText = '~1.144,82 € (c/ devolução spread 137,50€)';
        if (montVarVal) montVarVal.innerText = '1.219,70 €';
        if (montAlert) montAlert.classList.add('hidden');
        if (montMticVal) montMticVal.innerText = '639.349,38 €';
        if (montPoupVal) montPoupVal.innerText = 'Poupança total: 36.094,39 €';
      }"""

html = html.replace(js_old, js_new)

with open('comparador_credito.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Updated comparador_credito.html successfully without double-counting!')
