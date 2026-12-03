with open('comparador_credito.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Add nav button
nav_btn_target = """      <button onclick="switchTab('tab-seguros')" id="btn-tab-seguros" class="tab-btn px-4 py-2.5 rounded-t-xl text-sm font-semibold transition border-b-2 border-transparent text-slate-400 hover:text-white hover:bg-slate-800/40 flex items-center gap-2 whitespace-nowrap">
        <span>🛡️ Seguros de Vida Externos (ITP 60%/65%)</span>
        <span class="px-1.5 py-0.5 rounded text-[10px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30">Importante</span>
      </button>"""

nav_btn_new = nav_btn_target + """
      <button onclick="switchTab('tab-euribor')" id="btn-tab-euribor" class="tab-btn px-4 py-2.5 rounded-t-xl text-sm font-semibold transition border-b-2 border-transparent text-slate-400 hover:text-white hover:bg-slate-800/40 flex items-center gap-2 whitespace-nowrap">
        <span>📈 Euribor 3M vs 6M (Histórico 10 Anos)</span>
      </button>"""

html = html.replace(nav_btn_target, nav_btn_new)

# 2. Add Tab content for tab-euribor
euribor_tab_content = """
    <!-- ==================== TAB: EURIBOR 3M vs 6M (HISTÓRICO 10 ANOS) ==================== -->
    <div id="tab-euribor" class="tab-content hidden space-y-6">

      <!-- BANNER EXPLICATIVO -->
      <div class="bg-gradient-to-r from-blue-950 via-slate-900 to-indigo-950 border border-blue-500/30 rounded-2xl p-6 shadow-xl">
        <div class="flex items-start gap-4">
          <div class="w-12 h-12 rounded-xl bg-blue-500/20 text-blue-400 flex items-center justify-center text-2xl shrink-0 border border-blue-500/30">
            📊
          </div>
          <div class="space-y-1.5">
            <div class="flex items-center gap-2">
              <h3 class="text-lg font-bold text-white">Qual a Principal Diferença entre a Euribor a 3 e a 6 Meses?</h3>
              <span class="text-xs px-2.5 py-0.5 rounded-full bg-blue-500/20 text-blue-300 border border-blue-500/30 font-semibold">Conceito Fundamental</span>
            </div>
            <p class="text-xs sm:text-sm text-slate-300 leading-relaxed">
              A <strong>Euribor (Euro Interbank Offered Rate)</strong> reflete a taxa média de juro a que os bancos europeus emprestam dinheiro entre si sem garantia. Existem duas diferenças cruciais entre a Euribor a 3 meses (usada pelo Montepio) e a 6 meses (usada pelo Santander):
            </p>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
              <div class="bg-slate-900/80 p-3 rounded-xl border border-slate-800 text-xs">
                <strong class="text-emerald-400 block mb-1">1. O Prémio de Risco / Liquidez:</strong>
                <span class="text-slate-300">Emprestar a 6 meses acarreta maior incerteza futura do que emprestar a 3 meses. Por essa razão, <strong>a Euribor a 6 meses é quase sempre mais alta (+0,15% a +0,30%) do que a 3 meses</strong>.</span>
              </div>
              <div class="bg-slate-900/80 p-3 rounded-xl border border-slate-800 text-xs">
                <strong class="text-blue-400 block mb-1">2. Frequência de Revisão da Prestação:</strong>
                <span class="text-slate-300">A Euribor a 3 meses atualiza a sua prestação <strong>4 vezes por ano</strong> (trimestralmente), enquanto a de 6 meses atualiza <strong>2 vezes por ano</strong> (semestralmente). Em ciclos de descida de juros do BCE, a Euribor a 3 meses alivia a prestação mais cedo.</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- ANÁLISE HISTÓRICA DOS ÚLTIMOS 10 ANOS (2016 - 2026) -->
      <div class="bg-slate-900 border border-slate-800 rounded-2xl p-6 shadow-xl space-y-4">
        <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
          <div>
            <h4 class="text-base font-bold text-white">Evolução Histórica Comparada: 2016 a 2026</h4>
            <p class="text-xs text-slate-400">Médias anuais da Euribor a 3 meses vs 6 meses ao longo da última década.</p>
          </div>
          <span class="text-xs font-mono px-3 py-1 rounded-lg bg-emerald-500/10 text-emerald-300 border border-emerald-500/20 font-bold">
            Média Histórica: 3M é ~0,20% mais barata
          </span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs">
            <thead class="bg-slate-950/70 text-slate-400 font-semibold border-b border-slate-800 text-[11px] uppercase tracking-wider">
              <tr>
                <th class="py-2.5 px-3">Ano / Fase</th>
                <th class="py-2.5 px-3">Euribor 3 Meses (Montepio)</th>
                <th class="py-2.5 px-3">Euribor 6 Meses (Santander)</th>
                <th class="py-2.5 px-3">Diferencial (6M - 3M)</th>
                <th class="py-2.5 px-3">Contexto Económico do BCE</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800/80 text-slate-300 font-normal">
              <tr class="hover:bg-slate-800/30">
                <td class="py-2.5 px-3 font-semibold text-white">2016</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400">-0,264 %</td>
                <td class="py-2.5 px-3 font-mono">-0,165 %</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold">+0,099 %</td>
                <td class="py-2.5 px-3 text-slate-400">Entrada definitiva em taxas negativas pelo BCE.</td>
              </tr>
              <tr class="hover:bg-slate-800/30">
                <td class="py-2.5 px-3 font-semibold text-white">2017</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400">-0,329 %</td>
                <td class="py-2.5 px-3 font-mono">-0,260 %</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold">+0,069 %</td>
                <td class="py-2.5 px-3 text-slate-400">Período de forte estabilidade em mínimos.</td>
              </tr>
              <tr class="hover:bg-slate-800/30">
                <td class="py-2.5 px-3 font-semibold text-white">2018</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400">-0,322 %</td>
                <td class="py-2.5 px-3 font-mono">-0,268 %</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold">+0,054 %</td>
                <td class="py-2.5 px-3 text-slate-400">Estabilidade monetária na Zona Euro.</td>
              </tr>
              <tr class="hover:bg-slate-800/30">
                <td class="py-2.5 px-3 font-semibold text-white">2019</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400">-0,356 %</td>
                <td class="py-2.5 px-3 font-mono">-0,301 %</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold">+0,055 %</td>
                <td class="py-2.5 px-3 text-slate-400">BCE corta taxa de depósito para -0,50%.</td>
              </tr>
              <tr class="hover:bg-slate-800/30">
                <td class="py-2.5 px-3 font-semibold text-white">2020</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400">-0,425 %</td>
                <td class="py-2.5 px-3 font-mono">-0,366 %</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold">+0,059 %</td>
                <td class="py-2.5 px-3 text-slate-400">Pandemia Covid-19: estímulos massivos.</td>
              </tr>
              <tr class="hover:bg-slate-800/30">
                <td class="py-2.5 px-3 font-semibold text-white">2021</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400">-0,549 %</td>
                <td class="py-2.5 px-3 font-mono">-0,518 %</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold">+0,031 %</td>
                <td class="py-2.5 px-3 text-slate-400">Mínimo histórico absoluto das taxas de juro.</td>
              </tr>
              <tr class="hover:bg-slate-800/30 bg-amber-950/20">
                <td class="py-2.5 px-3 font-semibold text-amber-300">2022 (Início Subida)</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400">+0,345 %</td>
                <td class="py-2.5 px-3 font-mono text-amber-300">+0,680 %</td>
                <td class="py-2.5 px-3 font-mono text-amber-400 font-bold">+0,335 %</td>
                <td class="py-2.5 px-3 text-slate-300">Guerra na Ucrânia e inflação. 6M disparou primeiro!</td>
              </tr>
              <tr class="hover:bg-slate-800/30 bg-red-950/20">
                <td class="py-2.5 px-3 font-semibold text-red-300">2023 (Pico de Taxas)</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400">+3,425 %</td>
                <td class="py-2.5 px-3 font-mono text-red-300">+3,698 %</td>
                <td class="py-2.5 px-3 font-mono text-red-400 font-bold">+0,273 %</td>
                <td class="py-2.5 px-3 text-slate-300">BCE atinge taxa terminal nos 4,00%.</td>
              </tr>
              <tr class="hover:bg-slate-800/30">
                <td class="py-2.5 px-3 font-semibold text-white">2024 (Início Cortes)</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400">+3,520 %</td>
                <td class="py-2.5 px-3 font-mono">+3,640 %</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold">+0,120 %</td>
                <td class="py-2.5 px-3 text-slate-400">BCE inicia o ciclo de alívio da política monetária.</td>
              </tr>
              <tr class="hover:bg-slate-800/30 bg-blue-950/20">
                <td class="py-2.5 px-3 font-semibold text-blue-300">2025/2026 (Atualidade)</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400 font-bold">2,635 % (FINE)</td>
                <td class="py-2.5 px-3 font-mono text-blue-300 font-bold">2,922 % (FINE)</td>
                <td class="py-2.5 px-3 font-mono text-emerald-400 font-black text-sm">+0,287 %</td>
                <td class="py-2.5 px-3 text-slate-300">Valores exatos das simulações de Outubro de 2026.</td>
              </tr>
              <tr class="bg-slate-950 font-bold text-white">
                <td class="py-3 px-3">MÉDIA 10 ANOS</td>
                <td class="py-3 px-3 font-mono text-emerald-400">~0,85 %</td>
                <td class="py-3 px-3 font-mono text-white">~1,05 %</td>
                <td class="py-3 px-3 font-mono text-emerald-400 text-sm">+0,20 % (20 p.b.)</td>
                <td class="py-3 px-3 text-emerald-400 font-bold">3M foi mais barata em > 98% dos meses</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- AS 3 GRANDES LIÇÕES DA DÉCADA -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6">

        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-emerald-500/20 text-emerald-400 flex items-center justify-center font-bold text-sm">1</div>
          <h4 class="text-sm font-bold text-white">Nas Descidas: A 3M Desce Imediatamente</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            Quando o BCE baixa as taxas de juro, o cliente com Euribor a 3 meses vê a sua prestação descer de 3 em 3 meses (4 revisões/ano). Com Euribor a 6 meses, o cliente fica "preso" à taxa antiga até 6 meses antes de sentir o alívio.
          </p>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-blue-500/20 text-blue-400 flex items-center justify-center font-bold text-sm">2</div>
          <h4 class="text-sm font-bold text-white">Nas Subidas: A 6M Dispara Mais Depressa</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            Em 2022, quando os juros começaram a subir, a Euribor a 6 meses disparou meses antes da 3 meses (em Dez/2022 a diferença atingiu 0,65%!). Quem estava em 3 meses beneficiou de um "amortecedor" temporal que poupou milhares de euros.
          </p>
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 space-y-2">
          <div class="w-8 h-8 rounded-lg bg-purple-500/20 text-purple-400 flex items-center justify-center font-bold text-sm">3</div>
          <h4 class="text-sm font-bold text-white">A Longo Prazo: O Efeito Composto Vence</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            Pode parecer que 0,20% é pouco, mas num crédito de <strong>330.000 € a 40 anos</strong>, uma diferença de 0,20% no indexante traduz-se em <strong>~35 € a 45 € a menos todos os meses</strong>, totalizando mais de <strong>15.000 € a 18.000 € de poupança</strong> só em juros bancários.
          </p>
        </div>

      </div>

      <!-- CARD CONCLUSÃO PRÁTICA PARA O HUGO E A INÊS -->
      <div class="bg-gradient-to-r from-emerald-950/60 via-slate-900 to-slate-900 border-2 border-emerald-500/40 rounded-2xl p-6">
        <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
          <div>
            <span class="text-xs font-bold text-emerald-400 uppercase tracking-wider block mb-1">Impacto Direto nas Vossas Simulações</span>
            <h4 class="text-base font-bold text-white">Por que o Montepio tem vantagem estrutural no período variável:</h4>
            <p class="text-xs text-slate-300 max-w-2xl mt-1">
              Ambos os bancos oferecem o mesmo spread bonificado de <strong>0,500%</strong>. No entanto, porque o Montepio indexa à <strong>Euribor a 3 meses (2,635%)</strong> e o Santander à <strong>Euribor a 6 meses (2,922%)</strong>, a taxa do Montepio é <strong>0,287% inferior</strong>, fazendo a prestação de capital e juros ser <strong>35,42 € mais barata todos os meses</strong> a partir do período variável!
            </p>
          </div>
          <div class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-center shrink-0">
            <span class="text-[11px] text-slate-400 block">Poupança só no Indexante</span>
            <span class="text-lg font-black text-emerald-400 font-mono">~35,42 € / mês</span>
            <span class="text-[10px] text-slate-500 block mt-0.5">> 15.000 € em 37 anos</span>
          </div>
        </div>
      </div>

    </div>
"""

# Insert Tab content before </main>
html = html.replace('  </main>', euribor_tab_content + '\n  </main>')

with open('comparador_credito.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Added Euribor tab to comparador_credito.html successfully!')
