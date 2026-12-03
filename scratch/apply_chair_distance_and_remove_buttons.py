with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove table UI buttons section from left sidebar
table_ui_section = """                <div>
                    <div class="section-title">Mesa de Jantar Nuveta</div>
                    <div class="btn-group">
                        <button class="btn active" id="btn-table-retracted" onclick="setTableExtension(false)">🍽️ 220 cm (Fechada)</button>
                        <button class="btn" id="btn-table-extended" onclick="setTableExtension(true)">🍽️ 280 cm (Estendida)</button>
                    </div>
                    <div style="font-size: 0.70rem; color: var(--text-muted); margin-top: 6px;">
                        *Clica na mesa de jantar no 3D para estender ou recolher o tampo e redistribuir as cadeiras.
                    </div>
                </div>"""

assert table_ui_section in content, "Could not find table_ui_section in index.html"
content = content.replace(table_ui_section, "")

# 2. Update setTableExtension function to remove references to the buttons
set_table_old = """        function setTableExtension(extended) {
            isTableExtended = extended;
            targetTableExtension = isTableExtended ? 1.0 : 0.0;

            const btnRetracted = document.getElementById('btn-table-retracted');
            const btnExtended = document.getElementById('btn-table-extended');
            if (btnRetracted) btnRetracted.classList.toggle('active', !isTableExtended);
            if (btnExtended) btnExtended.classList.toggle('active', isTableExtended);

            showFridgeToast(isTableExtended 
                ? '🍽️ Mesa de Jantar Nuveta: Estendida para 280 cm (3 cadeiras de cada lado)' 
                : '🍽️ Mesa de Jantar Nuveta: Recolhida para 220 cm (2 cadeiras nos topos curvos)');
        }"""

set_table_new = """        function setTableExtension(extended) {
            isTableExtended = extended;
            targetTableExtension = isTableExtended ? 1.0 : 0.0;

            showFridgeToast(isTableExtended 
                ? '🍽️ Mesa de Jantar Nuveta: Estendida para 280 cm (3 cadeiras de cada lado)' 
                : '🍽️ Mesa de Jantar Nuveta: Recolhida para 220 cm (2 cadeiras nos topos curvos)');
        }"""

assert set_table_old in content, "Could not find set_table_old"
content = content.replace(set_table_old, set_table_new)

# 3. Update chairsConfig for Chair 0 and Chair 5 so they are at the exact same distance from the table edge (4 cm)
chair0_old = """                // Cadeira 0: Topo Curvo Oeste (quando recolhida) -> Lado Norte-Oeste (quando estendida)
                {
                    retracted: {
                        tucked: { x: 0.90, z: 8.75 },
                        pulled: { x: 0.50, z: 8.75 },
                        rotY: Math.PI / 2 // virada para Este (para a mesa)
                    },
                    extended: {
                        tucked: { x: 1.50, z: 8.16 },
                        pulled: { x: 1.50, z: 7.74 },
                        rotY: 0 // virada para Sul
                    }
                },"""

chair0_new = """                // Cadeira 0: Topo Curvo Oeste (quando recolhida) -> Lado Norte-Oeste (quando estendida)
                {
                    retracted: {
                        tucked: { x: 1.36, z: 8.75 }, // Mesma distância de 4 cm da borda da mesa (X=1.40m)
                        pulled: { x: 0.94, z: 8.75 },
                        rotY: Math.PI / 2 // virada para Este (para a mesa)
                    },
                    extended: {
                        tucked: { x: 1.50, z: 8.16 },
                        pulled: { x: 1.50, z: 7.74 },
                        rotY: 0 // virada para Sul
                    }
                },"""

assert chair0_old in content, "Could not find chair0_old"
content = content.replace(chair0_old, chair0_new)

chair5_old = """                // Cadeira 5: Topo Curvo Este (quando recolhida) -> Lado Sul-Este (quando estendida)
                {
                    retracted: {
                        tucked: { x: 4.10, z: 8.75 },
                        pulled: { x: 4.50, z: 8.75 },
                        rotY: 3 * Math.PI / 2 // virada para Oeste (para a mesa)
                    },
                    extended: {
                        tucked: { x: 3.50, z: 9.34 },
                        pulled: { x: 3.50, z: 9.76 },
                        rotY: Math.PI // virada para Norte
                    }
                }"""

chair5_new = """                // Cadeira 5: Topo Curvo Este (quando recolhida) -> Lado Sul-Este (quando estendida)
                {
                    retracted: {
                        tucked: { x: 3.64, z: 8.75 }, // Mesma distância de 4 cm da borda da mesa (X=3.60m)
                        pulled: { x: 4.06, z: 8.75 },
                        rotY: 3 * Math.PI / 2 // virada para Oeste (para a mesa)
                    },
                    extended: {
                        tucked: { x: 3.50, z: 9.34 },
                        pulled: { x: 3.50, z: 9.76 },
                        rotY: Math.PI // virada para Norte
                    }
                }"""

assert chair5_old in content, "Could not find chair5_old"
content = content.replace(chair5_old, chair5_new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

with open('Visualizador_3D_Casa.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: index.html and Visualizador_3D_Casa.html updated successfully!")
