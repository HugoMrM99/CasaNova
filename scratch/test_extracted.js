
        function switchTab(tabId, navEl) {
            document.querySelectorAll('.tab-pane').forEach(el => el.classList.remove('active'));
            document.querySelectorAll('.nav-item').forEach(el => el.classList.remove('active'));

            const targetTab = document.getElementById(`tab-${tabId}`);
            if (targetTab) targetTab.classList.add('active');
            if (navEl) navEl.classList.add('active');

            if (tabId === '3d') {
                setTimeout(() => {
                    const w = container.clientWidth || window.innerWidth;
                    const h = container.clientHeight || window.innerHeight;
                    camera.aspect = w / h;
                    camera.updateProjectionMatrix();
                    renderer.setSize(w, h);
                }, 50);
            }
        }

        const PHOTOS_DATA = [
            { file: "sala_1.jpeg", category: "sala", title: "Sala Comum (Vista Ampla)", tag: "Sala 34m²" },
            { file: "sala_2.jpeg", category: "sala", title: "Sala Comum (Zona de Refeições)", tag: "Sala 34m²" },
            { file: "sala_3.jpeg", category: "sala", title: "Sala Comum (Pavimento Carvalho)", tag: "Sala 34m²" },
            { file: "sala_varanda.jpeg", category: "sala", title: "Sala para Varanda (Vão de Correr)", tag: "Luz Sul" },
            { file: "varanda_1.jpeg", category: "varanda", title: "Varanda Panorâmica (Guarda Vidro)", tag: "Varanda 14.25m²" },
            { file: "cozinha_1.jpeg", category: "cozinha", title: "Cozinha Equipada (Linha de Armários)", tag: "Cozinha 12m²" },
            { file: "cozinha_2.jpeg", category: "cozinha", title: "Cozinha e Pavimento Calacatta", tag: "Cozinha 12m²" },
            { file: "lavandaria.jpeg", category: "cozinha", title: "Lavandaria Técnica (Caldeira & Ripado)", tag: "Lavandaria 3.9m²" },
            { file: "suite_1.jpeg", category: "suite", title: "Suite Principal (Janela Norte)", tag: "Suite 14m²" },
            { file: "suite_2.jpeg", category: "suite", title: "Suite Principal (Roupeiro Embutido)", tag: "Suite 14m²" },
            { file: "suite_3.jpeg", category: "suite", title: "Suite Principal (Vista Entrada)", tag: "Suite 14m²" },
            { file: "quarto_meio.jpeg", category: "suite", title: "Quarto 3 (Roupeiro Embutido 4 Portas)", tag: "Quarto 12m²" },
            { file: "wc_suite.jpeg", category: "wc", title: "WC da Suite (Duche Walk-in)", tag: "WC Suite 5m²" },
            { file: "wc_suite_1.jpeg", category: "wc", title: "WC da Suite (Móvel Suspenso)", tag: "WC Suite 5m²" },
            { file: "wc_suite_2.jpeg", category: "wc", title: "WC da Suite (Calacatta Gold 120x120)", tag: "WC Suite 5m²" },
            { file: "wc.jpeg", category: "wc", title: "Casa de Banho Geral (Banheira & Vidro)", tag: "WC Geral 6m²" },
            { file: "corredor_1.jpeg", category: "varanda", title: "Corredor dos Quartos", tag: "Circulação" },
            { file: "corredor_2.jpeg", category: "varanda", title: "Corredor para Sala", tag: "Circulação" },
            { file: "corredor_3.jpeg", category: "varanda", title: "Corredor e Portas Lacadas", tag: "Circulação" },
            { file: "entrada.jpeg", category: "exterior", title: "Hall de Entrada da Fração", tag: "Entrada 2" },
            { file: "edificio.jpeg", category: "exterior", title: "Edifício Solaris Condomínio", tag: "Fachada" }
        ];

        const DOCS_DATA = [
            {
                title: "Planta do Apartamento T3 (Fração N)",
                category: "Arquitetura",
                date: "2026",
                desc: "Planta oficial do 2.º Andar (Entrada 2), com todas as áreas úteis: Sala 34m², Varanda 14.25m², Cozinha 12m², Suite 14m², Quartos 13.6m² e 12m².",
                pdf: "Planta/planta_apartamento_t3.pdf",
                preview: "previews/planta_t3.png"
            },
            {
                title: "Planta da Garagem (Lugar n.º 23)",
                category: "Cave / Estacionamento",
                date: "2026",
                desc: "Planta da Cave (-1) identificando o Lugar n.º 23 com 13,88 m², posicionado imediatamente junto ao elevador da Entrada 2.",
                pdf: "Planta/planta_garagem_cave.pdf",
                preview: "previews/planta_garagem.png"
            },
            {
                title: "Licença de Utilização (CM Guimarães)",
                category: "Licenciamento Camarário",
                date: "12/05/2026",
                desc: "Resposta U/644/2026 ao Processo P217/2026 confirmando Habitação com 148,03 m² no 2.º andar direito e garagem n.º 23 com 13,88 m².",
                pdf: "Documentos/licenca_utilizacao_cmg.pdf",
                preview: "previews/licenca_utilizacao.png"
            },
            {
                title: "Caderneta Predial Urbana (Finanças)",
                category: "Registo Fiscal (AT)",
                date: "Matriz 2026",
                desc: "Artigo 3121 - Fração N (SF 3476 Guimarães-2). Área Bruta Privativa: 133,78 m², Área Bruta Dependente: 28,13 m².",
                pdf: "Documentos/caderneta_predial_urbana.pdf",
                preview: "previews/caderneta_predial.png"
            },
            {
                title: "Caderno de Encargos / Memória Descritiva",
                category: "Especificações Construtivas",
                date: "Solaris Condomínio",
                desc: "Especificação exata de todos os materiais: piso radiante, flutuante carvalho, cerâmico calacatta 120x120, louças Sanitana Glam e caixilharia térmica.",
                pdf: "Documentos/memoria_descritiva_solaris.pdf",
                preview: "previews/memoria_descritiva.png"
            },
            {
                title: "Certidão Permanente Predial",
                category: "Registo Predial",
                date: "Válida",
                desc: "Certidão da Conservatória do Registo Predial de Guimarães n.º 1886 relativa ao Bloco 8E Entrada 2.",
                pdf: "Documentos/certidao_permanente.pdf",
                preview: "previews/certidao_permanente.png"
            },
            {
                title: "Certificado Energético (ADENE)",
                category: "Eficiência Energética",
                date: "2026",
                desc: "Certificado SCE0000400954123 (Classe A+). Nota: Áreas e tipologia erradas no documento oficial ADENE; valores reais regem-se pela Licença e Caderneta.",
                pdf: "Documentos/certificado_energetico_adene.pdf",
                preview: "previews/certificado_energetico.png"
            }
        ];

        const photoGrid = document.getElementById('photo-grid-container');
        function renderPhotos(filter = 'all') {
            photoGrid.innerHTML = '';
            PHOTOS_DATA.forEach((item, idx) => {
                if (filter === 'all' || item.category === filter) {
                    const card = document.createElement('div');
                    card.className = 'photo-card';
                    card.onclick = () => openModal(`/Fotos/${item.file}`, item.title, idx);
                    card.innerHTML = `
                        <div class="photo-img-wrap">
                            <img src="Fotos/${item.file}" alt="${item.title}" loading="lazy">
                        </div>
                        <div class="photo-info">
                            <span class="photo-title">${item.title}</span>
                            <span class="photo-tag">${item.tag}</span>
                        </div>
                    `;
                    photoGrid.appendChild(card);
                }
            });
        }
        renderPhotos();

        function filterPhotos(cat, pillEl) {
            document.querySelectorAll('.filter-pill').forEach(p => p.classList.remove('active'));
            if (pillEl) pillEl.classList.add('active');
            renderPhotos(cat);
        }

        const docGrid = document.getElementById('doc-grid-container');
        DOCS_DATA.forEach(doc => {
            const card = document.createElement('div');
            card.className = 'doc-card';
            card.innerHTML = `
                <div class="doc-header">
                    <div class="doc-icon">📄</div>
                    <div class="doc-title-box">
                        <h3>${doc.title}</h3>
                        <p>${doc.category} • ${doc.date}</p>
                    </div>
                </div>
                <div class="doc-preview-thumb" onclick="openModal('/${doc.preview}', '${doc.title} (Pré-visualização)')">
                    <img src="${doc.preview}" alt="${doc.title}" loading="lazy">
                </div>
                <p style="font-size: 0.8rem; color: #9CA3AF; line-height: 1.4;">${doc.desc}</p>
                <div class="doc-actions">
                    <a class="doc-btn" href="${doc.pdf}" target="_blank">📄 Abrir PDF</a>
                    <button class="doc-btn" onclick="openModal('/${doc.preview}', '${doc.title}')">👁️ Pré-visualizar</button>
                </div>
            `;
            docGrid.appendChild(card);
        });

        // Lightbox
        let currentModalIdx = 0;
        const modal = document.getElementById('lightbox-modal');
        const modalImg = document.getElementById('modal-img');
        const modalCaption = document.getElementById('modal-caption');

        function openModal(imgSrc, caption, idx = 0) {
            currentModalIdx = idx;
            modalImg.src = imgSrc;
            modalCaption.textContent = caption;
            modal.classList.add('active');
        }

        function closeModalDirect() { modal.classList.remove('active'); }
        function closeModal(e) { if (e.target === modal) closeModalDirect(); }
        function prevModalImg() {
            currentModalIdx = (currentModalIdx - 1 + PHOTOS_DATA.length) % PHOTOS_DATA.length;
            const item = PHOTOS_DATA[currentModalIdx];
            openModal(`/Fotos/${item.file}`, item.title, currentModalIdx);
        }
        function nextModalImg() {
            currentModalIdx = (currentModalIdx + 1) % PHOTOS_DATA.length;
            const item = PHOTOS_DATA[currentModalIdx];
            openModal(`/Fotos/${item.file}`, item.title, currentModalIdx);
        }

        // ==========================================
        // THREE.JS 3D ENGINE (SEMPRE PAREDES ALTAS + CORREÇÕES)
        // ==========================================
        const ROOMS = [
            {
                id: "overview",
                name: "Visão Geral da Casa",
                area: "148 m²",
                desc: "Planta completa T3 com 3 quartos (1 suite), 2 casas de banho completas, sala de 34m², cozinha equipada, lavandaria técnica e varanda a sul.",
                tags: ["Tipologia: T3", "Urgezes - Guimarães", "Solaris Lote 8E"],
                cam: { x: 4.8, y: 14.5, z: 23.5 },
                target: { x: 4.8, y: 0.5, z: 8.5 }
            },
            {
                id: "sala",
                name: "Sala Comum",
                area: "34,00 m²",
                desc: "Espaço nobre da casa com 34m². Permite perfeitamente definir 2 zonas: área de refeições para 6 a 8 pessoas e lounge de estar voltado para a grande varanda.",
                tags: ["Sul / Poente", "Flutuante Carvalho", "Acesso à Varanda"],
                cam: { x: 2.35, y: 4.5, z: 18.0 },
                target: { x: 2.35, y: 1.0, z: 11.0 },
                labelPos: { x: 2.35, y: 1.5, z: 11.0 }
            },
            {
                id: "varanda",
                name: "Varanda Panorâmica",
                area: "14,25 m²",
                desc: "Varanda corrida de 6m de comprimento com guardas em vidro temperado e vistas desafogadas. Excelente exposição solar ao longo de todo o dia.",
                tags: ["Orientação: Sul", "Guarda em Vidro", "Cerâmico Exterior"],
                cam: { x: 3.0, y: 3.0, z: 19.5 },
                target: { x: 3.0, y: 1.0, z: 15.5 },
                labelPos: { x: 3.0, y: 1.3, z: 15.5 }
            },
            {
                id: "cozinha",
                name: "Cozinha Equipada",
                area: "12,00 m²",
                desc: "Cozinha moderna com móveis lacados a branco, bancada em pedra, calacatta retificado no chão e zona técnica para eletrodomésticos de encastrar.",
                tags: ["Mármore Calacatta", "Armários Brancos", "Acesso Lavandaria"],
                cam: { x: 6.0, y: 3.8, z: 16.5 },
                target: { x: 6.0, y: 1.1, z: 11.9 },
                labelPos: { x: 6.0, y: 1.3, z: 11.9 }
            },
            {
                id: "lavandaria",
                name: "Lavandaria Técnica",
                area: "3,89 m²",
                desc: "Zona de serviço anexa à cozinha com ripado exterior de ventilação, caldeira mural a gás e ligações para máquinas de lavar e secar roupa.",
                tags: ["Caldeira AQS", "Ventilação Ripado", "Zona de Tratamento"],
                cam: { x: 8.2, y: 3.2, z: 18.5 },
                target: { x: 8.2, y: 1.2, z: 15.5 },
                labelPos: { x: 8.2, y: 1.2, z: 15.5 }
            },
            {
                id: "suite",
                name: "Suite Principal",
                area: "14,06 m²",
                desc: "Quarto de casal com roupeiro embutido de 4 portas na parede Sul, vestíbulo privativo de entrada e casa de banho privativa. Dimensões estritas da planta (3.06m de largura).",
                tags: ["Quarto Casal (3.06m)", "Roupeiro Parede Sul", "WC Privativo"],
                cam: { x: 1.53, y: 3.8, z: 5.5 },
                target: { x: 1.53, y: 1.0, z: 1.9 },
                labelPos: { x: 1.53, y: 1.3, z: 1.9 }
            },
            {
                id: "is01",
                name: "Casa de Banho Suite",
                area: "5,00 m²",
                desc: "Equipada com base de duche e resguardo de vidro walk-in, sanita e bidé suspensos Sanitana Glam e revestimento mármore Calacatta 120x120.",
                tags: ["Duche Walk-in", "Sanitana Glam", "Calacatta 120x120"],
                cam: { x: 0.9, y: 3.2, z: 7.8 },
                target: { x: 0.9, y: 1.0, z: 5.4 },
                labelPos: { x: 0.9, y: 1.2, z: 5.4 }
            },
            {
                id: "quarto_meio",
                name: "Quarto 3 (Centro)",
                area: "11,95 m²",
                desc: "Quarto com roupeiro embutido na parede Sul e porta de batente no corredor. Dimensões estritas da planta (3.06m de largura). Teto falso com focos LED.",
                tags: ["11,95 m² (3.06m)", "Roupeiro Parede Sul", "Piso Carvalho"],
                cam: { x: 4.71, y: 3.8, z: 5.5 },
                target: { x: 4.71, y: 1.0, z: 1.9 },
                labelPos: { x: 4.71, y: 1.3, z: 1.9 }
            },
            {
                id: "quarto_direito",
                name: "Escritório / Quarto 2",
                area: "13,58 m²",
                desc: "Divisão ampla de 13,58m² (quarto 3.06m + nicho roupeiro a Sul) configurada como Escritório / Home Office, com secretária executiva e roupeiro embutido.",
                tags: ["13,58 m² (3.06m)", "Roupeiro Nicho Sul", "Porta Sul 0.86m"],
                cam: { x: 7.89, y: 3.8, z: 5.5 },
                target: { x: 7.89, y: 1.0, z: 1.9 },
                labelPos: { x: 7.89, y: 1.3, z: 1.9 }
            },
            {
                id: "is02",
                name: "Casa de Banho Geral",
                area: "6,00 m²",
                desc: "Casa de banho completa com UMA ÚNICA ENTRADA com porta de correr embutida na parede Norte. Parede Este sólida com bancada, espelho e loiças Sanitana suspensas.",
                tags: ["Porta Correr Norte", "Parede Este Sólida", "Banheira Vidro"],
                cam: { x: 3.5, y: 3.5, z: 8.5 },
                target: { x: 3.5, y: 0.9, z: 6.1 },
                labelPos: { x: 3.5, y: 1.2, z: 6.1 }
            }
        ];

        const container = document.getElementById('canvas-container');
        const labelsContainer = document.getElementById('labels-container');
        const scene = new THREE.Scene();
        scene.background = new THREE.Color(0x0e1422);

        const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 100);
        camera.position.set(4.8, 14.5, 23.5);

        const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
        renderer.setSize(container.clientWidth || window.innerWidth, container.clientHeight || window.innerHeight);
        renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
        renderer.shadowMap.enabled = true;
        renderer.shadowMap.type = THREE.PCFSoftShadowMap;
        renderer.toneMapping = THREE.ACESFilmicToneMapping;
        renderer.toneMappingExposure = 1.1;
        container.appendChild(renderer.domElement);

        const controls = new THREE.OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;
        controls.dampingFactor = 0.05;
        controls.maxPolarAngle = Math.PI / 2 + 0.05;
        controls.target.set(4.8, 0.5, 8.5);

        // Texturas Procedurais
                // ==========================================
        // TEXTURAS REALISTAS BASEADAS NAS FOTOGRAFIAS REAIS
        // ==========================================

        // 1. Soalho Flutuante de Carvalho Natural (Quartos, Sala e Corredor)
        function createRealisticOakWoodTexture(baseColorHex = '#C49F6E') {
            const canvas = document.createElement('canvas');
            canvas.width = 1024;
            canvas.height = 1024;
            const ctx = canvas.getContext('2d');

            // Fundo base
            ctx.fillStyle = baseColorHex;
            ctx.fillRect(0, 0, 1024, 1024);

            const numRows = 8;
            const rowHeight = 1024 / numRows;

            // Paleta de tons de carvalho natural extraída das fotos (quarto_meio.jpeg / suite_1.jpeg)
            const oakTones = [
                '#C59F6D', '#BD9664', '#CBAB79', '#B58E5C', 
                '#C9A675', '#B89260', '#CEA876', '#C29C69'
            ];

            for (let r = 0; r < numRows; r++) {
                const y = r * rowHeight;
                // Placas desencontradas (staggered)
                const offset = (r % 2 === 0) ? 0 : 340;
                const plankCuts = [0, (380 + offset) % 1024, (760 + offset) % 1024, 1024].sort((a,b) => a - b);

                for (let i = 0; i < plankCuts.length - 1; i++) {
                    const xStart = plankCuts[i];
                    const xEnd = plankCuts[i+1];
                    const pWidth = xEnd - xStart;
                    if (pWidth <= 0) continue;

                    // Tom único para cada tábua
                    ctx.fillStyle = oakTones[(r * 3 + i) % oakTones.length];
                    ctx.fillRect(xStart, y, pWidth, rowHeight);

                    // Fibras e veios de madeira realistas
                    for (let g = 0; g < 45; g++) {
                        const gy = y + Math.random() * rowHeight;
                        const alpha = 0.03 + Math.random() * 0.06;
                        ctx.strokeStyle = Math.random() > 0.5 ? `rgba(60, 35, 15, ${alpha})` : `rgba(255, 235, 200, ${alpha * 0.6})`;
                        ctx.lineWidth = 0.8 + Math.random() * 1.5;
                        ctx.beginPath();
                        ctx.moveTo(xStart, gy);
                        ctx.bezierCurveTo(
                            xStart + pWidth * 0.3, gy + (Math.random() - 0.5) * 8,
                            xStart + pWidth * 0.7, gy + (Math.random() - 0.5) * 8,
                            xEnd, gy
                        );
                        ctx.stroke();
                    }

                    // Bisel e sombra de junta entre réguas
                    ctx.fillStyle = 'rgba(40, 25, 10, 0.45)';
                    ctx.fillRect(xStart, y + rowHeight - 2, pWidth, 2); // junta horizontal
                    ctx.fillRect(xEnd - 2, y, 2, rowHeight);             // junta vertical
                }
            }

            const texture = new THREE.CanvasTexture(canvas);
            texture.wrapS = THREE.RepeatWrapping;
            texture.wrapT = THREE.RepeatWrapping;
            texture.repeat.set(1, 1);
            return texture;
        }

        // 2. Mármore Calacatta Gold 120x120cm (WCs e Cozinha)
        function createRealisticCalacattaTexture() {
            const canvas = document.createElement('canvas');
            canvas.width = 1024;
            canvas.height = 1024;
            const ctx = canvas.getContext('2d');

            // Fundo porcelânico branco suave brilhante
            const bgGrad = ctx.createLinearGradient(0, 0, 1024, 1024);
            bgGrad.addColorStop(0, '#FFFFFF');
            bgGrad.addColorStop(0.5, '#FAF9F6');
            bgGrad.addColorStop(1, '#F5F3EF');
            ctx.fillStyle = bgGrad;
            ctx.fillRect(0, 0, 1024, 1024);

            // Função para desenhar veios orgânicos de mármore
            function drawVein(points, strokeColor, width, roughness = 6) {
                ctx.strokeStyle = strokeColor;
                ctx.lineWidth = width;
                ctx.lineCap = 'round';
                ctx.lineJoin = 'round';
                ctx.beginPath();
                ctx.moveTo(points[0].x, points[0].y);
                for (let i = 1; i < points.length; i++) {
                    const xc = (points[i-1].x + points[i].x) / 2 + (Math.random() - 0.5) * roughness;
                    const yc = (points[i-1].y + points[i].y) / 2 + (Math.random() - 0.5) * roughness;
                    ctx.quadraticCurveTo(points[i-1].x, points[i-1].y, xc, yc);
                }
                ctx.lineTo(points[points.length - 1].x, points[points.length - 1].y);
                ctx.stroke();
            }

            // Veios dourados/ocre (Calacatta Gold como em wc.jpeg e cozinha_1.jpeg)
            const goldVeins = [
                [{x: 40, y: 0}, {x: 180, y: 220}, {x: 420, y: 480}, {x: 750, y: 720}, {x: 1024, y: 920}],
                [{x: 0, y: 350}, {x: 220, y: 460}, {x: 520, y: 620}, {x: 880, y: 880}, {x: 1024, y: 1000}],
                [{x: 320, y: 0}, {x: 500, y: 180}, {x: 680, y: 310}, {x: 920, y: 440}, {x: 1024, y: 490}],
                [{x: 150, y: 190}, {x: 260, y: 290}, {x: 340, y: 410}]
            ];

            goldVeins.forEach(pts => {
                // Sombra suave de difusão do veio
                drawVein(pts, 'rgba(195, 150, 95, 0.22)', 14, 12);
                // Veio médio dourado
                drawVein(pts, 'rgba(180, 135, 75, 0.55)', 6, 8);
                // Núcleo fino dourado/âmbar
                drawVein(pts, 'rgba(155, 110, 50, 0.75)', 2.5, 4);
            });

            // Veios secundários cinza-fumo subtis
            const greyVeins = [
                [{x: 0, y: 120}, {x: 240, y: 280}, {x: 480, y: 390}, {x: 780, y: 550}, {x: 1024, y: 680}],
                [{x: 550, y: 0}, {x: 700, y: 210}, {x: 840, y: 380}, {x: 1024, y: 510}]
            ];

            greyVeins.forEach(pts => {
                drawVein(pts, 'rgba(125, 130, 140, 0.20)', 8, 10);
                drawVein(pts, 'rgba(95, 100, 110, 0.40)', 2.0, 5);
            });

            // Grelha de juntas cerâmicas retificadas de grande formato 120x120 cm
            ctx.strokeStyle = 'rgba(140, 140, 140, 0.25)';
            ctx.lineWidth = 1.5;
            ctx.strokeRect(0, 0, 512, 512);
            ctx.strokeRect(512, 0, 512, 512);
            ctx.strokeRect(0, 512, 512, 512);
            ctx.strokeRect(512, 512, 512, 512);

            const texture = new THREE.CanvasTexture(canvas);
            texture.wrapS = THREE.RepeatWrapping;
            texture.wrapT = THREE.RepeatWrapping;
            texture.repeat.set(2, 2);
            return texture;
        }

        // 3. Textura de Roupeiro Embutido Lacado Branco (4 portas verticais com sanca superior)
        function createRealisticWardrobeTexture(numDoors = 4) {
            const canvas = document.createElement('canvas');
            canvas.width = 512;
            canvas.height = 1024;
            const ctx = canvas.getContext('2d');

            ctx.fillStyle = '#F8F9FA';
            ctx.fillRect(0, 0, 512, 1024);

            const doorW = 512 / numDoors;
            // Divisórias verticais entre portas
            for (let i = 1; i < numDoors; i++) {
                const x = i * doorW;
                ctx.fillStyle = 'rgba(0, 0, 0, 0.25)';
                ctx.fillRect(x - 1, 0, 2, 1024);
                ctx.fillStyle = 'rgba(255, 255, 255, 0.6)';
                ctx.fillRect(x + 1, 0, 1, 1024);

                // Puxador minimalista embutido / perfil vertical de alumínio
                ctx.fillStyle = '#D1D5DB';
                ctx.fillRect(x - 4, 450, 3, 90);
                ctx.fillRect(x + 2, 450, 3, 90);
            }

            // Linha horizontal dos maleiros superiores (a 25% do topo)
            ctx.fillStyle = 'rgba(0, 0, 0, 0.20)';
            ctx.fillRect(0, 240, 512, 2);
            ctx.fillStyle = 'rgba(255, 255, 255, 0.5)';
            ctx.fillRect(0, 242, 512, 1);

            // Moldura exterior
            ctx.strokeStyle = 'rgba(0, 0, 0, 0.15)';
            ctx.lineWidth = 2;
            ctx.strokeRect(0, 0, 512, 1024);

            const texture = new THREE.CanvasTexture(canvas);
            return texture;
        }

        // 4. Ladrilho Cerâmico Exterior Antiderrapante da Varanda
        function createRealisticBalconyTileTexture() {
            const canvas = document.createElement('canvas');
            canvas.width = 512;
            canvas.height = 512;
            const ctx = canvas.getContext('2d');

            ctx.fillStyle = '#A8A59E';
            ctx.fillRect(0, 0, 512, 512);

            // Grão de textura cimentícia/pedra
            for (let i = 0; i < 3000; i++) {
                ctx.fillStyle = Math.random() > 0.5 ? 'rgba(255,255,255,0.06)' : 'rgba(0,0,0,0.06)';
                ctx.fillRect(Math.random() * 512, Math.random() * 512, 2, 2);
            }

            // Grelha de mosaicos 60x60 cm
            ctx.strokeStyle = 'rgba(50, 45, 40, 0.35)';
            ctx.lineWidth = 3;
            ctx.strokeRect(0, 0, 256, 256);
            ctx.strokeRect(256, 0, 256, 256);
            ctx.strokeRect(0, 256, 256, 256);
            ctx.strokeRect(256, 256, 256, 256);

            const texture = new THREE.CanvasTexture(canvas);
            texture.wrapS = THREE.RepeatWrapping;
            texture.wrapT = THREE.RepeatWrapping;
            texture.repeat.set(4, 4);
            return texture;
        }

                // 5. Folha de Freixo Escuro Mate (Mesa Nuveta SKLUM e Móvel de TV)
        function createRealisticAshWoodTexture(baseColorHex = '#534334') {
            const canvas = document.createElement('canvas');
            canvas.width = 1024;
            canvas.height = 1024;
            const ctx = canvas.getContext('2d');

            ctx.fillStyle = baseColorHex;
            ctx.fillRect(0, 0, 1024, 1024);

            // Veios finos de freixo escuro
            const ashTones = ['#443629', '#5A4838', '#4E3E30', '#382B1F', '#5E4D3D'];
            for (let r = 0; r < 280; r++) {
                const y = Math.random() * 1024;
                const h = 1.0 + Math.random() * 3.0;
                ctx.fillStyle = ashTones[Math.floor(Math.random() * ashTones.length)];
                ctx.globalAlpha = 0.05 + Math.random() * 0.08;
                ctx.fillRect(0, y, 1024, h);
            }
            ctx.globalAlpha = 1.0;

            // Ondulações e catedrais naturais da folha de freixo
            for (let v = 0; v < 30; v++) {
                const vy = Math.random() * 1024;
                ctx.strokeStyle = 'rgba(25, 18, 12, 0.25)';
                ctx.lineWidth = 1.0 + Math.random() * 2.2;
                ctx.beginPath();
                ctx.moveTo(0, vy);
                ctx.bezierCurveTo(340, vy + (Math.random() - 0.5) * 35, 680, vy + (Math.random() - 0.5) * 35, 1024, vy);
                ctx.stroke();
            }

            const texture = new THREE.CanvasTexture(canvas);
            texture.wrapS = THREE.RepeatWrapping;
            texture.wrapT = THREE.RepeatWrapping;
            texture.repeat.set(1, 1);
            return texture;
        }

        // Instanciação das Texturas e Materiais Realistas
        const texCarvalhoNatural = createRealisticOakWoodTexture('#C49F6E');
        const texCarvalhoNordico = createRealisticOakWoodTexture('#DCD2BE');
        const texNogueira = createRealisticOakWoodTexture('#724D28');
        const texCalacatta = createRealisticCalacattaTexture();
        const texVaranda = createRealisticBalconyTileTexture();
        const texWardrobe4Doors = createRealisticWardrobeTexture(4);

        // Materiais com propriedades PBR correspondentes às fotografias
                // 6. Textura de Tapete Bege Bouclé / Lã para a Zona de Estar
        function createRealisticBeigeBoucleRugTexture() {
            const canvas = document.createElement('canvas');
            canvas.width = 512;
            canvas.height = 512;
            const ctx = canvas.getContext('2d');

            // 1. Base bege taupe quente / fendi (#BAAC97)
            ctx.fillStyle = '#BAAC97';
            ctx.fillRect(0, 0, 512, 512);

            // 2. Grão fino e laçadas texturadas de lã bouclé
            const yarnTones = ['#C8BCAB', '#AB9C87', '#B6A792', '#9F8F7A', '#D4C6B5', '#8E7E69'];
            for (let i = 0; i < 15000; i++) {
                const x = Math.random() * 512;
                const y = Math.random() * 512;
                const rad = 0.6 + Math.random() * 1.8;
                ctx.fillStyle = yarnTones[Math.floor(Math.random() * yarnTones.length)];
                ctx.globalAlpha = 0.22 + Math.random() * 0.35;
                ctx.beginPath();
                ctx.arc(x, y, rad, 0, Math.PI * 2);
                ctx.fill();
            }
            ctx.globalAlpha = 1.0;

            // 3. Padrão geométrico estilo Berber / Scandi contemporâneo (losangos elegantes entrecruzados)
            ctx.strokeStyle = 'rgba(72, 60, 48, 0.38)';
            ctx.lineWidth = 2.4;
            const spacing = 64;
            // Linhas diagonais principais \
            for (let offset = -512; offset <= 512; offset += spacing) {
                ctx.beginPath();
                ctx.moveTo(0, offset);
                ctx.lineTo(512, 512 + offset);
                ctx.stroke();
            }
            // Linhas diagonais principais /
            for (let offset = 0; offset <= 1024; offset += spacing) {
                ctx.beginPath();
                ctx.moveTo(0, offset);
                ctx.lineTo(512, offset - 512);
                ctx.stroke();
            }

            // Acentos subtis no centro dos losangos
            ctx.fillStyle = 'rgba(68, 56, 44, 0.45)';
            for (let x = 32; x < 512; x += 64) {
                for (let y = 32; y < 512; y += 64) {
                    ctx.beginPath();
                    ctx.moveTo(x, y - 4);
                    ctx.lineTo(x + 4, y);
                    ctx.lineTo(x, y + 4);
                    ctx.lineTo(x - 4, y);
                    ctx.closePath();
                    ctx.fill();
                }
            }

            // 4. Linhas subtis de trama tecida horizontal
            ctx.strokeStyle = 'rgba(120, 108, 92, 0.12)';
            ctx.lineWidth = 1;
            for (let y = 0; y < 512; y += 4) {
                ctx.beginPath();
                ctx.moveTo(0, y);
                ctx.lineTo(512, y);
                ctx.stroke();
            }

            const texture = new THREE.CanvasTexture(canvas);
            texture.wrapS = THREE.RepeatWrapping;
            texture.wrapT = THREE.RepeatWrapping;
            texture.repeat.set(4, 4);
            return texture;
        }

        const texAshWood = createRealisticAshWoodTexture('#534334');
        const texBeigeRug = createRealisticBeigeBoucleRugTexture();
        const matRugLiving = new THREE.MeshStandardMaterial({
            color: 0xFFFFFF,
            map: texBeigeRug,
            roughness: 0.95,
            metalness: 0.0
        });
        const matAshWood = new THREE.MeshStandardMaterial({ 
            map: texAshWood, 
            roughness: 0.44, 
            metalness: 0.02 
        });

        // Aparador ILDARA 170x45 cm (SKLUM: Madeira de Mangueira + Vidro Temperado Estriado + Puxadores Pretos)
        const texMangoIldara = createRealisticAshWoodTexture('#6B442A');
        const matMangoIldara = new THREE.MeshStandardMaterial({
            map: texMangoIldara,
            color: 0x7A5033, // Madeira de Mangueira Lacada Mate
            roughness: 0.48,
            metalness: 0.02
        });
        const matFlutedGlass = new THREE.MeshStandardMaterial({
            color: 0xD8E2DC,
            roughness: 0.24,
            metalness: 0.12,
            transparent: true,
            opacity: 0.52
        });

        function createBoucleTexture() {
            const c = document.createElement('canvas');
            c.width = 256; c.height = 256;
            const ctx = c.getContext('2d');
            ctx.fillStyle = '#EAE4D7';
            ctx.fillRect(0, 0, 256, 256);
            for (let i = 0; i < 4200; i++) {
                const x = Math.random() * 256;
                const y = Math.random() * 256;
                const v = 218 + Math.floor(Math.random() * 26);
                ctx.fillStyle = `rgb(${v}, ${v - 5}, ${v - 14})`;
                ctx.beginPath();
                ctx.arc(x, y, 1 + Math.random() * 1.4, 0, Math.PI * 2);
                ctx.fill();
            }
            const tex = new THREE.CanvasTexture(c);
            tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
            tex.repeat.set(4, 4);
            return tex;
        }

        function createTravertineTexture() {
            const c = document.createElement('canvas');
            c.width = 512; c.height = 512;
            const ctx = c.getContext('2d');
            ctx.fillStyle = '#DFD7C8';
            ctx.fillRect(0, 0, 512, 512);
            for (let y = 0; y < 512; y += 3) {
                const alpha = 0.04 + Math.random() * 0.08;
                ctx.fillStyle = Math.random() > 0.5 ? `rgba(182, 168, 146, ${alpha})` : `rgba(245, 240, 232, ${alpha})`;
                ctx.fillRect(0, y, 512, 1 + Math.random() * 3);
            }
            for (let i = 0; i < 180; i++) {
                ctx.strokeStyle = `rgba(165, 150, 128, ${0.06 + Math.random() * 0.08})`;
                ctx.lineWidth = 1 + Math.random() * 2;
                ctx.beginPath();
                const sx = Math.random() * 512, sy = Math.random() * 512;
                ctx.moveTo(sx, sy);
                ctx.bezierCurveTo(sx + 60, sy + (Math.random() - 0.5) * 18, sx + 140, sy + (Math.random() - 0.5) * 24, sx + 220, sy + (Math.random() - 0.5) * 16);
                ctx.stroke();
            }
            const tex = new THREE.CanvasTexture(c);
            tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
            tex.repeat.set(2, 2);
            return tex;
        }

        // Poltrona Giratória LILLESÄTER (IKEA Axvall branco-bege bouclé)
        const matLillesaterBoucle = new THREE.MeshStandardMaterial({
            map: createBoucleTexture(),
            color: 0xF2EDE4,
            roughness: 0.90,
            metalness: 0.0
        });

        // Mesa de Centro Orgânica Petra (Gato Preto - Magnésia efeito mármore/pedra travertino)
        const matPetraStone = new THREE.MeshStandardMaterial({
            map: createTravertineTexture(),
            color: 0xE8E1D4,
            roughness: 0.45,
            metalness: 0.04
        });

        // Cortinas Brancas até ao chão
        const matWhiteCurtain = new THREE.MeshStandardMaterial({
            color: 0xF7F7F4,
            roughness: 0.88,
            metalness: 0.0,
            side: THREE.DoubleSide
        });

        // Materiais decorativos para livros na estante
        const matBookNavy = new THREE.MeshStandardMaterial({ color: 0x264653, roughness: 0.75 });
        const matBookTerra = new THREE.MeshStandardMaterial({ color: 0x9E5A47, roughness: 0.75 });
        const matBookBeige = new THREE.MeshStandardMaterial({ color: 0xD8CFC0, roughness: 0.80 });
        const matBookDark = new THREE.MeshStandardMaterial({ color: 0x2D3136, roughness: 0.75 });
        const matFlowerCream = new THREE.MeshStandardMaterial({ color: 0xF5F0E6, roughness: 0.70 });
        const matFlowerBlush = new THREE.MeshStandardMaterial({ color: 0xC98D76, roughness: 0.70 });
        const matFlowerSage = new THREE.MeshStandardMaterial({ color: 0x526E55, roughness: 0.65, side: THREE.DoubleSide });
        const texAcaciaNireimi = createRealisticAshWoodTexture('#8B5A2B');
        const matAcaciaNireimi = new THREE.MeshStandardMaterial({
            map: texAcaciaNireimi,
            color: 0x9C6B3B,
            roughness: 0.45,
            metalness: 0.02
        });
        // Materiais para Candeeiros de Pé IKEA (ÅRSTID Latão/Branco e HEKTAR Cinzento Escuro)
        const matBrass = new THREE.MeshStandardMaterial({
            color: 0xC9A85C,
            metalness: 0.85,
            roughness: 0.28
        });
        const matLampShadeWhite = new THREE.MeshStandardMaterial({
            color: 0xF7F5F0,
            roughness: 0.85,
            emissive: 0xFFF3D6,
            emissiveIntensity: 0.22,
            side: THREE.DoubleSide
        });
        const matHektarDarkGrey = new THREE.MeshStandardMaterial({
            color: 0x35383B,
            metalness: 0.55,
            roughness: 0.45
        });
        const matHektarBulb = new THREE.MeshStandardMaterial({
            color: 0xFFF8E7,
            emissive: 0xFFE8B0,
            emissiveIntensity: 0.65
        });

        const matMirror = new THREE.MeshPhysicalMaterial({
            color: 0xDCE3EA,
            metalness: 0.65,
            roughness: 0.07,
            emissive: 0x8A95A2,
            emissiveIntensity: 0.28,
            clearcoat: 1.0,
            clearcoatRoughness: 0.03,
            reflectivity: 1.0
        });

        // Materiais para Vegetação e Plantas de Interior
        const matPlantPot = new THREE.MeshStandardMaterial({
            color: 0xE2DDD5, // Cerâmica mate off-white / calcário
            roughness: 0.70,
            metalness: 0.02
        });
        const matPlantPotDark = new THREE.MeshStandardMaterial({
            color: 0x362D25, // Cerâmica antracite / terracota escura
            roughness: 0.75,
            metalness: 0.05
        });
        const matPlantSoil = new THREE.MeshStandardMaterial({
            color: 0x221810, // Substrato de terra fértil
            roughness: 0.95,
            metalness: 0.0
        });
        const matPlantStem = new THREE.MeshStandardMaterial({
            color: 0x425230, // Caules e hastes vegetais
            roughness: 0.60,
            metalness: 0.05
        });
        const matPlantLeaf = new THREE.MeshStandardMaterial({
            color: 0x2D5E32, // Verde folhagem vibrante
            roughness: 0.35,
            metalness: 0.05,
            side: THREE.DoubleSide
        });
        const matPlantLeafDark = new THREE.MeshStandardMaterial({
            color: 0x1C4420, // Verde folhagem escuro profundo
            roughness: 0.38,
            metalness: 0.05,
            side: THREE.DoubleSide
        });

        // Materiais para Unidade de Ar Condicionado (Split Mural)
        const matAcBody = new THREE.MeshStandardMaterial({
            color: 0xF8F9FA, // Branco puro acetinado
            roughness: 0.20,
            metalness: 0.05
        });
        const matAcTrim = new THREE.MeshStandardMaterial({
            color: 0xD0D5DD, // Friso de acabamento cromado / cinzento
            roughness: 0.35,
            metalness: 0.25
        });
        const matAcLed = new THREE.MeshBasicMaterial({
            color: 0x60A5FA // Display digital LED azul suave
        });
                // Cadeira de Jantar AURA (Northdeco) - Estofo em Bege Claro / Lino Arena
        const matAuraFabric = new THREE.MeshStandardMaterial({ 
            color: 0xD6CFC2, // Tecido texturado Bege Areia / Lino Claro (#D6CFC2)
            roughness: 0.85, 
            metalness: 0.01 
        });

        // Materiais Cadeira IKEA SKANSNÄS (Castanho Faia + Assento em Corda de Papel Natural)
        function createPaperCordTexture() {
            const c = document.createElement('canvas');
            c.width = 128; c.height = 128;
            const ctx = c.getContext('2d');
            ctx.fillStyle = '#D9C7A8';
            ctx.fillRect(0, 0, 128, 128);
            ctx.strokeStyle = 'rgba(155, 132, 98, 0.42)';
            ctx.lineWidth = 2;
            for (let i = 0; i < 128; i += 6) {
                ctx.beginPath(); ctx.moveTo(0, i); ctx.lineTo(128, i); ctx.stroke();
                ctx.beginPath(); ctx.moveTo(i, 0); ctx.lineTo(i, 128); ctx.stroke();
            }
            const tex = new THREE.CanvasTexture(c);
            tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
            tex.repeat.set(3, 3);
            return tex;
        }
        const matSkansnasBeech = new THREE.MeshStandardMaterial({
            map: createRealisticAshWoodTexture('#62402A'),
            color: 0x6E4830,
            roughness: 0.46,
            metalness: 0.02
        });
        const matSkansnasCord = new THREE.MeshStandardMaterial({
            map: createPaperCordTexture(),
            color: 0xE2D3B8,
            roughness: 0.88,
            metalness: 0.0
        });
        const matAuraLegs = new THREE.MeshStandardMaterial({ 
            color: 0x4D3325, // Metal com acabamento efeito madeira de Nogueira escura
            roughness: 0.42, 
            metalness: 0.16 
        });
        const matDiningChairFabric = new THREE.MeshStandardMaterial({ 
            color: 0xD8D2C8, // Tecido bouclé / linho bege claro (fotos Sklum)
            roughness: 0.88, 
            metalness: 0.0 
        });
        const matFloorWood = new THREE.MeshStandardMaterial({ 
            map: texCarvalhoNatural, 
            roughness: 0.42, 
            metalness: 0.02 
        });
        const matFloorCalacatta = new THREE.MeshStandardMaterial({ 
            map: texCalacatta, 
            roughness: 0.12, 
            metalness: 0.06 
        });
        const matWallCalacatta = new THREE.MeshStandardMaterial({ 
            map: texCalacatta, 
            roughness: 0.14, 
            metalness: 0.05 
        });
        const matFloorVaranda = new THREE.MeshStandardMaterial({ 
            map: texVaranda, 
            roughness: 0.75, 
            metalness: 0.02 
        });

        // Paredes interiores em branco quente / off-white (#F7F7F6)
        const matWallInterior = new THREE.MeshStandardMaterial({ 
            color: 0xFAFAFA, // Paredes todas em branco limpo contemporâneo 
            roughness: 0.88, 
            metalness: 0.0 
        });
        const matWallExterior = new THREE.MeshStandardMaterial({ 
            color: 0xD6D4CE, 
            roughness: 0.92, 
            metalness: 0.0 
        });

        // Caixilharia de alumínio com corte térmico em tom antracite/bronze escuro (fotos)
        const matFrames = new THREE.MeshStandardMaterial({ 
            color: 0x24272C, 
            roughness: 0.32, 
            metalness: 0.65 
        });

        // Vidros de janela com transparência e reflexão suave
        const matGlass = new THREE.MeshPhysicalMaterial({ 
            color: 0xDCEAF7, 
            transparent: true, 
            opacity: 0.32, 
            roughness: 0.04, 
            transmission: 0.90, 
            ior: 1.52 
        });

        // Aço inoxidável escovado (plintos, puxadores, guardas de varanda)
        const matInox = new THREE.MeshStandardMaterial({ 
            color: 0xE2E4E8, 
            roughness: 0.22, 
            metalness: 0.92 
        });

        // Cavidade esmaltada do Forno e Ecrã OLED
        const matOvenCavity = new THREE.MeshStandardMaterial({
            color: 0x1A1C20,
            roughness: 0.38,
            metalness: 0.55
        });
        const matOledScreen = new THREE.MeshStandardMaterial({
            color: 0x0A0C10,
            roughness: 0.12,
            metalness: 0.82,
            emissive: 0x05070B
        });

        // Roupeiros embutidos com textura realista de 4 portas
        const matWardrobe = new THREE.MeshStandardMaterial({ 
            map: texWardrobe4Doors, 
            roughness: 0.28, 
            metalness: 0.04 
        });

        // Portas interiores e porta blindada de entrada lacada a branco
        const matDoor = new THREE.MeshStandardMaterial({ 
            color: 0xF8F9FA, 
            roughness: 0.32, 
            metalness: 0.03 
        });

        // Móveis de cozinha em lacado branco mate
        const matKitchenCabinets = new THREE.MeshStandardMaterial({ 
            color: 0xF9FAFB, 
            roughness: 0.25, 
            metalness: 0.02 
        });
        // Bancada em compósito de quartzo claro
        const matKitchenCounter = new THREE.MeshStandardMaterial({ 
            color: 0xF0EFEB, 
            roughness: 0.20, 
            metalness: 0.08 
        });
        // Painel entre bancadas da cozinha (Backsplash em tom areia/bege quente como em cozinha_1.jpeg)
        const matKitchenBacksplash = new THREE.MeshStandardMaterial({ 
            color: 0xD7C8B8, 
            roughness: 0.40, 
            metalness: 0.05 
        });

        // Louças sanitárias em cerâmica branca brilhante (Sanitana Glam)
        const matSanitary = new THREE.MeshStandardMaterial({ 
            color: 0xFFFFFF, 
            roughness: 0.08, 
            metalness: 0.08 
        });

        // Mobília solta
                // Sofá Chaise Longue com Arrumação KEEN - Tecido Keen Bamboo (AQUINOS / Gato Preto)
        // Tom fiel Verde Bamboo / Sage acinzentado (#7E8675)
        const matSofaGreen = new THREE.MeshStandardMaterial({ 
            color: 0x7E8675, 
            roughness: 0.86, 
            metalness: 0.02 
        });
        const matSofaCushion = new THREE.MeshStandardMaterial({ 
            color: 0x8A9280, 
            roughness: 0.88, 
            metalness: 0.02 
        });
        const matSofaFeet = new THREE.MeshStandardMaterial({ 
            color: 0x1E1E1E, 
            roughness: 0.70, 
            metalness: 0.15 
        });
        const matFurnitureFabric = new THREE.MeshStandardMaterial({ 
            color: 0x3E4450, 
            roughness: 0.85, 
            metalness: 0.0 
        });
        const matBedLinen = new THREE.MeshStandardMaterial({ 
            color: 0xEDECE8, 
            roughness: 0.75, 
            metalness: 0.0 
        });

                // Materiais Oficiais Midea French Door MDRF705BIE70 (Dark Brushed Titanium Inox)
        const matFridgeTitanium = new THREE.MeshStandardMaterial({ 
            color: 0x2A2D32, 
            roughness: 0.30, 
            metalness: 0.80 
        });
        const matFridgeDarkTrim = new THREE.MeshStandardMaterial({ 
            color: 0x141619, 
            roughness: 0.55, 
            metalness: 0.45 
        });
        const matFridgeInteriorLiner = new THREE.MeshStandardMaterial({ 
            color: 0xF3F6F8, 
            roughness: 0.20, 
            metalness: 0.05 
        });
        const matFridgeGlassShelves = new THREE.MeshStandardMaterial({ 
            color: 0xDCEFF8, 
            roughness: 0.08, 
            metalness: 0.12, 
            transparent: true, 
            opacity: 0.65 
        });
        const matFridgeCrisper = new THREE.MeshStandardMaterial({ 
            color: 0xE2EEF4, 
            roughness: 0.15, 
            metalness: 0.08, 
            transparent: true, 
            opacity: 0.55 
        });
        const matFridgeLedLight = new THREE.MeshStandardMaterial({ 
            color: 0xE0F2FE, 
            emissive: 0xBAE6FD, 
            emissiveIntensity: 1.8, 
            roughness: 0.2 
        });
        const matFridgeDisplayPanel = new THREE.MeshStandardMaterial({ 
            color: 0x0A0D11, 
            roughness: 0.12, 
            metalness: 0.88 
        });
        const matFridgeDisplayLed = new THREE.MeshBasicMaterial({ 
            color: 0x38BDF8 
        });

        // Grupos e Componentes Interativos do Frigorífico Midea
        const fridgeMasterGroup = new THREE.Group();
        const fridgeDoorLeftGroup = new THREE.Group();
        const fridgeDoorRightGroup = new THREE.Group();
        const freezerDrawerTopGroup = new THREE.Group();
        const freezerDrawerBottomGroup = new THREE.Group();
        let fridgeInteriorPointLight = null;
        const fridgeClickableObjects = [];

        // Sofá CRAIG 4 Lugares em U com Pufe e Cama (AQUINOS / Gato Preto)
        // Tom exato Craig Verde Floresta / Musgo (#4B533D) extraído da ficha técnica oficial
        const matSofaCraig = new THREE.MeshStandardMaterial({ 
            color: 0x4B533D, 
            roughness: 0.84, 
            metalness: 0.03 
        });
        const matSofaCraigCushion = new THREE.MeshStandardMaterial({ 
            color: 0x545D45, 
            roughness: 0.86, 
            metalness: 0.02 
        });
        const matSofaCraigLegs = new THREE.MeshStandardMaterial({ 
            color: 0x2A1D13, // Pés cónicos Stiletto em madeira nogueira escura
            roughness: 0.45, 
            metalness: 0.15 
        });

        // Grupos de Sofás Alternáveis
        const sofaKeenGroup = new THREE.Group();
        const sofaCraigGroup = new THREE.Group();
        
        // GRUPOS DISTINTOS: ARQUITETURA FIXA vs MOBÍLIA SOLTA
        const houseGroup = new THREE.Group();
        const fixedArchitectureGroup = new THREE.Group(); // Paredes, pisos, roupeiros embutidos, cozinha e WCs
        const looseFurnitureGroup = new THREE.Group();     // Mobília solta (sofás, camas, mesas)
        houseGroup.add(fixedArchitectureGroup);
        houseGroup.add(looseFurnitureGroup);
        scene.add(houseGroup);

        const WALL_H = 2.60; // Sempre paredes altas
        const DOOR_H = 2.10;
        const WT = 0.12;
        const EXT_WT = 0.25;
        const wallColliders = [];

        function createBox(x1, y1, z1, x2, y2, z2, material, castShadow = true) {
            const w = Math.abs(x2 - x1); const h = Math.abs(y2 - y1); const d = Math.abs(z2 - z1);
            const geo = new THREE.BoxGeometry(w, h, d);
            const mesh = new THREE.Mesh(geo, material);
            mesh.position.set((x1 + x2) / 2, (y1 + y2) / 2, (z1 + z2) / 2);
            mesh.castShadow = castShadow; mesh.receiveShadow = true;

            // Registar paredes sólidas e roupeiros à altura do corpo humano para colisão na Visita Guiada
            if (material === matWallInterior || material === matWallExterior || material === matWardrobe || material === matDoor) {
                const minY = Math.min(y1, y2);
                const maxY = Math.max(y1, y2);
                if (minY < 1.65 && maxY > 1.15) {
                    wallColliders.push({
                        minX: Math.min(x1, x2),
                        maxX: Math.max(x1, x2),
                        minZ: Math.min(z1, z2),
                        maxZ: Math.max(z1, z2)
                    });
                }
            }
            return mesh;
        }

                // Função para criação do Tampo Oval / Elíptico Extensível (Mesa Nuveta SKLUM)
        function createOvalTableMesh(cx, cy, cz, totalLength, totalDepth, thickness, material) {
            const r = totalDepth / 2; // raio das extremidades curvas (0.55m)
            const straightLen = totalLength - 2 * r; // comprimento reto central (1.70m)
            const halfStraight = straightLen / 2; // 0.85m

            const shape = new THREE.Shape();
            shape.moveTo(-halfStraight, -r);
            shape.lineTo(halfStraight, -r);
            shape.absarc(halfStraight, 0, r, -Math.PI / 2, Math.PI / 2, false);
            shape.lineTo(-halfStraight, r);
            shape.absarc(-halfStraight, 0, r, Math.PI / 2, 3 * Math.PI / 2, false);

            const extrudeSettings = {
                depth: thickness,
                bevelEnabled: true,
                bevelSegments: 4,
                steps: 1,
                bevelSize: 0.010,
                bevelThickness: 0.008
            };

            const geo = new THREE.ExtrudeGeometry(shape, extrudeSettings);
            geo.rotateX(Math.PI / 2); // posicionar horizontalmente no plano X-Z
            const mesh = new THREE.Mesh(geo, material);
            mesh.position.set(cx, cy + thickness, cz);
            mesh.castShadow = true;
            mesh.receiveShadow = true;
            return mesh;
        }

                // Arrays para objetos clicáveis e animados
        const animatedChairs = [];
        const chairClickableObjects = [];
        const sofaClickableObjects = [];
        const sofaKeenChaiseLid = new THREE.Group();
        const sofaKeenSlidingSeats = new THREE.Group();
        const sofaCraigChaiseLid = new THREE.Group();
        const sofaCraigSlidingSeats = new THREE.Group();

        // Televisão Samsung OLED 77S95H (77" sobre o móvel)
        const tvGroup = new THREE.Group();
        const tvClickableObjects = [];

        // Aparador Ildara 170x45 cm (SKLUM)
        const sideboardIldaraGroup = new THREE.Group();
        const sideboardClickableObjects = [];

        // Unidade de Ar Condicionado (AC Split Mural)
        const acClickableObjects = [];

        // Poltrona LILLESÄTER & Mesa de Centro Orgânica Petra
        const loungeClickableObjects = [];
        let lillesaterGroup = null;
        let lillesaterSwivelTargetRot = -Math.PI * 0.72;
        let lillesaterSwivelDir = false;

        // Cortinas Brancas da Portada da Sala (abrem ao meio)
        const curtainClickableObjects = [];
        let curtainLeftGroup = null;
        let curtainRightGroup = null;
        let isCurtainsOpen = false;
        let targetCurtainScale = 1.0;

        // Móvel de TV & Estante à Direita (1 ou 2 colunas, TV sempre centrada)
        let tvUnitGroup = new THREE.Group();
        let currentBookcaseCols = 2;

        // Candeeiro de Pé à Direita do Sofá (ÅRSTID vs HEKTAR)
        const floorLampMasterGroup = new THREE.Group();
        const floorLampArstidGroup = new THREE.Group();
        const floorLampHektarGroup = new THREE.Group();
        const lampClickableObjects = [];
        let currentFloorLamp = 'arstid';

        // Espelho acima do Aparador Ildara (Redondo Ø110 cm vs Retangular 4x3 de 12 espelhos)
        const sideboardMirrorRoundGroup = new THREE.Group();
        const sideboardMirrorGridGroup = new THREE.Group();
        const mirrorClickableObjects = [];
        let currentSideboardMirror = 'round';

        // Sofá Keen Dinâmico (Largura variável, Chaise a Sul, centrado com a TV Z=12.25)
        let currentSofaWidth = 3.00;
        let sofaConsoleTableGroup = new THREE.Group();

        // Componentes Interativos da Mesa de Jantar Nuveta (180↔240 cm vs 220↔280 cm)
        const diningTableMasterGroup = new THREE.Group();
        const table220ModelGroup = new THREE.Group();
        const table180ModelGroup = new THREE.Group();
        const tableWest220Group = new THREE.Group();
        const tableEast220Group = new THREE.Group();
        const tableWest180Group = new THREE.Group();
        const tableEast180Group = new THREE.Group();
        const tableCenterLeafGroup = new THREE.Group();
        const tableClickableObjects = [];
        let currentTableModel = 220; // 220 (220↔280 cm) ou 180 (180↔240 cm)
        let isTableExtended = false; // Inicia na posição recolhida
        let tableExtensionProgress = 0.0;
        let targetTableExtension = 0.0;

        // Componentes Interativos do Forno Multifunções Embutido
        let ovenDoorGroup = null;
        let ovenInteriorPointLight = null;
        const ovenClickableObjects = [];
        let isOvenOpen = false;

        // Componentes Interativos das Janelas de Correr (Cozinha, Portada da Sala e Quartos)
        const windowClickableObjects = [];
        const windowStates = {
            kitchen: { isOpen: false, targetX: 0, currentGroup: null },
            living: { isOpen: false, targetX: 0, currentGroup: null },
            suite: { isOpen: false, targetX: 0, currentGroup: null },
            bedroomMid: { isOpen: false, targetX: 0, currentGroup: null },
            bedroom2: { isOpen: false, targetX: 0, currentGroup: null }
        };

        // Função para construir a Cadeira de Jantar AURA (Northdeco - Nogal/Verde)
        // Adaptada para 2 configurações de mesa (220 cm recolhida vs 280 cm estendida) e animação por clique
        function createAuraChair(idx, posRetracted, posExtended) {
            const chairGroup = new THREE.Group();
            // Inicia na posição recolhida (mesa 220 cm)
            chairGroup.position.set(posRetracted.tucked.x, 0, posRetracted.tucked.z);
            chairGroup.rotation.y = posRetracted.rotY;
            chairGroup.userData = {
                type: 'chair',
                chairGroup: chairGroup,
                index: idx,
                isPulled: false,
                posRetracted: posRetracted,
                posExtended: posExtended
            };

            const auraSub = new THREE.Group();
            const skansnasSub = new THREE.Group();
            skansnasSub.visible = false;
            chairGroup.add(auraSub);
            chairGroup.add(skansnasSub);
            chairGroup.userData.auraGroup = auraSub;
            chairGroup.userData.skansnasGroup = skansnasSub;

            function addChairPart(grp, mesh) {
                mesh.userData = { type: 'chair', chairGroup: chairGroup };
                mesh.castShadow = true;
                mesh.receiveShadow = true;
                grp.add(mesh);
                chairClickableObjects.push(mesh);
                return mesh;
            }

            // --- MODELO 1: AURA (Estofo Bege + Pernas Nogueira) ---
            addChairPart(auraSub, createBox(-0.21, 0.0, 0.16, -0.17, 0.41, 0.20, matAuraLegs));
            addChairPart(auraSub, createBox(0.17, 0.0, 0.16, 0.21, 0.41, 0.20, matAuraLegs));
            addChairPart(auraSub, createBox(-0.19, 0.0, -0.19, -0.15, 0.65, -0.15, matAuraLegs));
            addChairPart(auraSub, createBox(0.15, 0.0, -0.19, 0.19, 0.65, -0.15, matAuraLegs));
            addChairPart(auraSub, createBox(-0.18, 0.38, -0.16, 0.18, 0.41, 0.17, matAuraLegs));

            const seatGeo = new THREE.CylinderGeometry(0.24, 0.24, 0.06, 24);
            seatGeo.scale(1.0, 1.0, 0.95);
            const seatMesh = new THREE.Mesh(seatGeo, matAuraFabric);
            seatMesh.position.set(0, 0.43, 0.01);
            addChairPart(auraSub, seatMesh);

            addChairPart(auraSub, createBox(-0.19, 0.62, -0.19, 0.19, 0.77, -0.12, matAuraFabric));
            addChairPart(auraSub, createBox(-0.24, 0.62, -0.16, -0.18, 0.77, -0.07, matAuraFabric));
            addChairPart(auraSub, createBox(0.18, 0.62, -0.16, 0.24, 0.77, -0.07, matAuraFabric));

            // --- MODELO 2: IKEA SKANSNÄS (Castanho Faia + Assento Corda de Papel Natural: 48 x 51 x 78 cm) ---
            const sLegGeoF = new THREE.CylinderGeometry(0.016, 0.013, 0.43, 12);
            [[-0.20, 0.19], [0.20, 0.19]].forEach(([lx, lz]) => {
                const fl = new THREE.Mesh(sLegGeoF, matSkansnasBeech);
                fl.position.set(lx, 0.215, lz);
                addChairPart(skansnasSub, fl);
            });
            const sLegGeoB = new THREE.CylinderGeometry(0.016, 0.013, 0.78, 12);
            [[-0.19, -0.20], [0.19, -0.20]].forEach(([lx, lz]) => {
                const bl = new THREE.Mesh(sLegGeoB, matSkansnasBeech);
                bl.position.set(lx, 0.39, lz);
                bl.rotation.x = -0.04;
                addChairPart(skansnasSub, bl);
            });
            // Aro estrutural do assento em faia castanha
            addChairPart(skansnasSub, createBox(-0.22, 0.40, -0.20, 0.22, 0.435, -0.16, matSkansnasBeech));
            addChairPart(skansnasSub, createBox(-0.22, 0.40, 0.17, 0.22, 0.435, 0.21, matSkansnasBeech));
            addChairPart(skansnasSub, createBox(-0.22, 0.40, -0.18, -0.18, 0.435, 0.19, matSkansnasBeech));
            addChairPart(skansnasSub, createBox(0.18, 0.40, -0.18, 0.22, 0.435, 0.19, matSkansnasBeech));
            // Assento entrelaçado em corda de papel natural (44 x 40 cm, topo a 45 cm)
            addChairPart(skansnasSub, createBox(-0.20, 0.415, -0.18, 0.20, 0.45, 0.19, matSkansnasCord));
            // Encosto curvo característico SKANSNÄS em faia maciça (Y=0.65 a 0.78 m)
            const skansBackShape = new THREE.Shape();
            skansBackShape.absarc(0, 0, 0.24, Math.PI * 0.15, Math.PI * 0.85, false);
            skansBackShape.absarc(0, 0, 0.21, Math.PI * 0.85, Math.PI * 0.15, true);
            skansBackShape.closePath();
            const skansBackGeo = new THREE.ExtrudeGeometry(skansBackShape, {
                depth: 0.125,
                bevelEnabled: true,
                bevelSegments: 2,
                steps: 1,
                bevelSize: 0.005,
                bevelThickness: 0.005
            });
            skansBackGeo.rotateX(-Math.PI / 2);
            const skansBack = new THREE.Mesh(skansBackGeo, matSkansnasBeech);
            skansBack.position.set(0, 0.65, -0.02);
            addChairPart(skansnasSub, skansBack);

            animatedChairs.push(chairGroup);
            return chairGroup;
        }

        function createFloorPlane(x1, z1, x2, z2, material, y = 0.001) {
            const w = Math.abs(x2 - x1); const d = Math.abs(z2 - z1);
            const geo = new THREE.PlaneGeometry(w, d);

            // PROJEÇÃO MÉTRICA REAL CONTÍNUA (WORLD-SPACE UVs)
            // Garante consistência absoluta do chão pela casa toda:
            // A largura e comprimento de cada régua de carvalho é 100% idêntica na sala, entrada, corredores e quartos!
            // Não há estiramento nem distorções em compartimentos pequenos.
            let uvScale = 1.0 / 1.60; // 1 repetição de tábuas a cada 1.60m no mundo real (réguas de ~19 cm)
            if (material === matFloorCalacatta) {
                uvScale = 1.0 / 1.20; // Placas de 120x120 cm
            } else if (material === matFloorVaranda) {
                uvScale = 1.0 / 1.20; // Cerâmico de varanda 60x60 cm
            }

            const minX = Math.min(x1, x2);
            const maxX = Math.max(x1, x2);
            const minZ = Math.min(z1, z2);
            const maxZ = Math.max(z1, z2);

            const uvs = geo.attributes.uv;
            uvs.setXY(0, minX * uvScale, minZ * uvScale);
            uvs.setXY(1, maxX * uvScale, minZ * uvScale);
            uvs.setXY(2, minX * uvScale, maxZ * uvScale);
            uvs.setXY(3, maxX * uvScale, maxZ * uvScale);
            uvs.needsUpdate = true;

            const mesh = new THREE.Mesh(geo, material);
            mesh.rotation.x = -Math.PI / 2;
            mesh.position.set((x1 + x2) / 2, y, (z1 + z2) / 2);
            mesh.receiveShadow = true;
            return mesh;
        }

        // ==========================================
        // CONSTRUÇÃO RIGOROSA DA ARQUITETURA FIXA
        // ==========================================
        // Função para criação de Plantas de Interior Esculturais em Vaso Cerâmico
        function createPottedPlant(cx, cz, potRadius, potHeight, plantHeight, potMat, isDarkLeaf = false) {
            const plantGroup = new THREE.Group();
            plantGroup.position.set(cx, 0, cz);

            // Vaso cerâmico cilíndrico / canelado
            const potGeo = new THREE.CylinderGeometry(potRadius, potRadius * 0.82, potHeight, 28);
            const potMesh = new THREE.Mesh(potGeo, potMat);
            potMesh.position.y = potHeight / 2;
            potMesh.castShadow = true;
            potMesh.receiveShadow = true;
            plantGroup.add(potMesh);

            // Borda superior do vaso
            const rimGeo = new THREE.CylinderGeometry(potRadius * 1.03, potRadius * 1.03, 0.03, 28);
            const rimMesh = new THREE.Mesh(rimGeo, potMat);
            rimMesh.position.y = potHeight - 0.015;
            rimMesh.castShadow = true;
            plantGroup.add(rimMesh);

            // Terra / substrato escuro
            const soilGeo = new THREE.CylinderGeometry(potRadius * 0.95, potRadius * 0.95, 0.02, 20);
            const soilMesh = new THREE.Mesh(soilGeo, matPlantSoil);
            soilMesh.position.y = potHeight - 0.02;
            plantGroup.add(soilMesh);

            // Caules e folhagem orgânica
            const leafMat1 = isDarkLeaf ? matPlantLeafDark : matPlantLeaf;
            const leafMat2 = isDarkLeaf ? matPlantLeaf : matPlantLeafDark;

            // Caules principais ascendentes
            const stemCoords = [
                { x: 0.0, z: 0.0, h: plantHeight * 0.70, angleX: 0.05, angleZ: 0.0 },
                { x: 0.04, z: 0.03, h: plantHeight * 0.85, angleX: -0.06, angleZ: 0.08 },
                { x: -0.04, z: 0.02, h: plantHeight * 0.65, angleX: 0.08, angleZ: -0.07 },
                { x: 0.02, z: -0.04, h: plantHeight * 0.78, angleX: -0.05, angleZ: -0.06 }
            ];

            stemCoords.forEach(st => {
                const stemGeo = new THREE.CylinderGeometry(0.014, 0.022, st.h, 10);
                const stemMesh = new THREE.Mesh(stemGeo, matPlantStem);
                stemMesh.position.set(st.x, potHeight + st.h / 2 - 0.05, st.z);
                stemMesh.rotation.set(st.angleX, 0, st.angleZ);
                stemMesh.castShadow = true;
                plantGroup.add(stemMesh);
            });

            // Folhas esculturais largas distribuídas em espiral 3D (Golden Angle)
            const numLeaves = 15;
            for (let i = 0; i < numLeaves; i++) {
                const t = i / (numLeaves - 1);
                const angle = i * 2.39996; // Ângulo áureo
                const leafY = potHeight + 0.20 + t * (plantHeight - potHeight - 0.25);
                const dist = 0.08 + t * 0.24;
                const lx = Math.cos(angle) * dist;
                const lz = Math.sin(angle) * dist;

                const leafScaleX = 0.11 + t * 0.07;
                const leafScaleY = 0.20 + t * 0.12;
                const leafGeo = new THREE.SphereGeometry(1, 10, 8);
                leafGeo.scale(leafScaleX, leafScaleY, 0.012);

                const leafMesh = new THREE.Mesh(leafGeo, (i % 2 === 0) ? leafMat1 : leafMat2);
                leafMesh.position.set(lx, leafY, lz);

                const tilt = 0.45 + (1.0 - t) * 0.35;
                leafMesh.rotation.set(
                    Math.sin(angle) * tilt,
                    -angle + Math.PI / 2,
                    Math.cos(angle) * tilt
                );
                leafMesh.castShadow = true;
                leafMesh.receiveShadow = true;
                plantGroup.add(leafMesh);
            }

            return plantGroup;
        }

        // Função para criação de Jarras Cerâmicas com Arranjo Floral (tons coordenados com a sala)
        function createFlowerVase(cx, cy, cz, scale = 1.0) {
            const grp = new THREE.Group();
            grp.position.set(cx, cy, cz);
            grp.scale.setScalar(scale);

            const vaseBody = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.08, 0.22, 24), matPlantPot);
            vaseBody.position.y = 0.11;
            vaseBody.castShadow = true;
            vaseBody.receiveShadow = true;
            grp.add(vaseBody);

            const vaseNeck = new THREE.Mesh(new THREE.CylinderGeometry(0.042, 0.055, 0.04, 24), matPlantPot);
            vaseNeck.position.y = 0.23;
            grp.add(vaseNeck);

            // Folhagem de eucalipto/verde-salva e flores em creme e terracota suave
            const stemSpecs = [
                { dx: -0.04, dz: 0.02, h: 0.16, rx: 0.22, rz: 0.18, mat: matFlowerCream, r: 0.036 },
                { dx: 0.04, dz: -0.02, h: 0.18, rx: -0.20, rz: -0.18, mat: matFlowerBlush, r: 0.034 },
                { dx: 0.0, dz: 0.04, h: 0.20, rx: 0.25, rz: 0.0, mat: matFlowerCream, r: 0.038 },
                { dx: -0.03, dz: -0.04, h: 0.15, rx: -0.18, rz: 0.24, mat: matFlowerBlush, r: 0.030 },
                { dx: 0.02, dz: 0.01, h: 0.22, rx: 0.08, rz: -0.12, mat: matFlowerCream, r: 0.032 }
            ];
            stemSpecs.forEach((s, idx) => {
                const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.005, s.h, 8), matPlantStem);
                stem.position.set(s.dx * 0.5, 0.23 + s.h * 0.45, s.dz * 0.5);
                stem.rotation.set(s.rx, 0, s.rz);
                grp.add(stem);

                const bloom = new THREE.Mesh(new THREE.SphereGeometry(s.r, 12, 10), s.mat);
                bloom.scale.set(1.1, 0.78, 1.1);
                bloom.position.set(s.dx * 1.4, 0.24 + s.h * 0.9, s.dz * 1.4);
                bloom.castShadow = true;
                grp.add(bloom);

                // Folha de eucalipto associada
                const leaf = new THREE.Mesh(new THREE.PlaneGeometry(0.06, 0.11), matFlowerSage);
                leaf.position.set(-s.dx * 1.1, 0.25 + s.h * 0.55, -s.dz * 1.1);
                leaf.rotation.set(0.5 + idx * 0.2, idx * 1.2, 0.4);
                grp.add(leaf);
            });
            return grp;
        }

        // Função para criação de Monstera Deliciosa em Vaso Cerâmico
        function createMonsteraPlant(cx, cz, potRadius, potHeight, plantHeight, potMat) {
            const grp = new THREE.Group();
            grp.position.set(cx, 0, cz);

            const pot = new THREE.Mesh(new THREE.CylinderGeometry(potRadius, potRadius * 0.78, potHeight, 28), potMat);
            pot.position.y = potHeight / 2;
            pot.castShadow = true;
            pot.receiveShadow = true;
            grp.add(pot);

            const rim = new THREE.Mesh(new THREE.TorusGeometry(potRadius * 0.96, 0.015, 10, 28), potMat);
            rim.rotation.x = Math.PI / 2;
            rim.position.y = potHeight;
            grp.add(rim);

            const soil = new THREE.Mesh(new THREE.CylinderGeometry(potRadius * 0.92, potRadius * 0.92, 0.02, 24), matPlantSoil);
            soil.position.y = potHeight - 0.025;
            grp.add(soil);

            // Folhas largas cordiformes da Monstera com recortes visuais
            const leafShape = new THREE.Shape();
            leafShape.moveTo(0, 0);
            leafShape.bezierCurveTo(0.18, 0.04, 0.22, 0.26, 0.0, 0.38);
            leafShape.bezierCurveTo(-0.22, 0.26, -0.18, 0.04, 0, 0);
            const leafGeo = new THREE.ShapeGeometry(leafShape, 12);

            const leafCount = 12;
            for (let i = 0; i < leafCount; i++) {
                const angle = i * 2.39996;
                const t = i / (leafCount - 1);
                const stemH = (plantHeight - potHeight) * (0.38 + 0.58 * t);
                const spread = potRadius * (0.55 + 1.05 * (1 - t * 0.35));

                const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.009, 0.014, stemH, 8), matPlantStem);
                stem.position.set(Math.cos(angle) * spread * 0.45, potHeight + stemH * 0.48, Math.sin(angle) * spread * 0.45);
                stem.rotation.z = -Math.cos(angle) * 0.34;
                stem.rotation.x = Math.sin(angle) * 0.34;
                stem.castShadow = true;
                grp.add(stem);

                const leaf = new THREE.Mesh(leafGeo, (i % 2 === 0) ? matPlantLeaf : matPlantLeafDark);
                const s = 0.85 + 0.35 * (1 - t * 0.3);
                leaf.scale.set(s, s, s);
                leaf.position.set(Math.cos(angle) * spread * 0.88, potHeight + stemH * 0.92, Math.sin(angle) * spread * 0.88);
                leaf.rotation.y = -angle + Math.PI / 2;
                leaf.rotation.x = Math.PI * 0.36;
                leaf.castShadow = true;
                grp.add(leaf);
            }
            return grp;
        }

        function buildFixedArchitecture() {
            // ----------------------------------------------------
            // 1. PAVIMENTOS RIGOROSAMENTE PARTICIONADOS (SEM Z-FIGHTING)
            // ----------------------------------------------------
            // Sala de Estar e Refeições
            // Sala de Estar e Refeições
            // Sala de Estar e Refeições
            fixedArchitectureGroup.add(createFloorPlane(0.0, 7.20, 4.70, 14.43, matFloorWood, 0.001));
            // Hall de Entrada da habitação (estende-se rigorosamente até à parede Este X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(4.70, 7.20, 7.22, 9.43, matFloorWood, 0.001));
            // Hall de Entrada da habitação (estende-se rigorosamente até à parede Este X=7.22)
            // Corredor Norte (entre quartos e instalações sanitárias, estendendo-se até X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(1.75, 3.94, 7.22, 5.25, matFloorWood, 0.001));
            // Corredor Nascente (ligação rigorosa entre quartos e Hall de Entrada, alinhado à parede Este X=7.22)
            fixedArchitectureGroup.add(createFloorPlane(5.29, 5.25, 7.22, 7.07, matFloorWood, 0.001));
            // Passagem do Corredor para o Hall de Entrada (vão livre entre a pequena parede Sul e a parede Este)
            fixedArchitectureGroup.add(createFloorPlane(5.83, 7.07, 7.22, 7.20, matFloorWood, 0.001));
            // Suite (quarto - 14,06 m² com proporções rigorosas da planta: 3.06m de largura interior de X=0.0 a 3.06)
            fixedArchitectureGroup.add(createFloorPlane(0.0, 0.0, 3.06, 3.94, matFloorWood, 0.001));
            // Quarto do Meio (11,95 m² - 3.06m de largura interior de X=3.18 a 6.24)
            fixedArchitectureGroup.add(createFloorPlane(3.18, 0.0, 6.24, 3.94, matFloorWood, 0.001));
            // Quarto 2 (Nordeste / Direito - 13,58 m²: quarto principal 3.06m de X=6.36 a 9.42 + nicho de roupeiro)
            fixedArchitectureGroup.add(createFloorPlane(6.36, 0.0, 9.42, 3.94, matFloorWood, 0.001));
            fixedArchitectureGroup.add(createFloorPlane(7.62, 3.94, 9.42, 4.54, matFloorWood, 0.001)); // nicho roupeiro Quarto 2

            // Cozinha (Mármore Calacatta Gold)
            fixedArchitectureGroup.add(createFloorPlane(4.82, 9.43, 7.22, 14.43, matFloorCalacatta, 0.002));
            // IS01 (WC Suite em Calacatta Gold)
            fixedArchitectureGroup.add(createFloorPlane(0.0, 3.85, 1.75, 7.07, matFloorCalacatta, 0.002)); // IS01 flush com Z=7.07
            // IS02 (WC Geral em Calacatta Gold - Pavimento exclusivo sem sobreposição, Z-fighting eliminado!)
            fixedArchitectureGroup.add(createFloorPlane(1.87, 5.25, 5.17, 7.07, matFloorCalacatta, 0.002));

            // Varanda Exterior
            fixedArchitectureGroup.add(createFloorPlane(0.0, 14.43, 6.00, 16.65, matFloorVaranda, 0.001));
            // Lavandaria Técnica Exterior
            fixedArchitectureGroup.add(createFloorPlane(7.34, 14.43, 9.09, 16.65, matFloorVaranda, 0.001));

            // Plinto base estrutural
            fixedArchitectureGroup.add(createBox(-0.35, -0.25, -0.35, 9.85, 0.0, 16.95, matWallExterior, false));

            // ----------------------------------------------------
            // 2. VARANDA & LAVANDARIA EXTERIOR
            // ----------------------------------------------------
            // Guarda em vidro temperado
            fixedArchitectureGroup.add(createBox(0.0, 0.05, 16.63, 6.00, 1.10, 16.65, matGlass, false));
            fixedArchitectureGroup.add(createBox(-0.02, 0.05, 14.43, 0.0, 1.10, 16.65, matGlass, false));
            // Corrimão em inox escovado
            fixedArchitectureGroup.add(createBox(0.0, 1.08, 16.62, 6.00, 1.12, 16.66, matInox, false));
            fixedArchitectureGroup.add(createBox(-0.03, 1.08, 14.43, 0.01, 1.12, 16.66, matInox, false));

            // ----------------------------------------------------
            // 3. FACHADA NORTE (JANELAS DOS 3 QUARTOS)
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(0.0, 0.0, -EXT_WT, 0.63, WALL_H, 0.0, matWallExterior));
            fixedArchitectureGroup.add(createBox(0.63, 0.0, -EXT_WT, 2.43, 0.90, 0.0, matWallExterior)); // Peitoril Janela Suite (centro X=1.53)
            fixedArchitectureGroup.add(createBox(0.63, 2.30, -EXT_WT, 2.43, WALL_H, 0.0, matWallExterior)); // Verga
            fixedArchitectureGroup.add(createBox(2.43, 0.0, -EXT_WT, 3.81, WALL_H, 0.0, matWallExterior)); // Parede sobre divisória 1 (X=3.06-3.18)
            fixedArchitectureGroup.add(createBox(3.81, 0.0, -EXT_WT, 5.61, 0.90, 0.0, matWallExterior)); // Peitoril Quarto Meio (centro X=4.71)
            fixedArchitectureGroup.add(createBox(3.81, 2.30, -EXT_WT, 5.61, WALL_H, 0.0, matWallExterior)); // Verga
            fixedArchitectureGroup.add(createBox(5.61, 0.0, -EXT_WT, 6.99, WALL_H, 0.0, matWallExterior)); // Parede sobre divisória 2 (X=6.24-6.36)
            fixedArchitectureGroup.add(createBox(6.99, 0.0, -EXT_WT, 8.79, 0.90, 0.0, matWallExterior)); // Peitoril Quarto 2 (centro X=7.89)
            fixedArchitectureGroup.add(createBox(6.99, 2.30, -EXT_WT, 8.79, WALL_H, 0.0, matWallExterior)); // Verga
            fixedArchitectureGroup.add(createBox(8.79, 0.0, -EXT_WT, 9.54, WALL_H, 0.0, matWallExterior));

            // Vidros e Caixilharias Norte Interativas (alinhadas ao centro exato de cada quarto)
            const bedroomWinDefs = [
                { x1: 0.63, x2: 2.43, id: 'suite', label: 'Suite Principal' },
                { x1: 3.81, x2: 5.61, id: 'bedroomMid', label: 'Quarto do Meio' },
                { x1: 6.99, x2: 8.79, id: 'bedroom2', label: 'Quarto 2' }
            ];

            bedroomWinDefs.forEach(bWin => {
                const x1 = bWin.x1, x2 = bWin.x2;
                const xMid = (x1 + x2) / 2;

                // Aro exterior fixo e calhas estruturais
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x1 + 0.06, 2.30, -0.09, matFrames)); // aro esquerdo
                fixedArchitectureGroup.add(createBox(x2 - 0.06, 0.90, -0.16, x2, 2.30, -0.09, matFrames)); // aro direito
                fixedArchitectureGroup.add(createBox(x1, 0.90, -0.16, x2, 0.96, -0.09, matFrames)); // calha inferior
                fixedArchitectureGroup.add(createBox(x1, 2.24, -0.16, x2, 2.30, -0.09, matFrames)); // calha superior

                // Folha fixa exterior (lado esquerdo)
                const fixedGlass = createBox(x1 + 0.06, 0.96, -0.145, xMid, 2.24, -0.135, matGlass);
                fixedGlass.userData = { type: 'window', windowId: bWin.id, label: bWin.label };
                fixedArchitectureGroup.add(fixedGlass);
                windowClickableObjects.push(fixedGlass);

                const fixedMullion = createBox(xMid - 0.03, 0.96, -0.16, xMid, 2.24, -0.12, matFrames);
                fixedMullion.userData = { type: 'window', windowId: bWin.id, label: bWin.label };
                fixedArchitectureGroup.add(fixedMullion);
                windowClickableObjects.push(fixedMullion);

                // Folha móvel de correr interior (lado direito)
                const winGroup = new THREE.Group();
                winGroup.position.set(0, 0, 0);
                windowStates[bWin.id].currentGroup = winGroup;
                fixedArchitectureGroup.add(winGroup);

                function addBedWinPart(mesh) {
                    mesh.userData = { type: 'window', windowId: bWin.id, label: bWin.label };
                    winGroup.add(mesh);
                    windowClickableObjects.push(mesh);
                    return mesh;
                }

                addBedWinPart(createBox(xMid, 0.96, -0.125, x2 - 0.06, 2.24, -0.115, matGlass)); // vidro móvel
                addBedWinPart(createBox(xMid, 0.96, -0.13, xMid + 0.03, 2.24, -0.09, matFrames)); // montante central móvel
                addBedWinPart(createBox(x2 - 0.09, 0.96, -0.13, x2 - 0.06, 2.24, -0.09, matFrames)); // montante lateral móvel
                addBedWinPart(createBox(xMid + 0.01, 1.40, -0.09, xMid + 0.03, 1.55, -0.07, matInox)); // fecho cremona inox
            });

            // ----------------------------------------------------
            // 4. FACHADAS EXTERIORES POENTE, NASCENTE E LAVANDARIA
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(-EXT_WT, 0.0, -EXT_WT, 0.0, WALL_H, 14.43, matWallExterior)); // Poente
            fixedArchitectureGroup.add(createBox(9.54, 0.0, -EXT_WT, 9.54 + EXT_WT, WALL_H, 4.54, matWallExterior)); // Nascente Quartos
            fixedArchitectureGroup.add(createBox(9.09, 0.0, 14.43, 9.09 + EXT_WT, WALL_H, 16.65, matWallExterior)); // Lavandaria Nascente

            // ----------------------------------------------------
            // 5. FACHADA SUL (SALA & COZINHA)
            // ----------------------------------------------------
            // Parede Sul da Sala (Portada panorâmica de acesso à varanda)
            fixedArchitectureGroup.add(createBox(0.0, 0.0, 14.43, 0.30, WALL_H, 14.43 + WT, matWallInterior));
            fixedArchitectureGroup.add(createBox(0.30, 2.30, 14.43, 4.50, WALL_H, 14.43 + WT, matWallInterior)); // verga portada sala
            fixedArchitectureGroup.add(createBox(4.50, 0.0, 14.43, 4.82, WALL_H, 14.43 + WT, matWallInterior)); // pilar central

            // Portada em Vidro e Alumínio da Sala Interativa (Acesso à Varanda Panorâmica)
            // Aro exterior fixo e calhas estruturais
            fixedArchitectureGroup.add(createBox(0.30, 0.0, 14.43, 0.37, 2.30, 14.49, matFrames)); // aro esquerdo
            fixedArchitectureGroup.add(createBox(4.43, 0.0, 14.43, 4.50, 2.30, 14.49, matFrames)); // aro direito
            fixedArchitectureGroup.add(createBox(0.30, 2.22, 14.43, 4.50, 2.30, 14.49, matFrames)); // calha superior
            fixedArchitectureGroup.add(createBox(0.30, 0.00, 14.43, 4.50, 0.08, 14.49, matFrames)); // calha inferior

            function addLivingWinClickable(mesh) {
                mesh.userData = { type: 'window', windowId: 'living', label: 'Portada da Sala' };
                fixedArchitectureGroup.add(mesh);
                windowClickableObjects.push(mesh);
                return mesh;
            }

            // Painel 1 (Fixo à esquerda: X=0.37 a 1.35)
            addLivingWinClickable(createBox(0.37, 0.08, 14.445, 1.35, 2.22, 14.465, matGlass));
            addLivingWinClickable(createBox(1.32, 0.08, 14.43, 1.38, 2.22, 14.49, matFrames));

            // Painel 3 e 4 (Direita: X=2.40 a 4.43)
            addLivingWinClickable(createBox(2.40, 0.08, 14.445, 3.45, 2.22, 14.465, matGlass));
            addLivingWinClickable(createBox(2.37, 0.08, 14.43, 2.43, 2.22, 14.49, matFrames));
            addLivingWinClickable(createBox(3.42, 0.08, 14.43, 3.48, 2.22, 14.49, matFrames));
            addLivingWinClickable(createBox(3.48, 0.08, 14.445, 4.43, 2.22, 14.465, matGlass));

            // Painel 2: Folha Móvel Deslizante de Passagem para a Varanda (X=1.35 a 2.40)
            const livingWindowGroup = new THREE.Group();
            livingWindowGroup.position.set(0, 0, 0);
            windowStates.living.currentGroup = livingWindowGroup;
            fixedArchitectureGroup.add(livingWindowGroup);

            function addLivingSlidingPart(mesh) {
                mesh.userData = { type: 'window', windowId: 'living', label: 'Portada da Sala' };
                livingWindowGroup.add(mesh);
                windowClickableObjects.push(mesh);
                return mesh;
            }

            addLivingSlidingPart(createBox(1.38, 0.08, 14.465, 2.37, 2.22, 14.485, matGlass)); // vidro de correr
            addLivingSlidingPart(createBox(1.35, 0.08, 14.45, 1.40, 2.22, 14.49, matFrames)); // montante esquerdo
            addLivingSlidingPart(createBox(2.35, 0.08, 14.45, 2.40, 2.22, 14.49, matFrames)); // montante direito
            addLivingSlidingPart(createBox(2.32, 1.00, 14.43, 2.35, 1.25, 14.46, matInox)); // puxador em inox

            // JANELA PANORÂMICA DA COZINHA INTERATIVA DE CORRER (CORREÇÃO ESTRITA):
            // Vão panorâmico de X=4.82 (divisória da sala) até X=6.62 (início da linha de móveis da cozinha)
            fixedArchitectureGroup.add(createBox(4.82, 2.30, 14.43, 6.62, WALL_H, 14.43 + WT, matWallInterior)); // verga superior
            // Aro exterior fixo e calhas
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 14.43, 4.88, 2.30, 14.49, matFrames)); // aro esquerdo
            fixedArchitectureGroup.add(createBox(6.56, 0.0, 14.43, 6.62, 2.30, 14.49, matFrames)); // aro direito encostado aos móveis
            fixedArchitectureGroup.add(createBox(4.82, 0.0, 14.43, 6.62, 0.08, 14.49, matFrames)); // calha inferior
            fixedArchitectureGroup.add(createBox(4.82, 2.22, 14.43, 6.62, 2.30, 14.49, matFrames)); // calha superior

            function addKitchenWinClickable(mesh) {
                mesh.userData = { type: 'window', windowId: 'kitchen', label: 'Janela da Cozinha' };
                fixedArchitectureGroup.add(mesh);
                windowClickableObjects.push(mesh);
                return mesh;
            }

            // Folha fixa direita (X=5.72 a 6.56)
            addKitchenWinClickable(createBox(5.72, 0.08, 14.465, 6.56, 2.22, 14.485, matGlass));
            addKitchenWinClickable(createBox(5.68, 0.08, 14.45, 5.74, 2.22, 14.49, matFrames));

            // Folha móvel de correr esquerda (X=4.88 a 5.70)
            const kitchenWindowGroup = new THREE.Group();
            kitchenWindowGroup.position.set(0, 0, 0);
            windowStates.kitchen.currentGroup = kitchenWindowGroup;
            fixedArchitectureGroup.add(kitchenWindowGroup);

            function addKitchenSlidingPart(mesh) {
                mesh.userData = { type: 'window', windowId: 'kitchen', label: 'Janela da Cozinha' };
                kitchenWindowGroup.add(mesh);
                windowClickableObjects.push(mesh);
                return mesh;
            }

            addKitchenSlidingPart(createBox(4.88, 0.08, 14.435, 5.68, 2.22, 14.455, matGlass)); // vidro de correr
            addKitchenSlidingPart(createBox(4.88, 0.08, 14.42, 4.94, 2.22, 14.46, matFrames)); // aro esquerdo
            addKitchenSlidingPart(createBox(5.64, 0.08, 14.42, 5.70, 2.22, 14.46, matFrames)); // aro direito
            addKitchenSlidingPart(createBox(5.62, 1.05, 14.41, 5.65, 1.25, 14.43, matInox)); // fecho cremona inox
            // Parede sólida Sul apenas na zona atrás dos móveis de cozinha (X=6.62 a 7.22)
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 14.43, 7.22, WALL_H, 14.43 + WT, matWallInterior));

            // ----------------------------------------------------
            // 6. PAREDES INTERIORES & DIVISÓRIAS DOS QUARTOS (CONFORME PLANTA: 3 MÓDULOS DE 3.06m)
            // ----------------------------------------------------
            // Divisória Suite / Quarto do Meio (X=3.06 a 3.18, Z=0.0 a 3.94)
            fixedArchitectureGroup.add(createBox(3.06, 0.0, 0.0, 3.18, WALL_H, 3.94, matWallInterior));
            // Divisória Quarto do Meio / Quarto 2 (X=6.24 a 6.36, Z=0.0 a 3.94)
            fixedArchitectureGroup.add(createBox(6.24, 0.0, 0.0, 6.36, WALL_H, 3.94, matWallInterior));

            // QUARTO DO MEIO (11,95 m²):
            // Vão livre da porta encostado à parede direita (X=5.26 a 6.24, largura de 0.98m - SEM folha de porta)
            fixedArchitectureGroup.add(createBox(5.26, DOOR_H, 3.94, 6.24, WALL_H, 3.94 + WT, matWallInterior)); // verga da porta
            // Pilar divisório entre roupeiro e porta (X=5.14 a 5.26)
            fixedArchitectureGroup.add(createBox(5.14, 0.0, 3.94, 5.26, WALL_H, 3.94 + WT, matWallInterior));
            // Roupeiro embutido encostado ao lado esquerdo (X=3.18 a 5.14, largura 1.96m, profundidade 0.60m)
            fixedArchitectureGroup.add(createBox(3.18, 0.0, 3.34, 5.14, WALL_H, 3.94, matWardrobe));

            // QUARTO 2 (NORDESTE - 13,58 m²):
            // Vão de entrada na parede Sul encostado à esquerda a partir do corredor (X=6.36 a 7.22, largura 0.86m - SEM folha de porta)
            fixedArchitectureGroup.add(createBox(6.36, DOOR_H, 3.94, 7.22, WALL_H, 3.94 + WT, matWallInterior)); // verga
            // Troço sólido a Este da porta até ao nicho (X=7.22 a 7.50)
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 3.94, 7.50, WALL_H, 3.94 + WT, matWallInterior));
            // Nicho do roupeiro embutido a Sul (junto à caixa de elevador)
            fixedArchitectureGroup.add(createBox(7.50, 0.0, 4.54, 9.54, WALL_H, 4.54 + EXT_WT, matWallExterior)); // fundo do nicho
            fixedArchitectureGroup.add(createBox(7.50, 0.0, 3.94, 7.62, WALL_H, 4.54, matWallInterior)); // lateral do nicho
            // Roupeiro embutido do Quarto 2 (X=7.62 a 9.40, profundidade Z=3.96 a 4.52)
            fixedArchitectureGroup.add(createBox(7.62, 0.0, 3.96, 9.40, WALL_H, 4.52, matWardrobe));

            // SUITE PRINCIPAL (14,06 m²):
            // Roupeiro embutido de 4 portas encostado ao LADO ESQUERDO da suite (X=0.0 a 2.00m, Z=3.34 a 3.94m, altura 2.60m)
            fixedArchitectureGroup.add(createBox(0.0, 0.0, 3.34, 2.00, WALL_H, 3.94, matWardrobe));
            // Verga superior da passagem aberta para o vestíbulo (X=2.00 a 3.06m)
            fixedArchitectureGroup.add(createBox(2.00, DOOR_H, 3.94, 3.06, WALL_H, 3.94 + WT, matWallInterior));
            // Parede Este do vestíbulo da suite com VÃO LIVRE da porta da Suite (X=3.06 a 3.18, Z=3.94 a 5.25 - SEM folha de porta)
            fixedArchitectureGroup.add(createBox(3.06, 0.0, 3.94, 3.18, WALL_H, 4.10, matWallInterior));
            fixedArchitectureGroup.add(createBox(3.06, DOOR_H, 3.94, 3.18, WALL_H, 4.95, matWallInterior)); // verga da porta
            fixedArchitectureGroup.add(createBox(3.06, 0.0, 4.95, 3.18, WALL_H, 5.25, matWallInterior));

            // ----------------------------------------------------
            // 7 & 8. PAREDE CONTÍNUA NÃO-DESFASADA DOS WCS (IS01 E IS02) COM A SALA
            // ----------------------------------------------------
            // "As paredes das casas de banho que contactam com a sala não deviam estar desfasadas"
            // Uma parede contínua, unificada e 100% retilínea de X=0.0 a X=5.29 a Z=7.07 a 7.20m (sem qualquer dente/desfase)
            fixedArchitectureGroup.add(createBox(0.0, 0.0, 7.07, 5.29, WALL_H, 7.20, matWallInterior));

            // CASA DE BANHO DA SUITE (IS01 - 5.00 m²):
            // Parede divisória entre IS01 e vestíbulo / IS02 com vão livre (X=1.75 a 1.87, Z=3.85 a 7.07)
            fixedArchitectureGroup.add(createBox(1.75, 0.0, 3.85, 1.87, WALL_H, 4.10, matWallInterior));
            fixedArchitectureGroup.add(createBox(1.75, DOOR_H, 3.85, 1.87, WALL_H, 4.95, matWallInterior)); // verga de entrada
            fixedArchitectureGroup.add(createBox(1.75, 0.0, 4.95, 1.87, WALL_H, 7.07, matWallInterior)); // divisória até à parede contínua Sul

            // Equipamentos Fixos IS01 (CORREÇÃO: LAVATÓRIO NO LADO ESQUERDO)
            // "Corrige o lavatório do WC da suite uma vez que deveria estar do lado esquerdo"
            // A. Móvel suspenso e lavatório no LADO ESQUERDO (canto Noroeste: X=0.05 a 0.75m, Z=3.88 a 5.00m)
            fixedArchitectureGroup.add(createBox(0.05, 0.30, 3.88, 0.75, 0.82, 5.00, matKitchenCabinets)); // móvel suspenso branco
            fixedArchitectureGroup.add(createBox(0.20, 0.82, 4.15, 0.60, 0.95, 4.75, matSanitary)); // bacia cerâmica pousar
            fixedArchitectureGroup.add(createBox(0.04, 0.95, 3.88, 0.06, 2.05, 5.00, matInox)); // espelho amplo com retroiluminação
            fixedArchitectureGroup.add(createBox(0.38, 0.95, 4.15, 0.42, 1.15, 4.25, matInox)); // misturadora cromada

            // B. Base de duche walk-in no canto Sudoeste (X=0.05 a 0.90m, Z=5.25 a 7.05m)
            fixedArchitectureGroup.add(createBox(0.05, 0.0, 5.25, 0.90, 0.06, 7.05, matSanitary)); // base duche
            fixedArchitectureGroup.add(createBox(0.88, 0.0, 5.25, 0.90, 2.10, 7.05, matGlass)); // resguardo vidro temperado walk-in
            fixedArchitectureGroup.add(createBox(0.40, 1.20, 7.00, 0.50, 2.15, 7.05, matInox)); // coluna de duche com chuveiro superior

            // C. Sanita suspensa Sanitana Glam na parede Sul (X=1.05 a 1.50m, Z=6.60 a 7.05m)
            fixedArchitectureGroup.add(createBox(1.05, 0.20, 6.60, 1.50, 0.45, 7.05, matSanitary));
            fixedArchitectureGroup.add(createBox(1.15, 0.80, 7.04, 1.40, 1.00, 7.06, matInox)); // placa de descarga

            // ----------------------------------------------------
            // 8. CASA DE BANHO GERAL (IS02 - 6.00 m²)
            // ----------------------------------------------------
            // Parede Oeste sólida (X=1.75 a 1.87, Z=5.25 a 7.07 - onde encosta a banheira):
            fixedArchitectureGroup.add(createBox(1.75, 0.0, 5.25, 1.87, WALL_H, 7.07, matWallInterior));
            // Parede Este 100% SÓLIDA da IS02 (X=5.17 a 5.29, Z=5.25 a 7.07):
            fixedArchitectureGroup.add(createBox(5.17, 0.0, 5.25, 5.29, WALL_H, 7.07, matWallInterior));
            // Parede Norte (com calha de porta de correr embutida e vão livre de passagem):
            fixedArchitectureGroup.add(createBox(1.87, 0.0, 5.25, 4.25, WALL_H, 5.37, matWallInterior)); // gaveta da calha embutida
            fixedArchitectureGroup.add(createBox(4.25, DOOR_H, 5.25, 5.10, WALL_H, 5.37, matWallInterior)); // verga do vão de entrada
            fixedArchitectureGroup.add(createBox(5.10, 0.0, 5.25, 5.17, WALL_H, 5.37, matWallInterior)); // batente direito

            // CORREDOR DOS QUARTOS & NICHO DA CASA DE BANHO CONFORME PLANTA:
            // As duas pequenas paredes do lado esquerdo (Poente) são rigorosamente PARALELAS e SEGUEM as paredes da casa de banho (IS02):
            // 1. Pequena parede Norte (prolongamento exato da parede Norte da IS02: X=5.29 a 5.83m, Z=5.25 a 5.37m, comprimento 0.54m):
            fixedArchitectureGroup.add(createBox(5.29, 0.0, 5.25, 5.83, WALL_H, 5.37, matWallInterior));
            // 2. Pequena parede Sul (prolongamento exato da parede Sul da IS02: X=5.29 a 5.83m, Z=7.07 a 7.20m, comprimento 0.54m):
            fixedArchitectureGroup.add(createBox(5.29, 0.0, 7.07, 5.83, WALL_H, 7.20, matWallInterior));
            // 3. Verga superior da passagem aberta entre o Corredor dos Quartos e o Hall de Entrada (X=5.83m à parede Este X=7.22m):
            fixedArchitectureGroup.add(createBox(5.83, DOOR_H, 7.07, 7.22, WALL_H, 7.20, matWallInterior));
            // 4. Parede Nascente do corredor (lisa e 100% contínua a X=7.22 a 7.34m, de Z=3.94 a 7.07m, alinhada com o Hall e Cozinha):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 3.94, 7.34, WALL_H, 7.07, matWallInterior));

            // Equipamentos Fixos IS02 (Banheira com resguardo de vidro, móvel com lavatório na parede Este, sanita e bidé a Sul)
            fixedArchitectureGroup.add(createBox(1.89, 0.0, 5.35, 2.64, 0.55, 7.00, matSanitary)); // banheira
            fixedArchitectureGroup.add(createBox(2.64, 0.55, 5.35, 2.66, 2.00, 6.35, matGlass)); // resguardo em vidro da banheira
            fixedArchitectureGroup.add(createBox(3.00, 0.20, 6.65, 3.40, 0.45, 7.05, matSanitary)); // sanita suspensa
            fixedArchitectureGroup.add(createBox(3.70, 0.20, 6.65, 4.10, 0.45, 7.05, matSanitary)); // bidé suspenso
            fixedArchitectureGroup.add(createBox(4.55, 0.30, 5.45, 5.15, 0.82, 6.45, matKitchenCabinets)); // móvel suspenso na parede Este
            fixedArchitectureGroup.add(createBox(4.65, 0.82, 5.70, 5.05, 0.95, 6.20, matSanitary)); // lavatório embutido
            fixedArchitectureGroup.add(createBox(5.15, 0.95, 5.45, 5.17, 2.10, 6.45, matInox)); // espelho amplo

            // ----------------------------------------------------
            // 9. PAREDE DIVISÓRIA COZINHA / SALA & HALL & ENTRADA PRINCIPAL
            // ----------------------------------------------------
            fixedArchitectureGroup.add(createBox(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43, matWallInterior)); // divisória principal sala/cozinha

            // Porta da cozinha encostada à esquerda (vão livre de 85 cm, de X=4.82m até X=5.67m)
            fixedArchitectureGroup.add(createBox(4.82, DOOR_H, 9.43 - WT, 5.67, WALL_H, 9.43, matWallInterior)); // verga superior da porta

            // A. PAREDE DE ENCOSTO DA TRASEIRA DO FRIGORÍFICO (EXATAMENTE 95 CM: de X=5.67m a X=6.62m):
            fixedArchitectureGroup.add(createBox(5.67, 0.0, 9.43 - WT, 6.62, WALL_H, 9.43, matWallInterior));

            // B. PAREDE LATERAL DE ENCOSTO DO FRIGORÍFICO (EXATAMENTE 61 CM: de Z=9.43m a Z=10.04m a X=6.54 a 6.62m):
            fixedArchitectureGroup.add(createBox(6.54, 0.0, 9.43, 6.62, WALL_H, 10.04, matWallInterior));

            // C. PILAR ESTRUTURAL DO CANTO DA COZINHA (CORREÇÃO ESTRITA: É UM PILAR NA REALIDADE, A ÁREA QUADRADA DO CANTO):
            // Pilar sólido de betão de 60x61 cm a X=6.62 a 7.22m, Z=9.43 a 10.04m, altura completa até ao teto (WALL_H=2.60m)
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 9.43, 7.22, WALL_H, 10.04, matWallInterior));

            // D. PAREDE ESTE DA COZINHA E LAVANDARIA (X=7.22 a 7.34m, de Z=9.43 a 14.43m):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43, matWallInterior));

            // E. PAREDE ESTE DO HALL DE ENTRADA E PORTA DE ENTRADA PRINCIPAL DA HABITAÇÃO:
            // Alinhada no mesmo eixo horizontal da parede mais à direita da cozinha (X=7.22m):
            // Troço sólido a Norte da porta (Z=7.20 a 7.55m):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 7.20, 7.34, WALL_H, 7.55, matWallInterior));
            // Vão da Porta de Entrada Principal (largura 90 cm: Z=7.55 a 8.45m):
            fixedArchitectureGroup.add(createBox(7.22, DOOR_H, 7.55, 7.34, WALL_H, 8.45, matWallInterior)); // verga superior
            // Aro da porta blindada:
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 7.55, 7.30, DOOR_H, 7.59, matFrames));
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 8.41, 7.30, DOOR_H, 8.45, matFrames));
            fixedArchitectureGroup.add(createBox(7.22, DOOR_H - 0.04, 7.55, 7.30, DOOR_H, 8.45, matFrames));
            // Folha da porta de entrada de alta segurança:
            fixedArchitectureGroup.add(createBox(7.24, 0.02, 7.59, 7.29, DOOR_H - 0.01, 8.41, matDoor));
            // Puxador vertical em inox escovado:
            fixedArchitectureGroup.add(createBox(7.21, 0.95, 8.28, 7.24, 1.15, 8.32, matInox));
            // Troço sólido a Sul da porta até à cozinha (Z=8.45 a 9.43m):
            fixedArchitectureGroup.add(createBox(7.22, 0.0, 8.45, 7.34, WALL_H, 9.43, matWallInterior));

            // ----------------------------------------------------
            // 10. COZINHA EQUIPADA FIXA (FOTOGRAFIAS COZINHA_1 E COZINHA_2)
            // ----------------------------------------------------
            // Coluna alta de despenseiro, forno e micro-ondas embutidos (CORREÇÃO ESTRITA):
            // "A coluna de forno e microondas deve estar a SUL do pilar estrutural e virada para a esquerda (virada a Oeste)"
            // Encostada à face Sul do pilar (Z=10.04m) e encostada à parede Este (X=6.62 a 7.22m), profundidade 60 cm (Z=10.04 a 10.64m)
            // 1. Módulos de marcenaria da coluna:
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 10.04, 7.22, 0.88, 10.64, matKitchenCabinets)); // gavetão sob o forno
            fixedArchitectureGroup.add(createBox(6.62, 1.45, 10.04, 7.22, 1.50, 10.64, matKitchenCabinets)); // prateleira divisória forno/micro-ondas
            fixedArchitectureGroup.add(createBox(6.62, 1.88, 10.04, 7.22, 2.30, 10.64, matKitchenCabinets)); // armário superior sobre micro-ondas
            fixedArchitectureGroup.add(createBox(7.18, 0.88, 10.04, 7.22, 1.45, 10.64, matKitchenCabinets)); // fundo da coluna
            fixedArchitectureGroup.add(createBox(6.62, 0.88, 10.04, 7.18, 1.45, 10.07, matKitchenCabinets)); // ilharga lateral Norte
            fixedArchitectureGroup.add(createBox(6.62, 0.88, 10.61, 7.18, 1.45, 10.64, matKitchenCabinets)); // ilharga lateral Sul

            // 2. Micro-ondas de encastrar na face Oeste (Y=1.50 a 1.88m, Z=10.07 a 10.61m):
            fixedArchitectureGroup.add(createBox(6.612, 1.50, 10.07, 7.18, 1.88, 10.61, matFrames));
            fixedArchitectureGroup.add(createBox(6.58, 1.82, 10.14, 6.612, 1.86, 10.54, matInox)); // Painel touch e comando

            // 3. Interior da cavidade do Forno Multifunções (X=6.63 a 7.17, Y=0.885 a 1.445, Z=10.075 a 10.605):
            fixedArchitectureGroup.add(createBox(6.63, 0.885, 10.075, 7.17, 1.445, 10.605, matOvenCavity)); // esmalte escuro interior
            // Grelhas e tabuleiro cromados interiores
            fixedArchitectureGroup.add(createBox(6.65, 0.93, 10.10, 7.15, 0.95, 10.58, matOvenCavity)); // tabuleiro esmaltado
            fixedArchitectureGroup.add(createBox(6.65, 1.06, 10.10, 7.15, 1.07, 10.58, matInox)); // grelha cromada nível 2
            fixedArchitectureGroup.add(createBox(6.65, 1.23, 10.10, 7.15, 1.24, 10.58, matInox)); // grelha cromada nível 4

            // Luz interior de halogéneo do Forno (ativa-se ao abrir a porta)
            ovenInteriorPointLight = new THREE.PointLight(0xFFAA33, 0.0, 1.8);
            ovenInteriorPointLight.position.set(6.85, 1.35, 10.34);
            fixedArchitectureGroup.add(ovenInteriorPointLight);

            // 4. Porta do Forno Interativa Rebatível (Pivot inferior na face Oeste: X=6.62, Y=0.88, Z=10.34):
            ovenDoorGroup = new THREE.Group();
            ovenDoorGroup.position.set(6.62, 0.88, 10.34);
            fixedArchitectureGroup.add(ovenDoorGroup);

            function addOvenPart(mesh) {
                mesh.userData = { type: 'oven' };
                ovenDoorGroup.add(mesh);
                ovenClickableObjects.push(mesh);
                return mesh;
            }

            // Vidro e aro da porta (coordenadas locais relativas ao pivot inferior central)
            addOvenPart(createBox(-0.018, 0.0, -0.27, 0.0, 0.57, 0.27, matFrames)); // aro e vidro escuro
            addOvenPart(createBox(-0.019, 0.08, -0.21, -0.001, 0.46, 0.21, matGlass)); // visor transparente
            addOvenPart(createBox(-0.020, 0.47, -0.27, 0.0, 0.57, 0.27, matFridgeDarkTrim)); // painel superior de comandos
            addOvenPart(createBox(-0.045, 0.51, -0.20, -0.018, 0.54, 0.20, matInox)); // puxador horizontal em inox

            // Bancada inferior corrida na parede Este (a Sul da coluna de fornos: X=6.62 a 7.22, Z=10.64 a 14.30)
            fixedArchitectureGroup.add(createBox(6.62, 0.0, 10.64, 7.22, 0.88, 14.30, matKitchenCabinets));
            // Bancada de trabalho em compósito de quartzo claro
            fixedArchitectureGroup.add(createBox(6.60, 0.88, 10.64, 7.22, 0.92, 14.30, matKitchenCounter));
            // Placa de indução encastrada na bancada
            fixedArchitectureGroup.add(createBox(6.68, 0.92, 11.10, 7.16, 0.925, 11.70, matFrames));
            // Painel entre bancadas (Backsplash em tom areia/bege quente - idêntico a cozinha_1.jpeg)
            fixedArchitectureGroup.add(createBox(7.18, 0.92, 10.64, 7.22, 1.50, 14.30, matKitchenBacksplash));
            // Armários superiores suspensos em lacado branco
            fixedArchitectureGroup.add(createBox(6.87, 1.50, 10.64, 7.22, 2.30, 14.30, matKitchenCabinets));
            // Lava-louça em inox encastrado com torneira monocomando cromada
            fixedArchitectureGroup.add(createBox(6.70, 0.92, 12.30, 7.15, 0.93, 12.90, matInox));
            fixedArchitectureGroup.add(createBox(6.90, 0.93, 12.57, 6.94, 1.25, 12.63, matInox));
        }

        buildFixedArchitecture();

        function buildLooseFurniture() {
            // ----------------------------------------------------
            // 1. SALA COMUM: SOFÁ ENCOSTADO À PAREDE, CHAISE-LONGUE A NORTE E COR VERDE
            // ----------------------------------------------------
            // "Encosta o sofá à parede e muda a posição da chaiselong para a outra ponta do sofá e muda também a sua cor para verde"
            // A. MÓVEL DE TV EM FOLHA DE FREIXO ESCURO + ESTANTE À DIREITA (1 OU 2 COLUNAS, TV SEMPRE CENTRADA)
            looseFurnitureGroup.add(tvUnitGroup);
            looseFurnitureGroup.add(tvGroup);

            function addTvPart(group, mesh) {
                mesh.userData = { type: 'tv' };
                group.add(mesh);
                tvClickableObjects.push(mesh);
                return mesh;
            }

            // Base / Pé Slim One Connect da Samsung 77S95H recuada para a parte traseira do móvel (Y=0.45 m, centro Z=12.25)
            addTvPart(tvGroup, createBox(0.04, 0.45, 11.88, 0.26, 0.466, 12.62, matFrames));
            addTvPart(tvGroup, createBox(0.075, 0.466, 12.16, 0.13, 0.85, 12.34, matFrames));
            addTvPart(tvGroup, createBox(0.125, 0.49, 11.358, 0.152, 1.54, 13.142, matFrames));
            addTvPart(tvGroup, createBox(0.152, 0.498, 11.366, 0.155, 1.532, 13.134, matOledScreen));

            // Inicializa o conjunto Móvel de TV + Estante com 2 colunas (ajustando o lado esquerdo para centrar a TV)
            buildTvUnit(2);

            // CORTINAS BRANCAS ATÉ AO CHÃO NA PORTADA DA SALA (abrem ao meio ao clique)
            // Calha discreta de teto (X=0.25 a 4.55 m, Y=2.57 a 2.60 m, Z=14.31 a 14.37 m)
            looseFurnitureGroup.add(createBox(0.25, 2.57, 14.31, 4.55, 2.60, 14.37, matFrames));

            curtainLeftGroup = new THREE.Group();
            curtainLeftGroup.position.set(0.26, 0, 14.34);
            looseFurnitureGroup.add(curtainLeftGroup);

            curtainRightGroup = new THREE.Group();
            curtainRightGroup.position.set(4.54, 0, 14.34);
            looseFurnitureGroup.add(curtainRightGroup);

            function addCurtainPart(group, mesh) {
                mesh.userData = { type: 'curtain' };
                mesh.castShadow = true;
                mesh.receiveShadow = true;
                group.add(mesh);
                curtainClickableObjects.push(mesh);
                return mesh;
            }

            const curtainPanelW = 2.14; // 0.26..2.40 e 2.40..4.54 (encontram-se ao meio em X=2.40 m)
            function buildWavyCurtainMesh(xStart, xEnd) {
                const segs = 80;
                const amp = 0.036;
                const waves = 9.5;
                const thickness = 0.007;
                const shape = new THREE.Shape();
                for (let i = 0; i <= segs; i++) {
                    const t = i / segs;
                    const x = xStart + (xEnd - xStart) * t;
                    const z = amp * Math.sin(t * Math.PI * 2 * waves);
                    if (i === 0) shape.moveTo(x, z);
                    else shape.lineTo(x, z);
                }
                for (let i = segs; i >= 0; i--) {
                    const t = i / segs;
                    const x = xStart + (xEnd - xStart) * t;
                    const z = amp * Math.sin(t * Math.PI * 2 * waves) - thickness;
                    shape.lineTo(x, z);
                }
                shape.closePath();
                const geo = new THREE.ExtrudeGeometry(shape, { depth: 2.555, bevelEnabled: false, steps: 1 });
                geo.rotateX(-Math.PI / 2);
                const mesh = new THREE.Mesh(geo, matWhiteCurtain);
                mesh.position.y = 0.015;
                return mesh;
            }
            addCurtainPart(curtainLeftGroup, buildWavyCurtainMesh(0, curtainPanelW));
            addCurtainPart(curtainRightGroup, buildWavyCurtainMesh(-curtainPanelW, 0));

            // TAPETE BEGE TAUPE DA ZONA DE ESTAR (Grande Formato 3.40 x 3.70 m em Lã/Bouclé com Padrão Geométrico)
            // Rigorosamente centrado entre a Parede Poente (X=0.00 m) e a Parede Nascente (X=4.70 m) da Sala:
            // Centro exato em X=2.35 m -> X=0.65 m a X=4.05 m (margem idêntica de 65 cm para ambas as paredes!)
            // Centrado também em Z com o Sofá Keen de 3,00 m (Z=10.75 a 13.75 m): Z=10.40 a 14.10 m (margem de 35 cm a Norte e Sul)
            looseFurnitureGroup.add(createBox(0.65, 0.002, 10.40, 4.05, 0.016, 14.10, matRugLiving));

            // 1.1A POLTRONA GIRATÓRIA LILLESÄTER (IKEA - Axvall branco-bege: 70 x 79 x 71 cm)
            // Em cima do tapete entre a Televisão e o Sofá (X=1.45 m, Z=10.98 m), orientada para a Mesa Petra e Sofá
            lillesaterSwivelTargetRot = Math.PI * 0.22;
            lillesaterGroup = new THREE.Group();
            lillesaterGroup.position.set(1.45, 0, 10.98);
            lillesaterGroup.rotation.y = lillesaterSwivelTargetRot;
            looseFurnitureGroup.add(lillesaterGroup);

            function addLillesaterPart(mesh) {
                mesh.userData = { type: 'lillesater' };
                mesh.castShadow = true;
                mesh.receiveShadow = true;
                lillesaterGroup.add(mesh);
                loungeClickableObjects.push(mesh);
                return mesh;
            }

            // Base giratória discreta com haste central (Y=0.00 a 0.12 m)
            const lillBase = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.27, 0.035, 32), matFrames);
            lillBase.position.set(0, 0.0175, 0);
            addLillesaterPart(lillBase);

            const lillStem = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.055, 0.09, 20), matFrames);
            lillStem.position.set(0, 0.08, 0);
            addLillesaterPart(lillStem);

            // Base estofada inferior arredondada (Y=0.12 a 0.29 m)
            const lillShellGeo = new THREE.CylinderGeometry(0.34, 0.32, 0.17, 32);
            lillShellGeo.scale(1.0, 1.0, 1.08);
            const lillShell = new THREE.Mesh(lillShellGeo, matLillesaterBoucle);
            lillShell.position.set(0, 0.205, 0);
            addLillesaterPart(lillShell);

            // Almofada de assento distinta e confortável (Y=0.29 a 0.42 m, avança para a frente +Z)
            const lillSeatGeo = new THREE.CylinderGeometry(0.305, 0.315, 0.12, 32);
            lillSeatGeo.scale(0.98, 1.0, 1.06);
            const lillSeat = new THREE.Mesh(lillSeatGeo, matLillesaterBoucle);
            lillSeat.position.set(0, 0.355, 0.035);
            addLillesaterPart(lillSeat);

            // Encosto e braços curvos em U aberto para a frente (+Z totalmente aberto!)
            const lillBackShape = new THREE.Shape();
            const rOut = 0.355;
            const rIn = 0.235;
            lillBackShape.absarc(0, 0, rOut, 0, Math.PI, false); // Arco exterior nas costas (-Y no shape -> -Z após rotateX)
            lillBackShape.lineTo(-rIn, 0);
            lillBackShape.absarc(0, 0, rIn, Math.PI, 0, true);   // Arco interior do assento
            lillBackShape.closePath();

            const lillBackGeo = new THREE.ExtrudeGeometry(lillBackShape, {
                depth: 0.37,
                bevelEnabled: true,
                bevelSegments: 5,
                steps: 1,
                bevelSize: 0.032,
                bevelThickness: 0.032
            });
            lillBackGeo.rotateX(-Math.PI / 2); // Extrusão sobe em +Y, arco fica em -Z (costas) e frente +Z fica aberta!
            lillBackGeo.scale(1.0, 1.0, 1.12);
            const lillBackMesh = new THREE.Mesh(lillBackGeo, matLillesaterBoucle);
            lillBackMesh.position.set(0, 0.30, 0.01);
            addLillesaterPart(lillBackMesh);

            // 1.1A-2 CADEIRÃO SEMELHANTE SEM COSTAS (Pufe Giratório Axvall branco-bege: 70 x 70 x 42 cm)
            // Em cima do tapete no lado oposto da mesa de centro (X=1.45 m, Z=13.52 m)
            const poufGroup = new THREE.Group();
            poufGroup.position.set(1.45, 0, 13.52);
            looseFurnitureGroup.add(poufGroup);

            function addPoufPart(mesh) {
                mesh.userData = { type: 'lillesater-pouf' };
                mesh.castShadow = true;
                mesh.receiveShadow = true;
                poufGroup.add(mesh);
                loungeClickableObjects.push(mesh);
                return mesh;
            }

            const poufBase = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.27, 0.035, 32), matFrames);
            poufBase.position.set(0, 0.0175, 0);
            addPoufPart(poufBase);

            const poufStem = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.055, 0.09, 20), matFrames);
            poufStem.position.set(0, 0.08, 0);
            addPoufPart(poufStem);

            const poufLower = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.32, 0.17, 32), matLillesaterBoucle);
            poufLower.position.set(0, 0.205, 0);
            addPoufPart(poufLower);

            const poufCushion = new THREE.Mesh(new THREE.CylinderGeometry(0.325, 0.335, 0.125, 32), matLillesaterBoucle);
            poufCushion.position.set(0, 0.355, 0);
            addPoufPart(poufCushion);

            const poufRim = new THREE.Mesh(new THREE.TorusGeometry(0.31, 0.025, 12, 32), matLillesaterBoucle);
            poufRim.rotation.x = Math.PI / 2;
            poufRim.position.set(0, 0.40, 0);
            addPoufPart(poufRim);

            // 1.1B MESA DE CENTRO ORGÂNICA PETRA (Gato Preto - 100 x 64 x 38 cm, efeito mármore/pedra bege)
            // Centrada na zona de estar sobre o tapete (X=2.15 m, Z=12.25 m)
            const petraGroup = new THREE.Group();
            petraGroup.position.set(2.15, 0, 12.25);
            looseFurnitureGroup.add(petraGroup);

            function addPetraPart(mesh) {
                mesh.userData = { type: 'petra-table' };
                mesh.castShadow = true;
                mesh.receiveShadow = true;
                petraGroup.add(mesh);
                loungeClickableObjects.push(mesh);
                return mesh;
            }

            // Contorno orgânico fluido (100 cm comprimento em Z, 64 cm largura em X)
            const petraPts = [
                new THREE.Vector2(-0.30, -0.18),
                new THREE.Vector2(-0.18, -0.46),
                new THREE.Vector2( 0.08, -0.50),
                new THREE.Vector2( 0.28, -0.34),
                new THREE.Vector2( 0.32,  0.02),
                new THREE.Vector2( 0.24,  0.38),
                new THREE.Vector2( 0.00,  0.50),
                new THREE.Vector2(-0.24,  0.40),
                new THREE.Vector2(-0.32,  0.12)
            ];
            const petraSpline = new THREE.SplineCurve(petraPts);
            const petraShape = new THREE.Shape(petraSpline.getPoints(48));
            const petraTopGeo = new THREE.ExtrudeGeometry(petraShape, {
                depth: 0.032,
                bevelEnabled: true,
                bevelSegments: 4,
                steps: 1,
                bevelSize: 0.012,
                bevelThickness: 0.010
            });
            petraTopGeo.rotateX(Math.PI / 2);
            const petraTop = new THREE.Mesh(petraTopGeo, matPetraStone);
            petraTop.position.set(0, 0.37, 0); // Topo final a 38 cm
            addPetraPart(petraTop);

            // 3 pés escultóricos orgânicos em magnésia efeito pedra (Y=0.00 a 0.34 m)
            const petraLegPositions = [
                { x: -0.06, z: -0.25, rx: 0.11, rz: 0.13 },
                { x:  0.10, z:  0.05, rx: 0.12, rz: 0.11 },
                { x: -0.05, z:  0.27, rx: 0.10, rz: 0.12 }
            ];
            petraLegPositions.forEach(lp => {
                const legGeo = new THREE.CylinderGeometry(0.9, 1.0, 0.34, 24);
                legGeo.scale(lp.rx, 1.0, lp.rz);
                const legMesh = new THREE.Mesh(legGeo, matPetraStone);
                legMesh.position.set(lp.x, 0.17, lp.z);
                addPetraPart(legMesh);
            });

            // Apontamento decorativo sobre a Mesa Petra (livro de arte e vela cerâmica)
            addPetraPart(createBox(-0.08, 0.38, -0.14, 0.10, 0.405, 0.08, matSanitary));
            addPetraPart(createBox(-0.06, 0.405, -0.12, 0.08, 0.425, 0.06, matFrames));
            const candleMesh = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.07, 20), matPlantPot);
            candleMesh.position.set(0.05, 0.415, 0.18);
            addPetraPart(candleMesh);


            // 1.2 UNIDADE DE AR CONDICIONADO (AC SPLIT MURAL)
            // Na parede do Sofá (Parede Este X=4.70 m), à esquerda do mesmo (Z=9.67 a 10.53 m, altura Y=2.15 a 2.45 m)
            const acGroup = new THREE.Group();
            looseFurnitureGroup.add(acGroup);

            function regAcPart(mesh) {
                mesh.userData = { type: 'ac-unit' };
                acGroup.add(mesh);
                acClickableObjects.push(mesh);
                return mesh;
            }

            // Chassis principal aerodinâmico em branco puro acetinado
            regAcPart(createBox(4.49, 2.16, 9.68, 4.69, 2.44, 10.52, matAcBody));
            // Painel frontal suavemente curvado
            regAcPart(createBox(4.475, 2.17, 9.69, 4.49, 2.43, 10.51, matAcBody));
            // Aba de insuflação de ar inferior (defletor motorizado)
            regAcPart(createBox(4.48, 2.15, 9.71, 4.56, 2.175, 10.49, matAcTrim));
            // Grelha superior de aspiração de ar
            regAcPart(createBox(4.50, 2.44, 9.72, 4.68, 2.45, 10.48, matAcTrim));
            // Display digital LED em azul suave
            regAcPart(createBox(4.472, 2.27, 10.28, 4.475, 2.33, 10.36, matAcLed));
            // Logótipo / friso metalizado
            regAcPart(createBox(4.472, 2.29, 9.78, 4.475, 2.31, 9.88, matAcTrim));
            // Suporte de fixação mural traseiro
            regAcPart(createBox(4.69, 2.18, 9.70, 4.70, 2.42, 10.50, matFrames));

            // B. MÓVEL CONSOLA E SOFÁ KEEN DINÂMICO (CHAISE A SUL, CENTRADO COM A TV Z=12.25)
            looseFurnitureGroup.add(sofaConsoleTableGroup);
            looseFurnitureGroup.add(sofaKeenGroup);

            buildSofaKeen(3.00);

            // B.2 CANDEEIRO DE PÉ À DIREITA DO SOFÁ (ÅRSTID vs HEKTAR)
            floorLampMasterGroup.position.set(4.32, 0, 10.52);
            looseFurnitureGroup.add(floorLampMasterGroup);
            floorLampMasterGroup.add(floorLampArstidGroup);
            floorLampMasterGroup.add(floorLampHektarGroup);

            function addLampPart(group, mesh) {
                mesh.userData = { type: 'floor-lamp' };
                mesh.castShadow = true;
                mesh.receiveShadow = true;
                group.add(mesh);
                lampClickableObjects.push(mesh);
                return mesh;
            }

            // Modelo 1: IKEA ÅRSTID (Latão / Branco • Altura 155 cm, Base Ø28 cm, Abajur Ø36 cm)
            const arstidBase = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.145, 0.025, 28), matBrass);
            arstidBase.position.y = 0.0125;
            addLampPart(floorLampArstidGroup, arstidBase);

            const arstidPole = new THREE.Mesh(new THREE.CylinderGeometry(0.013, 0.016, 1.32, 16), matBrass);
            arstidPole.position.y = 0.685;
            addLampPart(floorLampArstidGroup, arstidPole);

            const arstidRing = new THREE.Mesh(new THREE.TorusGeometry(0.025, 0.005, 8, 16), matBrass);
            arstidRing.position.set(0, 1.24, -0.02);
            addLampPart(floorLampArstidGroup, arstidRing);

            const arstidShade = new THREE.Mesh(new THREE.CylinderGeometry(0.125, 0.18, 0.28, 32, 1, true), matLampShadeWhite);
            arstidShade.position.y = 1.41; // Topo exato a 1.55 m
            addLampPart(floorLampArstidGroup, arstidShade);

            const arstidBulb = new THREE.Mesh(new THREE.SphereGeometry(0.032, 12, 12), matHektarBulb);
            arstidBulb.position.y = 1.39;
            addLampPart(floorLampArstidGroup, arstidBulb);

            // Modelo 2: IKEA HEKTAR (3 Projetores Cinzento Escuro • Altura 176 cm, Base Ø30 cm, Focos Ø16 cm)
            const hektarBase = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.155, 0.03, 28), matHektarDarkGrey);
            hektarBase.position.y = 0.015;
            addLampPart(floorLampHektarGroup, hektarBase);

            const hektarPole = new THREE.Mesh(new THREE.CylinderGeometry(0.017, 0.020, 1.73, 16), matHektarDarkGrey);
            hektarPole.position.y = 0.895; // Topo a 1.76 m
            addLampPart(floorLampHektarGroup, hektarPole);

            const hektarSpots = [
                { y: 1.18, rotY: -Math.PI * 0.65, rotZ: 0.45 },
                { y: 1.44, rotY: -Math.PI * 0.25, rotZ: 0.55 },
                { y: 1.66, rotY:  Math.PI * 0.20, rotZ: 0.35 }
            ];
            hektarSpots.forEach(sp => {
                const spotPivot = new THREE.Group();
                spotPivot.position.set(0, sp.y, 0);
                spotPivot.rotation.y = sp.rotY;
                floorLampHektarGroup.add(spotPivot);

                const arm = new THREE.Mesh(new THREE.CylinderGeometry(0.008, 0.008, 0.11, 10), matHektarDarkGrey);
                arm.rotation.z = Math.PI / 2;
                arm.position.set(0.055, 0, 0);
                addLampPart(spotPivot, arm);

                const headGroup = new THREE.Group();
                headGroup.position.set(0.11, 0, 0);
                headGroup.rotation.z = sp.rotZ;
                spotPivot.add(headGroup);

                const cone = new THREE.Mesh(new THREE.CylinderGeometry(0.032, 0.08, 0.17, 24), matHektarDarkGrey);
                cone.position.y = -0.04;
                addLampPart(headGroup, cone);

                const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.026, 12, 10), matHektarBulb);
                bulb.position.y = -0.09;
                addLampPart(headGroup, bulb);
            });

            floorLampArstidGroup.visible = true;
            floorLampHektarGroup.visible = false;

            // C. MESA DE JANTAR OVAL EXTENSÍVEL NUVETA (SKLUM) - 2 MODELOS (180↔240 cm e 220↔280 cm)
            diningTableMasterGroup.position.set(2.40, 0, 8.65);
            looseFurnitureGroup.add(diningTableMasterGroup);
            diningTableMasterGroup.add(table220ModelGroup);
            diningTableMasterGroup.add(table180ModelGroup);
            diningTableMasterGroup.add(tableCenterLeafGroup);

            function addTablePart(group, mesh) {
                mesh.userData = { type: 'dining-table' };
                group.add(mesh);
                tableClickableObjects.push(mesh);
                return mesh;
            }

            const rTable = 0.55;
            const extrudeSettingsTable = {
                depth: 0.03,
                bevelEnabled: true,
                bevelSegments: 4,
                steps: 1,
                bevelSize: 0.010,
                bevelThickness: 0.008
            };

            function buildNuvetaModel(modelGroup, westHalfGrp, eastHalfGrp, halfStraight, legOffset, railHalf) {
                const legGeo1 = new THREE.CylinderGeometry(0.18, 0.22, 0.73, 32);
                legGeo1.scale(0.70, 1.0, 1.35);
                const legMesh1 = new THREE.Mesh(legGeo1, matAshWood);
                legMesh1.position.set(-legOffset, 0.365, 0);
                legMesh1.castShadow = true;
                legMesh1.receiveShadow = true;
                addTablePart(modelGroup, legMesh1);

                const legGeo2 = new THREE.CylinderGeometry(0.18, 0.22, 0.73, 32);
                legGeo2.scale(0.70, 1.0, 1.35);
                const legMesh2 = new THREE.Mesh(legGeo2, matAshWood);
                legMesh2.position.set(legOffset, 0.365, 0);
                legMesh2.castShadow = true;
                legMesh2.receiveShadow = true;
                addTablePart(modelGroup, legMesh2);

                addTablePart(modelGroup, createBox(-railHalf, 0.69, -0.15, railHalf, 0.73, 0.15, matAshWood));

                const westShape = new THREE.Shape();
                westShape.moveTo(0, rTable);
                westShape.lineTo(-halfStraight, rTable);
                westShape.absarc(-halfStraight, 0, rTable, Math.PI / 2, 3 * Math.PI / 2, false);
                westShape.lineTo(0, -rTable);
                westShape.lineTo(0, rTable);
                const geoWest = new THREE.ExtrudeGeometry(westShape, extrudeSettingsTable);
                geoWest.rotateX(Math.PI / 2);
                const meshWest = new THREE.Mesh(geoWest, matAshWood);
                meshWest.position.set(0, 0.73 + 0.03, 0);
                meshWest.castShadow = true;
                meshWest.receiveShadow = true;
                addTablePart(westHalfGrp, meshWest);
                modelGroup.add(westHalfGrp);

                const eastShape = new THREE.Shape();
                eastShape.moveTo(0, -rTable);
                eastShape.lineTo(halfStraight, -rTable);
                eastShape.absarc(halfStraight, 0, rTable, -Math.PI / 2, Math.PI / 2, false);
                eastShape.lineTo(0, rTable);
                eastShape.lineTo(0, -rTable);
                const geoEast = new THREE.ExtrudeGeometry(eastShape, extrudeSettingsTable);
                geoEast.rotateX(Math.PI / 2);
                const meshEast = new THREE.Mesh(geoEast, matAshWood);
                meshEast.position.set(0, 0.73 + 0.03, 0);
                meshEast.castShadow = true;
                meshEast.receiveShadow = true;
                addTablePart(eastHalfGrp, meshEast);
                modelGroup.add(eastHalfGrp);
            }

            // Modelo 220 ↔ 280 cm (padrão)
            buildNuvetaModel(table220ModelGroup, tableWest220Group, tableEast220Group, 0.55, 0.65, 0.85);
            // Modelo 180 ↔ 240 cm
            buildNuvetaModel(table180ModelGroup, tableWest180Group, tableEast180Group, 0.35, 0.50, 0.65);

            // Folha de Extensão Central partilhada (60 cm: X=-0.30 a +0.30)
            const centerShape = new THREE.Shape();
            centerShape.moveTo(-0.30, -rTable);
            centerShape.lineTo(0.30, -rTable);
            centerShape.lineTo(0.30, rTable);
            centerShape.lineTo(-0.30, rTable);
            centerShape.lineTo(-0.30, -rTable);
            const geoCenter = new THREE.ExtrudeGeometry(centerShape, extrudeSettingsTable);
            geoCenter.rotateX(Math.PI / 2);
            const meshCenter = new THREE.Mesh(geoCenter, matAshWood);
            meshCenter.position.set(0, 0.73 + 0.03, 0);
            meshCenter.castShadow = true;
            meshCenter.receiveShadow = true;
            addTablePart(tableCenterLeafGroup, meshCenter);

            table220ModelGroup.visible = true;
            table180ModelGroup.visible = false;
            tableCenterLeafGroup.position.set(0, 0, 0);
            tableCenterLeafGroup.scale.set(0.001, 1, 1);
            tableCenterLeafGroup.visible = false;

            // Jarra com flores no centro da Mesa de Jantar Nuveta (tons coordenados com a sala)
            diningTableMasterGroup.add(createFlowerVase(0, 0.76, 0, 1.0));

            // 3. 6 CADEIRAS DE JANTAR AURA (adaptadas a ambos os modelos 180↔240 e 220↔280)
            const chairsConfig = [
                {
                    m220: {
                        retracted: { tucked: { x: 1.26, z: 8.65 }, pulled: { x: 0.84, z: 8.65 }, rotY: Math.PI / 2 },
                        extended:  { tucked: { x: 1.40, z: 8.06 }, pulled: { x: 1.40, z: 7.64 }, rotY: 0 }
                    },
                    m180: {
                        retracted: { tucked: { x: 1.46, z: 8.65 }, pulled: { x: 1.04, z: 8.65 }, rotY: Math.PI / 2 },
                        extended:  { tucked: { x: 1.65, z: 8.06 }, pulled: { x: 1.65, z: 7.64 }, rotY: 0 }
                    }
                },
                {
                    m220: {
                        retracted: { tucked: { x: 2.00, z: 8.06 }, pulled: { x: 2.00, z: 7.64 }, rotY: 0 },
                        extended:  { tucked: { x: 2.40, z: 8.06 }, pulled: { x: 2.40, z: 7.64 }, rotY: 0 }
                    },
                    m180: {
                        retracted: { tucked: { x: 2.10, z: 8.06 }, pulled: { x: 2.10, z: 7.64 }, rotY: 0 },
                        extended:  { tucked: { x: 2.40, z: 8.06 }, pulled: { x: 2.40, z: 7.64 }, rotY: 0 }
                    }
                },
                {
                    m220: {
                        retracted: { tucked: { x: 2.80, z: 8.06 }, pulled: { x: 2.80, z: 7.64 }, rotY: 0 },
                        extended:  { tucked: { x: 3.40, z: 8.06 }, pulled: { x: 3.40, z: 7.64 }, rotY: 0 }
                    },
                    m180: {
                        retracted: { tucked: { x: 2.70, z: 8.06 }, pulled: { x: 2.70, z: 7.64 }, rotY: 0 },
                        extended:  { tucked: { x: 3.15, z: 8.06 }, pulled: { x: 3.15, z: 7.64 }, rotY: 0 }
                    }
                },
                {
                    m220: {
                        retracted: { tucked: { x: 2.00, z: 9.24 }, pulled: { x: 2.00, z: 9.66 }, rotY: Math.PI },
                        extended:  { tucked: { x: 1.40, z: 9.24 }, pulled: { x: 1.40, z: 9.66 }, rotY: Math.PI }
                    },
                    m180: {
                        retracted: { tucked: { x: 2.10, z: 9.24 }, pulled: { x: 2.10, z: 9.66 }, rotY: Math.PI },
                        extended:  { tucked: { x: 1.65, z: 9.24 }, pulled: { x: 1.65, z: 9.66 }, rotY: Math.PI }
                    }
                },
                {
                    m220: {
                        retracted: { tucked: { x: 2.80, z: 9.24 }, pulled: { x: 2.80, z: 9.66 }, rotY: Math.PI },
                        extended:  { tucked: { x: 2.40, z: 9.24 }, pulled: { x: 2.40, z: 9.66 }, rotY: Math.PI }
                    },
                    m180: {
                        retracted: { tucked: { x: 2.70, z: 9.24 }, pulled: { x: 2.70, z: 9.66 }, rotY: Math.PI },
                        extended:  { tucked: { x: 2.40, z: 9.24 }, pulled: { x: 2.40, z: 9.66 }, rotY: Math.PI }
                    }
                },
                {
                    m220: {
                        retracted: { tucked: { x: 3.54, z: 8.65 }, pulled: { x: 3.96, z: 8.65 }, rotY: 3 * Math.PI / 2 },
                        extended:  { tucked: { x: 3.40, z: 9.24 }, pulled: { x: 3.40, z: 9.66 }, rotY: Math.PI }
                    },
                    m180: {
                        retracted: { tucked: { x: 3.34, z: 8.65 }, pulled: { x: 3.76, z: 8.65 }, rotY: 3 * Math.PI / 2 },
                        extended:  { tucked: { x: 3.15, z: 9.24 }, pulled: { x: 3.15, z: 9.66 }, rotY: Math.PI }
                    }
                }
            ];

            chairsConfig.forEach((cfg, idx) => {
                const chair = createAuraChair(idx, cfg.m220.retracted, cfg.m220.extended);
                chair.userData.cfg220 = cfg.m220;
                chair.userData.cfg180 = cfg.m180;
                looseFurnitureGroup.add(chair);
            });

            // ========================================================
            // E. APARADOR ILDARA 170x45 CM - SKLUM (Madeira de Mangueira + Vidro Estriado + Puxadores Pretos)
            // Encostado à parede Oeste da sala (X=0.00 a 0.45 m, Z=7.90 a 9.60 m, centro Z=8.75 m)
            // ========================================================
            sideboardIldaraGroup.position.z = -0.10; // Centrado com o eixo horizontal da Mesa de Jantar (Z=8.65 m)
            looseFurnitureGroup.add(sideboardIldaraGroup);

            function addSideboardPart(mesh) {
                mesh.userData = { type: 'sideboard' };
                sideboardIldaraGroup.add(mesh);
                sideboardClickableObjects.push(mesh);
                return mesh;
            }

            // Pés em madeira de mangueira com tacos de proteção pretos (Y=0.00 a 0.15 m)
            const ildaraLegsZ = [7.94, 8.73, 9.52];
            const ildaraLegsX = [0.03, 0.39];
            ildaraLegsZ.forEach(lz => {
                ildaraLegsX.forEach(lx => {
                    addSideboardPart(createBox(lx, 0.01, lz, lx + 0.04, 0.15, lz + 0.04, matAshWood));
                    addSideboardPart(createBox(lx, 0.00, lz, lx + 0.04, 0.01, lz + 0.04, matFrames));
                });
            });

            // Estrutura principal em Madeira de Mangueira (X=0.00 a 0.45 m, Z=7.90 a 9.60 m, Y=0.15 a 0.78 m)
            addSideboardPart(createBox(0.00, 0.15, 7.90, 0.45, 0.175, 9.60, matAshWood)); // Base
            addSideboardPart(createBox(0.00, 0.755, 7.90, 0.455, 0.78, 9.60, matAshWood)); // Tampo superior
            addSideboardPart(createBox(0.00, 0.175, 7.90, 0.45, 0.755, 7.925, matAshWood)); // Lateral Norte
            addSideboardPart(createBox(0.00, 0.175, 9.575, 0.45, 0.755, 9.60, matAshWood)); // Lateral Sul
            addSideboardPart(createBox(0.00, 0.175, 7.925, 0.02, 0.755, 9.575, matAshWood)); // Painel traseiro (Parede Oeste)
            addSideboardPart(createBox(0.02, 0.175, 8.74, 0.42, 0.755, 8.76, matAshWood)); // Divisória central
            // Prateleira fixa interior visível através do vidro estriado
            addSideboardPart(createBox(0.02, 0.455, 7.925, 0.40, 0.475, 8.74, matAshWood));
            addSideboardPart(createBox(0.02, 0.455, 8.76, 0.40, 0.475, 9.575, matAshWood));

            // 4 Portas em Madeira de Mangueira + Vidro Temperado Estriado + Puxadores Pretos (viradas a Este +X)
            const ildaraDoors = [
                { z1: 7.930, z2: 8.332, handleZ: 8.305 },
                { z1: 8.338, z2: 8.738, handleZ: 8.365 },
                { z1: 8.762, z2: 9.162, handleZ: 9.135 },
                { z1: 9.168, z2: 9.570, handleZ: 9.195 }
            ];
            ildaraDoors.forEach(d => {
                const frameW = 0.045;
                // Moldura da porta em madeira de mangueira
                addSideboardPart(createBox(0.425, 0.180, d.z1, 0.45, 0.180 + frameW, d.z2, matAshWood)); // Barra inferior
                addSideboardPart(createBox(0.425, 0.750 - frameW, d.z1, 0.45, 0.750, d.z2, matAshWood)); // Barra superior
                addSideboardPart(createBox(0.425, 0.180 + frameW, d.z1, 0.45, 0.750 - frameW, d.z1 + frameW, matAshWood)); // Montante esquerdo
                addSideboardPart(createBox(0.425, 0.180 + frameW, d.z2 - frameW, 0.45, 0.750 - frameW, d.z2, matAshWood)); // Montante direito
                // Painel central em vidro temperado estriado
                addSideboardPart(createBox(0.433, 0.180 + frameW, d.z1 + frameW, 0.440, 0.750 - frameW, d.z2 - frameW, matFlutedGlass));
                // Frisos verticais sutis do vidro estriado
                const glassStart = d.z1 + frameW + 0.025;
                const glassEnd = d.z2 - frameW - 0.015;
                for (let rz = glassStart; rz < glassEnd; rz += 0.032) {
                    addSideboardPart(createBox(0.440, 0.185 + frameW, rz, 0.444, 0.745 - frameW, rz + 0.008, matFlutedGlass));
                }
                // Puxador vertical em ferro preto mate
                addSideboardPart(createBox(0.450, 0.41, d.handleZ - 0.007, 0.472, 0.56, d.handleZ + 0.007, matFrames));
            });

            // Elementos Decorativos sobre o Aparador Ildara (Parede Oeste)
            // Espelho acima do aparador: Opção 1 (Redondo Ø110 cm) vs Opção 2 (Retangular 12 espelhos: 4x3)
            sideboardIldaraGroup.add(sideboardMirrorRoundGroup);
            sideboardIldaraGroup.add(sideboardMirrorGridGroup);

            function addMirrorPart(group, mesh) {
                mesh.userData = { type: 'sideboard-mirror' };
                group.add(mesh);
                mirrorClickableObjects.push(mesh);
                return mesh;
            }

            // Opção 1: Espelho Redondo Artístico & Chique (Ø110 cm com aro duplo assimétrico em latão escovado + moldura preta)
            const mirrorDiscGeo = new THREE.CylinderGeometry(0.52, 0.52, 0.016, 48);
            mirrorDiscGeo.rotateZ(Math.PI / 2);
            const mirrorFrame = new THREE.Mesh(mirrorDiscGeo, matFrames);
            mirrorFrame.position.set(0.015, 1.40, 8.75);
            addMirrorPart(sideboardMirrorRoundGroup, mirrorFrame);

            const mirrorInnerGeo = new THREE.CylinderGeometry(0.495, 0.495, 0.019, 48);
            mirrorInnerGeo.rotateZ(Math.PI / 2);
            const mirrorGlass = new THREE.Mesh(mirrorInnerGeo, matMirror);
            mirrorGlass.position.set(0.018, 1.40, 8.75);
            addMirrorPart(sideboardMirrorRoundGroup, mirrorGlass);

            // Aro exterior escultural em latão dourado escovado (Ø112 cm)
            const brassOuterGeo = new THREE.TorusGeometry(0.55, 0.014, 14, 60);
            brassOuterGeo.rotateY(Math.PI / 2);
            const brassOuter = new THREE.Mesh(brassOuterGeo, matBrass);
            brassOuter.position.set(0.022, 1.40, 8.75);
            addMirrorPart(sideboardMirrorRoundGroup, brassOuter);

            // Arco geométrico excêntrico artístico em latão (deslocado para cima-direita para toque contemporâneo chique)
            const brassArcGeo = new THREE.TorusGeometry(0.42, 0.011, 12, 48, Math.PI * 1.35);
            brassArcGeo.rotateY(Math.PI / 2);
            brassArcGeo.rotateX(0.45);
            const brassArc = new THREE.Mesh(brassArcGeo, matBrass);
            brassArc.position.set(0.028, 1.53, 8.91);
            addMirrorPart(sideboardMirrorRoundGroup, brassArc);

            // Pequeno detalhe circular em latão no canto oposto para equilíbrio artístico
            const brassOrbGeo = new THREE.TorusGeometry(0.11, 0.010, 12, 32);
            brassOrbGeo.rotateY(Math.PI / 2);
            const brassOrb = new THREE.Mesh(brassOrbGeo, matBrass);
            brassOrb.position.set(0.028, 1.02, 8.38);
            addMirrorPart(sideboardMirrorRoundGroup, brassOrb);

            // Opção 2: Espelho retangular composto por 12 pequenos espelhos (4 largura x 3 altura)
            // Dimensão total: 140 cm largura (Z=8.05 a 9.45 m) x 105 cm altura (Y=0.90 a 1.95 m)
            addMirrorPart(sideboardMirrorGridGroup, createBox(0.008, 0.90, 8.05, 0.022, 1.95, 9.45, matFrames));
            const colsM = 4, rowsM = 3;
            const totalWM = 1.40, totalHM = 1.05, borderM = 0.025;
            const paneW = (totalWM - (colsM + 1) * borderM) / colsM;
            const paneH = (totalHM - (rowsM + 1) * borderM) / rowsM;
            for (let r = 0; r < rowsM; r++) {
                for (let c = 0; c < colsM; c++) {
                    const pz1 = 8.05 + borderM + c * (paneW + borderM);
                    const pz2 = pz1 + paneW;
                    const py1 = 0.90 + borderM + r * (paneH + borderM);
                    const py2 = py1 + paneH;
                    addMirrorPart(sideboardMirrorGridGroup, createBox(0.020, py1, pz1, 0.026, py2, pz2, matMirror));
                }
            }
            sideboardMirrorRoundGroup.visible = true;
            sideboardMirrorGridGroup.visible = false;

            // Jarra com flores em tons coordenados com a sala e taça escultural sobre o tampo
            sideboardIldaraGroup.add(createFlowerVase(0.23, 0.78, 8.12, 0.95));
            addSideboardPart(createBox(0.16, 0.78, 9.30, 0.30, 0.84, 9.46, matFloorCalacatta));

            // F. PAREDE NORTE DA SALA: DOIS QUADROS + MONSTERA (CANTO ESQUERDO) + PLANTA VERDE À DIREITA
            // 2. Dois Quadros decorativos na Parede Norte (Z=7.20 m, centrados em X=2.40 m)
            const northArtConfigs = [
                { x1: 1.55, x2: 2.25, accentMat: matSofaGreen, accent2Mat: matBookTerra },
                { x1: 2.55, x2: 3.25, accentMat: matBookTerra, accent2Mat: matSofaGreen }
            ];
            northArtConfigs.forEach(art => {
                // Moldura em madeira escura / preto mate
                looseFurnitureGroup.add(createBox(art.x1, 1.25, 7.205, art.x2, 2.08, 7.23, matFrames));
                // Passe-partout off-white
                looseFurnitureGroup.add(createBox(art.x1 + 0.03, 1.28, 7.225, art.x2 - 0.03, 2.05, 7.235, matBedLinen));
                // Composição abstrata minimalista em tons coordenados com a sala
                looseFurnitureGroup.add(createBox(art.x1 + 0.12, 1.40, 7.234, art.x1 + 0.42, 1.88, 7.242, art.accentMat));
                looseFurnitureGroup.add(createBox(art.x1 + 0.28, 1.55, 7.238, art.x2 - 0.12, 1.95, 7.246, art.accent2Mat));
            });

            // 3. Planta verde semelhante à direita dos quadros (X=3.85 m, Z=7.58 m)
            looseFurnitureGroup.add(createPottedPlant(3.85, 7.58, 0.20, 0.44, 1.52, matPlantPot, true));

            // 4. CONSOLA DE ENTRADA NIREIMI (SKLUM: 60 x 25 x 8 cm em madeira de acácia) E ESPELHO CONVEXO SVARTBJÖRK (IKEA: Ø41 cm, preto)
            // Posicionados à direita da planta na Parede Norte junto à entrada da sala (X=4.65 m, Z=7.20 m)
            const entryGroup = new THREE.Group();
            looseFurnitureGroup.add(entryGroup);

            // Consola suspensa Nireimi com cantos frontais curvos (X=4.35 a 4.95 m, Z=7.20 a 7.45 m, Y=0.78 a 0.86 m)
            const nireimiShape = new THREE.Shape();
            const nW = 0.30; // meia-largura (60 cm total)
            const nD = 0.25; // profundidade (25 cm)
            const nR = 0.08; // raio de curvatura frontal
            nireimiShape.moveTo(-nW, 0);
            nireimiShape.lineTo(nW, 0);
            nireimiShape.lineTo(nW, nD - nR);
            nireimiShape.quadraticCurveTo(nW, nD, nW - nR, nD);
            nireimiShape.lineTo(-nW + nR, nD);
            nireimiShape.quadraticCurveTo(-nW, nD, -nW, nD - nR);
            nireimiShape.closePath();

            const nireimiGeo = new THREE.ExtrudeGeometry(nireimiShape, {
                depth: 0.08,
                bevelEnabled: true,
                bevelSegments: 3,
                steps: 1,
                bevelSize: 0.005,
                bevelThickness: 0.005
            });
            nireimiGeo.rotateX(Math.PI / 2); // Extrusão desce em Y (8 cm), Z vai para +0.25 m na sala
            const nireimiMesh = new THREE.Mesh(nireimiGeo, matAshWood);
            nireimiMesh.position.set(4.95, 0.86, 7.20);
            nireimiMesh.castShadow = true;
            nireimiMesh.receiveShadow = true;
            entryGroup.add(nireimiMesh);

            // Friso discreto da gaveta integrada (uñero) na frente da consola
            entryGroup.add(createBox(4.72, 0.842, 7.448, 5.18, 0.850, 7.454, matFrames));

            // Pequena taça porta-chaves cerâmica sobre a consola Nireimi
            const keyBowl = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.045, 0.03, 20), matPetraStone);
            keyBowl.position.set(4.95, 0.875, 7.33);
            keyBowl.castShadow = true;
            entryGroup.add(keyBowl);

            // Espelho Convexo Decorativo SVARTBJÖRK (IKEA: Ø41 cm, profundidade 5 cm, moldura preta)
            const svartFrameGeo = new THREE.CylinderGeometry(0.205, 0.205, 0.032, 36);
            svartFrameGeo.rotateX(Math.PI / 2);
            const svartFrame = new THREE.Mesh(svartFrameGeo, matFrames);
            svartFrame.position.set(4.95, 1.42, 7.216);
            svartFrame.castShadow = true;
            entryGroup.add(svartFrame);

            // Superfície convexa espelhada saliente (+5 cm)
            const svartDomeGeo = new THREE.SphereGeometry(0.36, 32, 24, 0, Math.PI * 2, 0, 0.56);
            svartDomeGeo.rotateX(Math.PI / 2);
            const svartDome = new THREE.Mesh(svartDomeGeo, matMirror);
            svartDome.position.set(4.95, 1.42, 6.90);
            entryGroup.add(svartDome);

            // 2. SUITE PRINCIPAL: CAMA ENCOSTADA AO LADO ESQUERDO (PAREDE OESTE)
            // ----------------------------------------------------
            looseFurnitureGroup.add(createBox(0.05, 0.0, 0.90, 0.16, 1.05, 2.70, matFurnitureFabric));
            looseFurnitureGroup.add(createBox(0.16, 0.0, 1.00, 2.16, 0.55, 2.60, matBedLinen));
            looseFurnitureGroup.add(createBox(0.18, 0.55, 1.15, 0.65, 0.68, 1.70, matFurnitureFabric));
            looseFurnitureGroup.add(createBox(0.18, 0.55, 1.90, 0.65, 0.68, 2.45, matFurnitureFabric));
            looseFurnitureGroup.add(createBox(0.05, 0.0, 0.35, 0.55, 0.45, 0.85, matFloorWood));
            looseFurnitureGroup.add(createBox(0.05, 0.0, 2.75, 0.55, 0.45, 3.20, matFloorWood));

            // ----------------------------------------------------
            // 3. QUARTO DO MEIO: CAMA ENCOSTADA AO LADO ESQUERDO (X=3.18 a 6.24m)
            // ----------------------------------------------------
            looseFurnitureGroup.add(createBox(3.20, 0.0, 0.90, 3.30, 1.05, 2.50, matFurnitureFabric)); // cabeceira
            looseFurnitureGroup.add(createBox(3.30, 0.0, 1.00, 5.00, 0.52, 2.40, matBedLinen)); // colchão / estrutura cama
            looseFurnitureGroup.add(createBox(3.20, 0.0, 0.35, 3.65, 0.45, 0.85, matFloorWood)); // mesa de cabeceira

            // ----------------------------------------------------
            // 4. ESCRITÓRIO SIMPLIFICADO COM SECRETÁRIA ENCOSTADA À PAREDE ESQUERDA (X=6.36 a 9.42m)
            // ----------------------------------------------------
            // Secretária moderna minimalista encostada à parede esquerda (X=6.38 a 7.27m, Z=1.15 a 2.75m)
            looseFurnitureGroup.add(createBox(6.38, 0.74, 1.15, 7.27, 0.77, 2.75, matFloorWood)); // Tampo em carvalho
            // Estrutura metálica minimalista preta
            looseFurnitureGroup.add(createBox(6.40, 0.0, 1.17, 7.25, 0.74, 1.22, matFrames));
            looseFurnitureGroup.add(createBox(6.40, 0.0, 2.68, 7.25, 0.74, 2.73, matFrames));
            // Monitor Ultrawide minimalista sobre a secretária
            looseFurnitureGroup.add(createBox(6.70, 0.77, 1.65, 6.75, 1.25, 2.25, matFrames));
            looseFurnitureGroup.add(createBox(6.68, 0.77, 1.90, 6.78, 0.90, 2.00, matInox));

            // =========================================================================
            // 5. FRIGORÍFICO AMERICANO FRENCH DOOR MIDEA MDRF705BIE70 (INTERATIVO)
            // =========================================================================
            // Posicionado na parede de 95 cm à esquerda da coluna de fornos (X=5.07 a 6.02m)
            // Portas viradas a Sul para a varanda (eixo +Z). Dimensões oficiais: 83.3 cm Largura, 60 cm Profundidade, 191 cm Altura
            // =========================================================================
            // 5. FRIGORÍFICO AMERICANO FRENCH DOOR MIDEA MDRF705BIE70 (INTERATIVO)
            // =========================================================================
            // Posicionado na parede de 95 cm à esquerda da porta da cozinha (X=5.67 a 6.62m, Z=9.45 a 10.05m)
            // Portas viradas a Sul para a varanda (eixo +Z). Dimensões oficiais: 83.3 cm Largura, 60 cm Profundidade, 191 cm Altura
            buildMideaFrenchDoorRefrigerator();
            looseFurnitureGroup.add(createBox(6.85, 0.77, 1.75, 7.05, 0.78, 2.15, matFurnitureFabric)); // teclado e rato
            // Cadeira de escritório ergonómica virada para a secretária (olhando para Oeste)
            looseFurnitureGroup.add(createBox(7.45, 0.44, 1.75, 7.85, 0.50, 2.15, matFurnitureFabric));
            looseFurnitureGroup.add(createBox(7.80, 0.50, 1.75, 7.85, 1.05, 2.15, matFurnitureFabric));
            looseFurnitureGroup.add(createBox(7.40, 0.0, 1.70, 7.90, 0.44, 2.20, matInox));

            // Candeeiro de pé elegante e moderno no canto
            looseFurnitureGroup.add(createBox(6.47, 0.0, 0.40, 6.67, 1.80, 0.60, matInox));

            // ----------------------------------------------------
            // 5. VARANDA: Poltronas e mesa baixa exterior
            // ----------------------------------------------------
            looseFurnitureGroup.add(createBox(1.50, 0.0, 15.20, 2.40, 0.42, 16.00, matFurnitureFabric));
            looseFurnitureGroup.add(createBox(3.20, 0.0, 15.20, 4.10, 0.42, 16.00, matFurnitureFabric));
            looseFurnitureGroup.add(createBox(2.55, 0.0, 15.35, 3.05, 0.38, 15.85, matFloorWood));
        }

        buildLooseFurniture();

        // Iluminação
        const ambientLight = new THREE.AmbientLight(0xFFFFFF, 0.65);
        scene.add(ambientLight);

        const sunLight = new THREE.DirectionalLight(0xFFFAF0, 1.2);
        sunLight.position.set(6, 12, 22);
        sunLight.castShadow = true;
        sunLight.shadow.mapSize.width = 2048; sunLight.shadow.mapSize.height = 2048;
        scene.add(sunLight);

        const fillLight = new THREE.DirectionalLight(0xBFDBFE, 0.4);
        fillLight.position.set(4, 8, -10);
        scene.add(fillLight);

        const nightSpotsGroup = new THREE.Group();
        scene.add(nightSpotsGroup);
        const spotPositions = [
            [2.35, 2.5, 9.0], [2.35, 2.5, 13.0], [6.0, 2.5, 11.9],
            [1.53, 2.5, 1.9], [0.9, 2.5, 5.4], [4.71, 2.5, 1.9],
            [7.89, 2.5, 1.9], [3.5, 2.5, 6.1], [3.0, 2.5, 15.5]
        ];
        spotPositions.forEach(pos => {
            const pl = new THREE.PointLight(0xFFEAA7, 0.0, 6.0, 1.5);
            pl.position.set(pos[0], pos[1], pos[2]);
            nightSpotsGroup.add(pl);
        });

        // Room Labels
        const labelElements = [];
        let badgesVisible = false;
        if (labelsContainer) labelsContainer.style.display = 'none';
        ROOMS.forEach(r => {
            if (r.labelPos) {
                const el = document.createElement('div');
                el.className = 'room-badge-3d';
                el.innerHTML = `${r.name} <span class="badge-area">${r.area}</span>`;
                el.onclick = () => selectRoom(r.id);
                labelsContainer.appendChild(el);
                labelElements.push({ el, pos: new THREE.Vector3(r.labelPos.x, r.labelPos.y, r.labelPos.z) });
            }
        });

        function updateLabels() {
            if (!badgesVisible) return;
            const tempV = new THREE.Vector3();
            labelElements.forEach(item => {
                tempV.copy(item.pos);
                tempV.project(camera);
                const isBehind = tempV.z > 1;
                if (isBehind) {
                    item.el.style.display = 'none';
                } else {
                    item.el.style.display = 'block';
                    const x = (tempV.x * 0.5 + 0.5) * window.innerWidth;
                    const y = (-tempV.y * 0.5 + 0.5) * window.innerHeight;
                    item.el.style.left = `${x}px`;
                    item.el.style.top = `${y}px`;
                }
            });
        }

        const roomListContainer = document.getElementById('room-list');
        ROOMS.forEach((r, idx) => {
            const item = document.createElement('div');
            item.className = `room-nav-item ${idx === 0 ? 'active' : ''}`;
            item.id = `nav-${r.id}`;
            item.innerHTML = `<div class="name">${r.name}</div><div class="area">${r.area}</div>`;
            item.onclick = () => selectRoom(r.id);
            roomListContainer.appendChild(item);
        });

        function selectRoom(roomId) {
            const room = ROOMS.find(r => r.id === roomId);
            if (!room) return;
            document.querySelectorAll('.room-nav-item').forEach(el => el.classList.remove('active'));
            const activeNav = document.getElementById(`nav-${roomId}`);
            if (activeNav) activeNav.classList.add('active');

            document.getElementById('card-title').innerHTML = `${room.name} <span style="color: #60A5FA;">${room.area}</span>`;
            document.getElementById('card-desc').textContent = room.desc;
            const tagsBox = document.getElementById('card-tags');
            tagsBox.innerHTML = '';
            room.tags.forEach(t => {
                const tagEl = document.createElement('span');
                tagEl.className = 'info-tag';
                tagEl.textContent = t;
                tagsBox.appendChild(tagEl);
            });

            animateCamera(room.cam, room.target);
        }

        let targetCamPos = null;
        let targetControlsTarget = null;
        let animProgress = 1.0;

        let isWalkthroughActive = false;
        let walkYaw = Math.PI / 2;
        let walkPitch = -0.04;
        const walkKeys = {};
        let isWalkDragging = false;
        let lastWalkTime = performance.now();

        function collidesWithWall(px, pz) {
            const r = 0.24;
            if (px < 0.24 || px > 9.30 || pz < 0.24 || pz > 16.40) return true;
            for (let i = 0; i < wallColliders.length; i++) {
                const b = wallColliders[i];
                if (px + r > b.minX && px - r < b.maxX && pz + r > b.minZ && pz - r < b.maxZ) {
                    return true;
                }
            }
            return false;
        }

        let lastWalkMouseX = null;
        let lastWalkMouseY = null;

        function enterWalkthroughMode() {
            isWalkthroughActive = true;
            animProgress = 1.0;
            controls.enabled = false;
            lastWalkMouseX = null;
            lastWalkMouseY = null;

            // Começa na Entrada Principal da casa (Hall de Entrada, à altura dos olhos 1,65 m, virado para a Sala)
            camera.position.set(6.65, 1.65, 8.00);
            walkYaw = Math.PI / 2;
            walkPitch = -0.04;
            camera.rotation.order = 'YXZ';
            camera.rotation.set(walkPitch, walkYaw, 0);

            document.getElementById('btn-walkthrough')?.classList.add('active');
            document.getElementById('btn-orbit')?.classList.remove('active');
            document.getElementById('btn-top')?.classList.remove('active');

            showFridgeToast('🚶 Visita Guiada (Entrada): Botão esquerdo + rato para olhar • Setas (↑↓←→) para andar • ESC para sair');
        }

        function exitWalkthroughMode(resetToIso = false) {
            if (!isWalkthroughActive) return;
            isWalkthroughActive = false;
            isWalkDragging = false;
            lastWalkMouseX = null;
            lastWalkMouseY = null;
            for (const k in walkKeys) delete walkKeys[k];
            camera.rotation.order = 'XYZ';
            controls.enabled = true;
            document.getElementById('btn-walkthrough')?.classList.remove('active');
            if (resetToIso) {
                setCameraView('iso');
            }
        }

        function toggleWalkthroughMode() {
            if (isWalkthroughActive) exitWalkthroughMode(true);
            else enterWalkthroughMode();
        }

        window.addEventListener('keydown', (e) => {
            if (!isWalkthroughActive) return;
            if (e.code === 'Escape') {
                exitWalkthroughMode(true);
                return;
            }
            if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'KeyW', 'KeyA', 'KeyS', 'KeyD'].includes(e.code)) {
                e.preventDefault();
                walkKeys[e.code] = true;
            }
        });

        window.addEventListener('keyup', (e) => {
            if (walkKeys[e.code]) delete walkKeys[e.code];
        });

        renderer.domElement.addEventListener('pointerdown', (e) => {
            if (!isWalkthroughActive || e.button !== 0) return;
            isWalkDragging = true;
            lastWalkMouseX = e.clientX;
            lastWalkMouseY = e.clientY;
        });

        window.addEventListener('pointerup', () => {
            isWalkDragging = false;
            lastWalkMouseX = null;
            lastWalkMouseY = null;
        });

        renderer.domElement.addEventListener('mousemove', (e) => {
            if (!isWalkthroughActive || !isWalkDragging) return;
            if (lastWalkMouseX === null || lastWalkMouseY === null) {
                lastWalkMouseX = e.clientX;
                lastWalkMouseY = e.clientY;
                return;
            }
            const dx = e.clientX - lastWalkMouseX;
            const dy = e.clientY - lastWalkMouseY;
            lastWalkMouseX = e.clientX;
            lastWalkMouseY = e.clientY;
            if (Math.abs(dx) > 120 || Math.abs(dy) > 120) return;

            walkYaw += dx * 0.0032;
            walkPitch = Math.max(-1.35, Math.min(1.35, walkPitch + dy * 0.0028));
            camera.rotation.order = 'YXZ';
            camera.rotation.set(walkPitch, walkYaw, 0);
        });

        function animateCamera(camPos, targetPos) {
            if (isWalkthroughActive) exitWalkthroughMode(false);
            targetCamPos = new THREE.Vector3(camPos.x, camPos.y, camPos.z);
            targetControlsTarget = new THREE.Vector3(targetPos.x, targetPos.y, targetPos.z);
            animProgress = 0.0;
        }

        function setCameraView(type) {
            document.getElementById('btn-orbit')?.classList.toggle('active', type === 'iso');
            document.getElementById('btn-top')?.classList.toggle('active', type === 'top');
            if (type === 'iso') animateCamera({ x: 4.8, y: 14.5, z: 23.5 }, { x: 4.8, y: 0.5, z: 8.5 });
            else if (type === 'top') animateCamera({ x: 4.8, y: 22.0, z: 8.5 }, { x: 4.8, y: 0.0, z: 8.5 });
        }

        let looseFurnitureVisible = true;
        function toggleLooseFurniture() {
            looseFurnitureVisible = !looseFurnitureVisible;
            looseFurnitureGroup.visible = looseFurnitureVisible;
            const btn = document.getElementById('btn-furniture-toggle');
            btn.classList.toggle('active', looseFurnitureVisible);
            btn.textContent = looseFurnitureVisible ? '🛋️ Com Mobília' : '🚫 Sem Mobília Solta';
        }

        let appSidebarOpen = false;
        function toggleAppSidebar() {
            appSidebarOpen = !appSidebarOpen;
            const sb = document.getElementById('app-sidebar');
            const btn = document.getElementById('btn-toggle-sidebar');
            if (sb) sb.classList.toggle('collapsed', !appSidebarOpen);
            if (btn) btn.textContent = appSidebarOpen ? '✕ Fechar' : '☰ Menu';
            setTimeout(() => window.dispatchEvent(new Event('resize')), 240);
        }

        let roomNavOpen = false;
        function toggleRoomNav() {
            roomNavOpen = !roomNavOpen;
            const list = document.getElementById('room-list');
            const arrow = document.getElementById('room-nav-arrow');
            if (list) list.style.display = roomNavOpen ? 'flex' : 'none';
            if (arrow) arrow.textContent = roomNavOpen ? '▾' : '▸';
        }

        let controlsPanelOpen = false;
        function toggleControlsPanel() {
            controlsPanelOpen = !controlsPanelOpen;
            const panel = document.getElementById('controls-panel-3d');
            const btn = document.getElementById('btn-toggle-menus');
            if (panel) panel.classList.toggle('collapsed', !controlsPanelOpen);
            if (btn) btn.textContent = controlsPanelOpen ? '✕ Esconder Menus' : '⚙️ Expandir Menus';
        }

        function toggleBadges() {
            badgesVisible = !badgesVisible;
            labelsContainer.style.display = badgesVisible ? 'block' : 'none';
            document.getElementById('btn-badges-toggle').classList.toggle('active', badgesVisible);
        }

        let sideboardVisible = true;
        function toggleSideboard() {
            sideboardVisible = !sideboardVisible;
            if (sideboardIldaraGroup) {
                sideboardIldaraGroup.visible = sideboardVisible;
            }
            const btn = document.getElementById('btn-sideboard-toggle');
            if (btn) {
                btn.classList.toggle('active', sideboardVisible);
                btn.textContent = sideboardVisible ? '🗄️ Aparador Ildara 170' : '🚫 Sem Aparador';
            }
            showFridgeToast(sideboardVisible ? '🗄️ Aparador Ildara 170×45 (SKLUM) Adicionado' : '🚫 Aparador Ildara 170 Removido');
        }

            function buildSofaKeen(width) {
                currentSofaWidth = width;
                const centerZ = 12.25; // Centro exato da TV Samsung 77S95H
                const halfW = width / 2.0;
                const zMin = centerZ - halfW;
                const zMax = centerZ + halfW;
                const armW = 0.15;
                const chaiseW = 1.00;
                const zNorthArmEnd = zMin + armW;
                const zSouthArmStart = zMax - armW;
                const zChaiseStart = zSouthArmStart - chaiseW; // Chaise-longue no lado SUL
                const zSeatsEnd = zChaiseStart;                // 2 assentos deslizantes no lado NORTE
                const zSeatMid = (zNorthArmEnd + zSeatsEnd) / 2.0;
                const chaiseCenterZ = (zChaiseStart + zSouthArmStart) / 2.0;

                const wasChaiseOpen = !!(sofaKeenChaiseLid && sofaKeenChaiseLid.userData.isOpen);
                const wasBedOpen = !!(sofaKeenSlidingSeats && sofaKeenSlidingSeats.userData.isOpen);

                // Limpar grupos anteriores e referências clicáveis do sofá
                sofaConsoleTableGroup.clear();
                sofaKeenGroup.clear();
                sofaKeenChaiseLid.clear();
                sofaKeenSlidingSeats.clear();
                sofaClickableObjects.length = 0;

                // 1. Consola traseira de apoio (18 cm profundidade, comprimento igual ao sofá)
                sofaConsoleTableGroup.add(createBox(4.51, 0.675, zMin - 0.01, 4.70, 0.705, zMax + 0.01, matAshWood));
                sofaConsoleTableGroup.add(createBox(4.53, 0.18, zMin + 0.07, 4.69, 0.205, zMax - 0.07, matAshWood));
                sofaConsoleTableGroup.add(createBox(4.52, 0.0, zMin, 4.69, 0.675, zMin + 0.03, matAshWood));
                sofaConsoleTableGroup.add(createBox(4.52, 0.0, zMax - 0.03, 4.69, 0.675, zMax, matAshWood));
                sofaConsoleTableGroup.add(createBox(4.53, 0.0, zMin + width * 0.33, 4.69, 0.675, zMin + width * 0.33 + 0.03, matAshWood));
                sofaConsoleTableGroup.add(createBox(4.53, 0.0, zMin + width * 0.66, 4.69, 0.675, zMin + width * 0.66 + 0.03, matAshWood));
                sofaConsoleTableGroup.add(createBox(4.68, 0.205, zMin + 0.03, 4.70, 0.675, zMax - 0.03, matAshWood));

                // Decoração sobre a consola
                sofaConsoleTableGroup.add(createBox(4.57, 0.705, zMin + 0.21, 4.65, 0.725, zMin + 0.29, matInox));
                sofaConsoleTableGroup.add(createBox(4.60, 0.725, zMin + 0.24, 4.62, 0.88, zMin + 0.26, matInox));
                sofaConsoleTableGroup.add(createBox(4.55, 0.88, zMin + 0.19, 4.67, 0.98, zMin + 0.31, matBedLinen));
                sofaConsoleTableGroup.add(createBox(4.54, 0.705, centerZ - 0.17, 4.67, 0.735, centerZ + 0.05, matSanitary));
                sofaConsoleTableGroup.add(createBox(4.55, 0.735, centerZ - 0.15, 4.66, 0.76, centerZ + 0.03, matFrames));
                sofaConsoleTableGroup.add(createBox(4.57, 0.705, zMax - 0.30, 4.64, 0.86, zMax - 0.23, matKitchenCabinets));

                // 2. Sofá Keen (encostado à consola em X=4.50 m, Chaise a Sul)
                function regKeenChaise(m) {
                    m.userData = { type: 'sofa-chaise' };
                    sofaClickableObjects.push(m);
                    return m;
                }
                function regKeenBed(m) {
                    m.userData = { type: 'sofa-bed' };
                    sofaClickableObjects.push(m);
                    return m;
                }

                // 6 Pés estruturais
                sofaKeenGroup.add(createBox(2.92, 0.0, zChaiseStart + 0.02, 3.02, 0.03, zChaiseStart + 0.12, matSofaFeet));
                sofaKeenGroup.add(createBox(2.92, 0.0, zSouthArmStart - 0.12, 3.02, 0.03, zSouthArmStart - 0.02, matSofaFeet));
                sofaKeenGroup.add(createBox(3.44, 0.0, zMin + 0.02, 3.54, 0.03, zMin + 0.12, matSofaFeet));
                sofaKeenGroup.add(createBox(4.37, 0.0, zMin + 0.02, 4.47, 0.03, zMin + 0.12, matSofaFeet));
                sofaKeenGroup.add(createBox(3.44, 0.0, zMax - 0.12, 3.54, 0.03, zMax - 0.02, matSofaFeet));
                sofaKeenGroup.add(createBox(4.37, 0.0, zMax - 0.12, 4.47, 0.03, zMax - 0.02, matSofaFeet));

                // Apoios de Braço (Norte = assentos, Sul = chaise)
                sofaKeenGroup.add(regKeenBed(createBox(3.42, 0.03, zMin, 4.50, 0.60, zNorthArmEnd, matSofaGreen)));
                sofaKeenGroup.add(regKeenChaise(createBox(3.42, 0.03, zSouthArmStart, 4.50, 0.60, zMax, matSofaGreen)));

                // Encosto principal traseiro
                sofaKeenGroup.add(regKeenBed(createBox(4.26, 0.03, zNorthArmEnd, 4.50, 0.70, zSeatsEnd, matSofaGreen)));
                sofaKeenGroup.add(regKeenChaise(createBox(4.26, 0.03, zChaiseStart, 4.50, 0.70, zSouthArmStart, matSofaGreen)));

                // Módulo Chaise-longue a SUL: Base Oca com Baú de Arrumação
                sofaKeenGroup.add(regKeenChaise(createBox(2.90, 0.03, zChaiseStart, 4.26, 0.06, zSouthArmStart, matSofaGreen)));
                sofaKeenGroup.add(regKeenChaise(createBox(2.90, 0.06, zChaiseStart, 2.94, 0.36, zSouthArmStart, matSofaGreen)));
                sofaKeenGroup.add(regKeenChaise(createBox(4.22, 0.06, zChaiseStart, 4.26, 0.36, zSouthArmStart, matSofaGreen)));
                sofaKeenGroup.add(regKeenChaise(createBox(2.94, 0.06, zChaiseStart, 4.22, 0.36, zChaiseStart + 0.04, matSofaGreen)));
                sofaKeenGroup.add(regKeenChaise(createBox(2.94, 0.06, zSouthArmStart - 0.04, 4.22, 0.36, zSouthArmStart, matSofaGreen)));
                // Arrumação interior
                sofaKeenGroup.add(regKeenChaise(createBox(3.00, 0.06, zChaiseStart + 0.08, 4.16, 0.26, zSouthArmStart - 0.08, matBedLinen)));
                sofaKeenGroup.add(regKeenChaise(createBox(3.10, 0.26, zChaiseStart + 0.14, 3.70, 0.33, zSouthArmStart - 0.14, matBedLinen)));

                // Tampa rebatível da Chaise-longue (Pivot em chaiseCenterZ)
                sofaKeenChaiseLid.position.set(4.24, 0.36, chaiseCenterZ);
                sofaKeenChaiseLid.userData = { type: 'sofa-chaise', isOpen: wasChaiseOpen, targetRotZ: wasChaiseOpen ? -0.68 : 0.0 };
                sofaKeenGroup.add(sofaKeenChaiseLid);

                const keenChaiseCushion = createBox(-1.34, 0.0, -0.49, 0.02, 0.11, 0.49, matSofaGreen);
                keenChaiseCushion.userData = { type: 'sofa-chaise' };
                sofaKeenChaiseLid.add(keenChaiseCushion);
                sofaClickableObjects.push(keenChaiseCushion);

                const keenChaiseTab = createBox(-1.36, 0.02, -0.05, -1.34, 0.05, 0.05, matSofaFeet);
                keenChaiseTab.userData = { type: 'sofa-chaise' };
                sofaKeenChaiseLid.add(keenChaiseTab);
                sofaClickableObjects.push(keenChaiseTab);

                const keenChaiseLumbar = createBox(-0.24, 0.11, -0.47, 0.02, 0.41, 0.47, matSofaCushion);
                keenChaiseLumbar.userData = { type: 'sofa-chaise' };
                sofaKeenChaiseLid.add(keenChaiseLumbar);
                sofaClickableObjects.push(keenChaiseLumbar);

                sofaKeenGroup.add(regKeenChaise(createBox(4.22, 0.68, zChaiseStart + 0.01, 4.49, 0.98, zSouthArmStart - 0.01, matSofaCushion)));

                // Base estrutural fixa sob os 2 assentos normais a NORTE
                sofaKeenGroup.add(regKeenBed(createBox(3.46, 0.03, zNorthArmEnd, 4.26, 0.34, zSeatsEnd, matSofaGreen)));
                sofaKeenGroup.add(regKeenBed(createBox(3.46, 0.22, zNorthArmEnd + 0.02, 4.22, 0.46, zSeatsEnd - 0.02, matSofaGreen)));
                // Almofadas de encosto fixas (Assento Norte & Assento Central)
                sofaKeenGroup.add(regKeenBed(createBox(4.00, 0.47, zNorthArmEnd + 0.02, 4.26, 0.77, zSeatMid - 0.02, matSofaCushion)));
                sofaKeenGroup.add(regKeenBed(createBox(4.22, 0.68, zNorthArmEnd + 0.01, 4.49, 0.98, zSeatMid - 0.01, matSofaCushion)));
                sofaKeenGroup.add(regKeenBed(createBox(4.00, 0.47, zSeatMid + 0.02, 4.26, 0.77, zSeatsEnd - 0.02, matSofaCushion)));
                sofaKeenGroup.add(regKeenBed(createBox(4.22, 0.68, zSeatMid + 0.01, 4.49, 0.98, zSeatsEnd - 0.01, matSofaCushion)));

                // Assentos deslizantes (Norte)
                sofaKeenSlidingSeats.position.set(wasBedOpen ? -0.52 : 0, 0, 0);
                sofaKeenSlidingSeats.userData = { type: 'sofa-bed', isOpen: wasBedOpen, targetX: wasBedOpen ? -0.52 : 0.0 };
                sofaKeenGroup.add(sofaKeenSlidingSeats);

                function addKeenSlidingMesh(m) {
                    m.userData = { type: 'sofa-bed' };
                    sofaKeenSlidingSeats.add(m);
                    sofaClickableObjects.push(m);
                    return m;
                }
                addKeenSlidingMesh(createBox(3.40, 0.04, zNorthArmEnd + 0.02, 4.24, 0.36, zSeatsEnd - 0.02, matSofaGreen));
                addKeenSlidingMesh(createBox(3.42, 0.36, zNorthArmEnd + 0.01, 4.26, 0.47, zSeatMid - 0.01, matSofaGreen));
                addKeenSlidingMesh(createBox(3.42, 0.36, zSeatMid + 0.01, 4.26, 0.47, zSeatsEnd - 0.01, matSofaGreen));
                addKeenSlidingMesh(createBox(3.37, 0.20, zSeatMid - 0.05, 3.40, 0.24, zSeatMid + 0.05, matSofaFeet));
            }


        function buildTvUnit(cols) {
            currentBookcaseCols = cols;
            tvUnitGroup.clear();

            const tvCenterZ = 12.25;
            const colW = 0.45; // 45 cm por coluna da estante
            const zBookcaseEnd = 11.15; // Junção entre a estante (direita/Norte) e o corpo central da TV
            const zBookcaseStart = zBookcaseEnd - cols * colW; // 1 col: 10.70 m | 2 cols: 10.25 m

            // O lado esquerdo (Sul) ajusta simetricamente ao redor de Z=12.25 para a TV ficar sempre centrada!
            // 1 col: 10.70..13.80 m (3,10 m) | 2 cols: 10.25..14.25 m (4,00 m)
            const halfSpan = tvCenterZ - zBookcaseStart;
            const zUnitMax = tvCenterZ + halfSpan;

            // 1. Móvel de TV contínuo (base em toda a extensão zBookcaseStart .. zUnitMax)
            tvUnitGroup.add(createBox(0.04, 0.0, zBookcaseStart, 0.45, 0.42, zUnitMax, matAshWood));
            tvUnitGroup.add(createBox(0.03, 0.42, zBookcaseStart, 0.46, 0.45, zUnitMax, matAshWood));

            // 2. Estante à direita da TV (zBookcaseStart .. zBookcaseEnd, altura Y=0.45 a 2.15 m)
            tvUnitGroup.add(createBox(0.03, 0.45, zBookcaseStart, 0.05, 2.15, zBookcaseEnd, matAshWood)); // Traseira
            tvUnitGroup.add(createBox(0.04, 0.45, zBookcaseStart, 0.42, 2.15, zBookcaseStart + 0.03, matAshWood)); // Lateral Norte
            tvUnitGroup.add(createBox(0.04, 0.45, zBookcaseEnd - 0.03, 0.42, 2.15, zBookcaseEnd, matAshWood)); // Lateral junto à TV

            if (cols === 2) {
                // Divisória vertical central separando as 2 colunas
                tvUnitGroup.add(createBox(0.05, 0.45, zBookcaseStart + colW - 0.015, 0.41, 2.12, zBookcaseStart + colW + 0.015, matAshWood));
            }

            // Prateleiras horizontais da estante
            [0.86, 1.27, 1.68, 2.12].forEach(sy => {
                tvUnitGroup.add(createBox(0.05, sy, zBookcaseStart + 0.03, 0.42, sy + 0.03, zBookcaseEnd - 0.03, matAshWood));
            });

            // Decoração da Coluna 1 (sempre presente: zCol1 = zBookcaseEnd - colW .. zBookcaseEnd)
            const zC1 = zBookcaseEnd - colW;
            // Prateleira 1: Caixa decorativa + livros
            tvUnitGroup.add(createBox(0.14, 0.45, zC1 + 0.06, 0.34, 0.56, zC1 + 0.24, matPlantPot));
            [
                { dz: 0.26, w: 0.035, h: 0.23, m: matBookNavy },
                { dz: 0.295, w: 0.035, h: 0.20, m: matBookBeige },
                { dz: 0.33, w: 0.04, h: 0.24, m: matBookTerra }
            ].forEach(b => tvUnitGroup.add(createBox(0.14, 0.45, zC1 + b.dz, 0.34, 0.45 + b.h, zC1 + b.dz + b.w, b.m)));

            // Prateleira 2: Livros verticais + pequena jarra
            [
                { dz: 0.05, w: 0.035, h: 0.23, m: matBookDark },
                { dz: 0.085, w: 0.035, h: 0.26, m: matBookBeige },
                { dz: 0.12, w: 0.03, h: 0.21, m: matBookNavy },
                { dz: 0.15, w: 0.035, h: 0.24, m: matBookTerra }
            ].forEach(b => tvUnitGroup.add(createBox(0.14, 0.89, zC1 + b.dz, 0.34, 0.89 + b.h, zC1 + b.dz + b.w, b.m)));
            const vC1 = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.06, 0.20, 20), matPlantPotDark);
            vC1.position.set(0.24, 0.99, zC1 + 0.31);
            tvUnitGroup.add(vC1);

            // Prateleira 3: Esfera metálica + livros
            const orbC1 = new THREE.Mesh(new THREE.SphereGeometry(0.06, 20, 20), matInox);
            orbC1.position.set(0.24, 1.36, zC1 + 0.12);
            tvUnitGroup.add(orbC1);
            [
                { dz: 0.24, w: 0.035, h: 0.24, m: matSofaGreen },
                { dz: 0.275, w: 0.03, h: 0.20, m: matBookBeige },
                { dz: 0.305, w: 0.035, h: 0.23, m: matBookDark }
            ].forEach(b => tvUnitGroup.add(createBox(0.14, 1.30, zC1 + b.dz, 0.34, 1.30 + b.h, zC1 + b.dz + b.w, b.m)));

            // Prateleira 4: Livros empilhados + taça
            tvUnitGroup.add(createBox(0.14, 1.71, zC1 + 0.07, 0.34, 1.74, zC1 + 0.32, matBookDark));
            tvUnitGroup.add(createBox(0.15, 1.74, zC1 + 0.09, 0.33, 1.77, zC1 + 0.30, matBookBeige));
            const bowlC1 = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.045, 0.055, 20), matPetraStone);
            bowlC1.position.set(0.24, 1.795, zC1 + 0.20);
            tvUnitGroup.add(bowlC1);

            // Decoração da Coluna 2 (quando cols === 2: zC2 = zBookcaseStart .. zBookcaseStart + colW)
            if (cols === 2) {
                const zC2 = zBookcaseStart;
                // Prateleira 1: Livros verticais
                [
                    { dz: 0.06, w: 0.035, h: 0.24, m: matBookNavy },
                    { dz: 0.095, w: 0.03, h: 0.21, m: matBookBeige },
                    { dz: 0.125, w: 0.04, h: 0.25, m: matBookTerra },
                    { dz: 0.165, w: 0.03, h: 0.22, m: matBookDark },
                    { dz: 0.195, w: 0.03, h: 0.19, m: matSofaGreen }
                ].forEach(b => tvUnitGroup.add(createBox(0.14, 0.45, zC2 + b.dz, 0.34, 0.45 + b.h, zC2 + b.dz + b.w, b.m)));

                // Prateleira 2: Livros deitados + jarra
                tvUnitGroup.add(createBox(0.14, 0.89, zC2 + 0.06, 0.35, 0.92, zC2 + 0.28, matBookBeige));
                tvUnitGroup.add(createBox(0.15, 0.92, zC2 + 0.07, 0.34, 0.95, zC2 + 0.27, matBookNavy));
                tvUnitGroup.add(createBox(0.16, 0.95, zC2 + 0.08, 0.33, 0.975, zC2 + 0.26, matBookTerra));
                const vC2 = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.06, 0.21, 20), matPlantPot);
                vC2.position.set(0.24, 0.995, zC2 + 0.35);
                tvUnitGroup.add(vC2);

                // Prateleira 3: Quadro apoiado
                tvUnitGroup.add(createBox(0.10, 1.30, zC2 + 0.08, 0.125, 1.56, zC2 + 0.34, matFrames));
                tvUnitGroup.add(createBox(0.125, 1.32, zC2 + 0.10, 0.13, 1.54, zC2 + 0.32, matBedLinen));

                // Prateleira 4: Jarra alta
                const vC2Top = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.065, 0.26, 20), matPlantPotDark);
                vC2Top.position.set(0.24, 1.84, zC2 + 0.22);
                tvUnitGroup.add(vC2Top);
            }
        }

        let currentChairModel = 'aura';
        function setChairModel(model) {
            currentChairModel = model;
            const isAura = (model === 'aura');
            for (let i = 0; i < animatedChairs.length; i++) {
                const c = animatedChairs[i];
                if (c.userData.auraGroup) c.userData.auraGroup.visible = isAura;
                if (c.userData.skansnasGroup) c.userData.skansnasGroup.visible = !isAura;
            }
            document.getElementById('btn-chair-aura')?.classList.toggle('active', isAura);
            document.getElementById('btn-chair-skansnas')?.classList.toggle('active', !isAura);
            showFridgeToast(isAura
                ? '🪑 Cadeiras de Jantar: Aura (Estofo Bege / Nogueira)'
                : '🪑 Cadeiras de Jantar: IKEA SKANSNÄS (Castanho Faia / Corda Natural)');
        }

        function setSideboardMirror(type) {
            currentSideboardMirror = type;
            const isRound = (type === 'round');
            if (sideboardMirrorRoundGroup) sideboardMirrorRoundGroup.visible = isRound;
            if (sideboardMirrorGridGroup) sideboardMirrorGridGroup.visible = !isRound;
            document.getElementById('btn-mirror-round')?.classList.toggle('active', isRound);
            document.getElementById('btn-mirror-grid')?.classList.toggle('active', !isRound);
            showFridgeToast(isRound
                ? '⭕ Espelho do Aparador: Redondo (Ø 110 cm)'
                : '🪟 Espelho do Aparador: Retangular 12 Painéis (4×3)');
        }

        function setFloorLampModel(model) {
            currentFloorLamp = model;
            const isArstid = (model === 'arstid');
            if (floorLampArstidGroup) floorLampArstidGroup.visible = isArstid;
            if (floorLampHektarGroup) floorLampHektarGroup.visible = !isArstid;
            const btnA = document.getElementById('btn-lamp-arstid');
            const btnH = document.getElementById('btn-lamp-hektar');
            if (btnA) btnA.classList.toggle('active', isArstid);
            if (btnH) btnH.classList.toggle('active', !isArstid);
            showFridgeToast(isArstid
                ? '💡 Candeeiro IKEA ÅRSTID (Latão e Branco • 155 cm)'
                : '🔦 Candeeiro IKEA HEKTAR (3 Projetores Cinzento Escuro • 176 cm)');
        }

        function setTvBookcaseColumns(cols) {
            buildTvUnit(cols);
            const btn1 = document.getElementById('btn-bookcase-1');
            const btn2 = document.getElementById('btn-bookcase-2');
            if (btn1) btn1.classList.toggle('active', cols === 1);
            if (btn2) btn2.classList.toggle('active', cols === 2);
            const totalLen = cols === 2 ? '4,00 m' : '3,10 m';
            showFridgeToast(`📚 Estante TV: ${cols} ${cols === 1 ? 'Coluna' : 'Colunas'} • Móvel ${totalLen} (TV centrada)`);
        }

        function setSofaWidth(width) {
            buildSofaKeen(width);
            const lbl = document.getElementById('sofa-width-label');
            if (lbl) lbl.textContent = width.toFixed(2).replace('.', ',') + ' m';
            [2.60, 2.80, 3.00, 3.20].forEach(w => {
                const id = 'btn-sofa-' + Math.round(w * 100);
                const btn = document.getElementById(id);
                if (btn) btn.classList.toggle('active', Math.abs(w - width) < 0.01);
            });
            if (floorLampMasterGroup) {
                floorLampMasterGroup.position.z = Math.max(9.75, 12.25 - width / 2.0 - 0.23);
            }
            showFridgeToast(`🛋️ Sofá Keen: Largura ${width.toFixed(2).replace('.', ',')} m (centrado com a TV)`);
        }

        function setTableModel(model) {
            currentTableModel = model;
            const is220 = (model === 220);
            if (table220ModelGroup) table220ModelGroup.visible = is220;
            if (table180ModelGroup) table180ModelGroup.visible = !is220;

            const btn180 = document.getElementById('btn-table-180');
            const btn220 = document.getElementById('btn-table-220');
            if (btn180) btn180.classList.toggle('active', !is220);
            if (btn220) btn220.classList.toggle('active', is220);

            for (let i = 0; i < animatedChairs.length; i++) {
                const c = animatedChairs[i];
                const activeCfg = is220 ? c.userData.cfg220 : c.userData.cfg180;
                if (activeCfg) {
                    c.userData.posRetracted = activeCfg.retracted;
                    c.userData.posExtended = activeCfg.extended;
                }
            }

            const dimLabel = is220 ? '220 ↔ 280 cm' : '180 ↔ 240 cm';
            showFridgeToast(`🍽️ Mesa de Jantar Nuveta: Modelo ${dimLabel}`);
        }

        // Sofá KEEN 3 Lugares com Chaise Longue (3,00 m) - Modelo único mantido
        let activeSofaModel = 'keen';
        let currentSofaModel = 'keen';
        function switchSofaModel(model) {
            activeSofaModel = 'keen';
            currentSofaModel = 'keen';
            if (sofaKeenGroup) sofaKeenGroup.visible = true;
        }

        function updateSofaUIButtons() {
            // Animações acionadas exclusivamente por clique direto no modelo 3D
        }

        function setLighting(mode) {
            const isDay = mode === 'day';
            document.getElementById('btn-day').classList.toggle('active', isDay);
            document.getElementById('btn-night').classList.toggle('active', !isDay);
            if (isDay) {
                ambientLight.intensity = 0.65; sunLight.intensity = 1.2; fillLight.intensity = 0.4;
                scene.background.set(0x0e1422); nightSpotsGroup.children.forEach(l => l.intensity = 0.0);
            } else {
                ambientLight.intensity = 0.15; sunLight.intensity = 0.05; fillLight.intensity = 0.05;
                scene.background.set(0x060911); nightSpotsGroup.children.forEach(l => l.intensity = 1.8);
            }
        }

        window.addEventListener('resize', () => {
            const w = container.clientWidth || window.innerWidth;
            const h = container.clientHeight || window.innerHeight;
            camera.aspect = w / h;
            camera.updateProjectionMatrix();
            renderer.setSize(w, h);
        });

        // CONSTRUÇÃO DETALHADA DO FRIGORÍFICO MIDEA MDRF705BIE70
        function buildMideaFrenchDoorRefrigerator() {
            scene.add(fridgeMasterGroup);

            // Dimensões e cotas rigorosas Midea MDRF705BIE70:
            // Posicionado no nicho da parede de 95 cm (X=5.67m a 6.62m), encostado à parede lateral de 61 cm (X=6.54 a 6.62m)
            // Centrado com precisão milimétrica: folga de ~1.8 cm para a abertura da porta e ~1.9 cm para a parede lateral
            const X1 = 5.718, X2 = 6.551; // Largura rigorosa Midea: 83.3 cm (centrado na parede de 95 cm: X=5.67 a 6.62m)
            const Z_BACK = 9.45, Z_FRONT_BODY = 9.995, Z_FRONT_DOOR = 10.05; // Profundidade 60.0 cm
            const Y_TOP = 1.91, Y_DIV = 0.86; // Altura: 191.0 cm
            const X_MID = (X1 + X2) / 2;

            // -------------------------------------------------------------
            // A. CARCAÇA EXTERIOR E ESTRUTURA FIXA (Dark Brushed Titanium)
            // -------------------------------------------------------------
            // Painel lateral esquerdo (junto à entrada da cozinha)
            fridgeMasterGroup.add(createBox(X1, 0.05, Z_BACK, X1 + 0.035, Y_TOP, Z_FRONT_BODY, matFridgeTitanium));
            // Painel lateral direito (encostado à coluna de fornos)
            fridgeMasterGroup.add(createBox(X2 - 0.035, 0.05, Z_BACK, X2, Y_TOP, Z_FRONT_BODY, matFridgeTitanium));
            // Teto superior com grelha de ventilação InstaFit
            fridgeMasterGroup.add(createBox(X1, Y_TOP - 0.035, Z_BACK, X2, Y_TOP, Z_FRONT_BODY, matFridgeTitanium));
            // Parede traseira com isolamento térmico
            fridgeMasterGroup.add(createBox(X1, 0.05, Z_BACK, X2, Y_TOP, Z_BACK + 0.04, matFridgeTitanium));
            // Rodapé inferior com grelha de ventilação frontal
            fridgeMasterGroup.add(createBox(X1, 0.0, Z_BACK, X2, 0.05, Z_FRONT_BODY - 0.03, matFridgeDarkTrim));
            fridgeMasterGroup.add(createBox(X1 + 0.04, 0.005, Z_FRONT_BODY - 0.03, X2 - 0.04, 0.045, Z_FRONT_BODY, matFridgeDarkTrim)); // grelha pés

            // Divisória horizontal isolante entre Frigorífico (cima) e Congelador (baixo)
            fridgeMasterGroup.add(createBox(X1 + 0.035, Y_DIV - 0.02, Z_BACK + 0.04, X2 - 0.035, Y_DIV + 0.015, Z_FRONT_BODY, matFridgeInteriorLiner));
            // Divisória estrutural entre as duas gavetas do congelador
            fridgeMasterGroup.add(createBox(X1 + 0.035, 0.45, Z_BACK + 0.04, X2 - 0.035, 0.465, Z_FRONT_BODY, matFridgeInteriorLiner));

            // -------------------------------------------------------------
            // B. INTERIOR DO FRIGORÍFICO (Zona Superior: Y=0.875 a 1.875m)
            // -------------------------------------------------------------
            // Revestimento interior branco higiénico
            fridgeMasterGroup.add(createBox(X1 + 0.035, Y_DIV + 0.015, Z_BACK + 0.04, X2 - 0.035, Y_TOP - 0.035, Z_BACK + 0.045, matFridgeInteriorLiner));
            // Painel central "Multi-Air Flow" em inox escovado com ranhuras de arrefecimento
            fridgeMasterGroup.add(createBox(X_MID - 0.105, Y_DIV + 0.06, Z_BACK + 0.045, X_MID + 0.105, Y_TOP - 0.08, Z_BACK + 0.055, matInox));

            // 3 Prateleiras em Vidro Temperado com friso frontal em alumínio acetinado
            const shelfLevels = [1.18, 1.40, 1.62];
            shelfLevels.forEach(y => {
                const shelf = createBox(X1 + 0.04, y, Z_BACK + 0.05, X2 - 0.04, y + 0.012, Z_FRONT_BODY - 0.03, matFridgeGlassShelves);
                fridgeMasterGroup.add(shelf);
                const trim = createBox(X1 + 0.04, y, Z_FRONT_BODY - 0.03, X2 - 0.04, y + 0.014, Z_FRONT_BODY - 0.015, matInox);
                fridgeMasterGroup.add(trim);
            });

            // 2 Gavetas Inferiores de Frescura Transparente (Humidity Care & Fresh Zone)
            const cY1 = Y_DIV + 0.02, cY2 = Y_DIV + 0.28;
            // Gaveta Esquerda
            const crisperL = createBox(X1 + 0.045, cY1, Z_BACK + 0.06, X_MID - 0.015, cY2, Z_FRONT_BODY - 0.02, matFridgeCrisper);
            fridgeMasterGroup.add(crisperL);
            fridgeMasterGroup.add(createBox(X1 + 0.06, cY2 - 0.03, Z_FRONT_BODY - 0.02, X_MID - 0.03, cY2, Z_FRONT_BODY - 0.01, matInox)); // pega gaveta
            // Gaveta Direita
            const crisperR = createBox(X_MID + 0.015, cY1, Z_BACK + 0.06, X2 - 0.045, cY2, Z_FRONT_BODY - 0.02, matFridgeCrisper);
            fridgeMasterGroup.add(crisperR);
            fridgeMasterGroup.add(createBox(X_MID + 0.03, cY2 - 0.03, Z_FRONT_BODY - 0.02, X2 - 0.06, cY2, Z_FRONT_BODY - 0.01, matInox)); // pega gaveta

            // Barra de Luz LED Superior no teto do frigorífico
            const ledLamp = createBox(X_MID - 0.20, Y_TOP - 0.045, Z_BACK + 0.15, X_MID + 0.20, Y_TOP - 0.036, Z_FRONT_BODY - 0.10, matFridgeLedLight);
            fridgeMasterGroup.add(ledLamp);

            // Ponto de luz dinâmico interior (acende gradualmente ao abrir o frigorífico)
            fridgeInteriorPointLight = new THREE.PointLight(0xEDF7FF, 0.0, 3.8, 2.0);
            fridgeInteriorPointLight.position.set(X_MID, Y_TOP - 0.12, 9.75);
            fridgeMasterGroup.add(fridgeInteriorPointLight);

            // -------------------------------------------------------------
            // C. PORTAS FRANCESAS SUPERIORES (Abrir/Fechar com Rotação Y)
            // -------------------------------------------------------------
            const doorW = (X2 - X1) / 2 - 0.002; // 0.4145m cada folha
            const doorH = Y_TOP - Y_DIV - 0.01; // 1.04m

            // 1. Porta Francesa Esquerda (Pivot Hinge em X1=5.90, Z=10.00)
            fridgeDoorLeftGroup.position.set(X1, 0, Z_FRONT_BODY);
            fridgeMasterGroup.add(fridgeDoorLeftGroup);

            // Folha de porta esquerda (coordenadas locais relativas ao pivot)
            const doorLMesh = createBox(0.001, Y_DIV + 0.01, 0.0, doorW, Y_TOP - 0.005, 0.055, matFridgeTitanium);
            doorLMesh.userData = { type: 'fridge' };
            fridgeDoorLeftGroup.add(doorLMesh);
            fridgeClickableObjects.push(doorLMesh);

            // Puxador integrado vertical encastrado na aresta central interior
            fridgeDoorLeftGroup.add(createBox(doorW - 0.025, Y_DIV + 0.01, 0.01, doorW, Y_DIV + 0.45, 0.056, matFridgeDarkTrim));

            // Ecrã Digital Touch Screen LED elegante na face da porta esquerda (4°C / -18°C)
            const displayMesh = createBox(0.14, 1.42, 0.0555, 0.28, 1.62, 0.057, matFridgeDisplayPanel);
            displayMesh.userData = { type: 'fridge' };
            fridgeDoorLeftGroup.add(displayMesh);
            fridgeClickableObjects.push(displayMesh);

            // Indicador luminoso digital do ecrã
            const screenLed1 = createBox(0.16, 1.54, 0.0572, 0.26, 1.57, 0.058, matFridgeDisplayLed);
            fridgeDoorLeftGroup.add(screenLed1);
            const screenLed2 = createBox(0.16, 1.46, 0.0572, 0.24, 1.49, 0.058, matFridgeDisplayLed);
            fridgeDoorLeftGroup.add(screenLed2);

            // 3 Prateleiras/Balcões de porta interiores para garrafas e condimentos
            [0.94, 1.25, 1.56].forEach(by => {
                const b = createBox(0.03, by, -0.08, doorW - 0.03, by + 0.10, 0.0, matFridgeCrisper);
                fridgeDoorLeftGroup.add(b);
                const bEdge = createBox(0.03, by + 0.08, -0.085, doorW - 0.03, by + 0.10, -0.075, matInox);
                fridgeDoorLeftGroup.add(bEdge);
            });

            // 2. Porta Francesa Direita (Pivot Hinge em X2=6.733, Z=10.00)
            fridgeDoorRightGroup.position.set(X2, 0, Z_FRONT_BODY);
            fridgeMasterGroup.add(fridgeDoorRightGroup);

            // Folha de porta direita (coordenadas locais relativas ao pivot)
            const doorRMesh = createBox(-doorW, Y_DIV + 0.01, 0.0, -0.001, Y_TOP - 0.005, 0.055, matFridgeTitanium);
            doorRMesh.userData = { type: 'fridge' };
            fridgeDoorRightGroup.add(doorRMesh);
            fridgeClickableObjects.push(doorRMesh);

            // Puxador integrado vertical encastrado
            fridgeDoorRightGroup.add(createBox(-doorW, Y_DIV + 0.01, 0.01, -doorW + 0.025, Y_DIV + 0.45, 0.056, matFridgeDarkTrim));

            // Logótipo Midea cromado minimalista no topo da porta direita
            fridgeDoorRightGroup.add(createBox(-0.25, Y_TOP - 0.09, 0.0555, -0.16, Y_TOP - 0.075, 0.0565, matInox));

            // 3 Prateleiras/Balcões de porta interiores
            [0.94, 1.25, 1.56].forEach(by => {
                const b = createBox(-doorW + 0.03, by, -0.08, -0.03, by + 0.10, 0.0, matFridgeCrisper);
                fridgeDoorRightGroup.add(b);
                const bEdge = createBox(-doorW + 0.03, by + 0.08, -0.085, -0.03, by + 0.10, -0.075, matInox);
                fridgeDoorRightGroup.add(bEdge);
            });

            // -------------------------------------------------------------
            // D. GAVETAS DO CONGELADOR INFERIORES (Abrir/Fechar com Deslizamento Z)
            // -------------------------------------------------------------
            // 1. Gaveta Superior do Congelador (Y=0.465 a 0.845m)
            freezerDrawerTopGroup.position.set(0, 0, 0);
            fridgeMasterGroup.add(freezerDrawerTopGroup);

            const drawerTopFront = createBox(X1 + 0.002, 0.465, Z_FRONT_BODY, X2 - 0.002, 0.845, Z_FRONT_DOOR, matFridgeTitanium);
            drawerTopFront.userData = { type: 'freezer' };
            freezerDrawerTopGroup.add(drawerTopFront);
            fridgeClickableObjects.push(drawerTopFront);

            // Puxador integrado de gola na aresta superior da gaveta
            freezerDrawerTopGroup.add(createBox(X1 + 0.15, 0.815, Z_FRONT_BODY + 0.01, X2 - 0.15, 0.845, Z_FRONT_DOOR - 0.01, matFridgeDarkTrim));

            // Cesto interior de arrumação do congelador
            const basketTop = createBox(X1 + 0.05, 0.49, Z_BACK + 0.06, X2 - 0.05, 0.78, Z_FRONT_BODY - 0.01, matFridgeCrisper);
            freezerDrawerTopGroup.add(basketTop);

            // 2. Gaveta Inferior Profunda do Congelador (Y=0.055 a 0.445m)
            freezerDrawerBottomGroup.position.set(0, 0, 0);
            fridgeMasterGroup.add(freezerDrawerBottomGroup);

            const drawerBottomFront = createBox(X1 + 0.002, 0.055, Z_FRONT_BODY, X2 - 0.002, 0.445, Z_FRONT_DOOR, matFridgeTitanium);
            drawerBottomFront.userData = { type: 'freezer' };
            freezerDrawerBottomGroup.add(drawerBottomFront);
            fridgeClickableObjects.push(drawerBottomFront);

            // Puxador integrado de gola na aresta superior da gaveta
            freezerDrawerBottomGroup.add(createBox(X1 + 0.15, 0.415, Z_FRONT_BODY + 0.01, X2 - 0.15, 0.445, Z_FRONT_DOOR - 0.01, matFridgeDarkTrim));

            // Cesto interior fundo do congelador
            const basketBottom = createBox(X1 + 0.05, 0.08, Z_BACK + 0.06, X2 - 0.05, 0.39, Z_FRONT_BODY - 0.01, matFridgeCrisper);
            freezerDrawerBottomGroup.add(basketBottom);

            // Configurar interação por clique e hover nos componentes
            setupFridgeInteraction();
        }

        // Estado e Lógica de Abertura/Fecho Interativo
        let isFridgeOpen = false;
        let isFreezerOpen = false;

        function showFridgeToast(msg) {
            const toast = document.getElementById('fridge-toast');
            if (!toast) return;
            toast.textContent = msg;
            toast.style.opacity = '1';
            clearTimeout(window._fridgeToastTimer);
            window._fridgeToastTimer = setTimeout(() => {
                toast.style.opacity = '0';
            }, 2500);
        }

        function toggleFridge() {
            isFridgeOpen = !isFridgeOpen;
            showFridgeToast(isFridgeOpen ? '❄️ Frigorífico Midea MDRF705BIE70: Portas Abertas' : '❄️ Frigorífico Midea: Portas Fechadas');
        }

        function toggleFreezer() {
            isFreezerOpen = !isFreezerOpen;
            showFridgeToast(isFreezerOpen ? '🧊 Congelador Midea MDRF705BIE70: Gavetas Abertas' : '🧊 Congelador Midea: Gavetas Fechadas');
        }

        function toggleOven() {
            isOvenOpen = !isOvenOpen;
            showFridgeToast(isOvenOpen ? '🔥 Forno Multifunções Embutido: Porta Aberta (Luz Halogéneo ON)' : '🔥 Forno Multifunções: Porta Fechada');
        }

        function setTableExtension(extended) {
            isTableExtended = extended;
            targetTableExtension = isTableExtended ? 1.0 : 0.0;
            const extLen = currentTableModel === 220 ? '280 cm' : '240 cm';
            const retLen = currentTableModel === 220 ? '220 cm' : '180 cm';

            showFridgeToast(isTableExtended 
                ? `🍽️ Mesa de Jantar Nuveta: Estendida para ${extLen} (3 cadeiras de cada lado)` 
                : `🍽️ Mesa de Jantar Nuveta: Recolhida para ${retLen} (2 cadeiras nos topos curvos)`);
        }

        function toggleTableExtension() {
            setTableExtension(!isTableExtended);
        }

        function toggleWindow(winId) {
            const w = windowStates[winId];
            if (!w) return;
            w.isOpen = !w.isOpen;
            if (winId === 'kitchen') {
                w.targetX = w.isOpen ? 0.75 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Janela Panorâmica da Cozinha: Aberta' : '🪟 Janela da Cozinha: Fechada');
            } else if (winId === 'living') {
                w.targetX = w.isOpen ? -0.90 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Portada Panorâmica da Sala: Aberta para a Varanda' : '🪟 Portada da Sala: Fechada');
            } else if (winId === 'suite') {
                w.targetX = w.isOpen ? -0.75 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Janela da Suite Principal: Aberta' : '🪟 Janela da Suite: Fechada');
            } else if (winId === 'bedroomMid') {
                w.targetX = w.isOpen ? -0.75 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Janela do Quarto do Meio: Aberta' : '🪟 Janela do Quarto do Meio: Fechada');
            } else if (winId === 'bedroom2') {
                w.targetX = w.isOpen ? -0.75 : 0.0;
                showFridgeToast(w.isOpen ? '🪟 Janela do Quarto 2: Aberta' : '🪟 Janela do Quarto 2: Fechada');
            }
        }

        function toggleSofaChaise() {
            if (sofaKeenChaiseLid) {
                sofaKeenChaiseLid.userData.isOpen = !sofaKeenChaiseLid.userData.isOpen;
                sofaKeenChaiseLid.userData.targetRotZ = sofaKeenChaiseLid.userData.isOpen ? -0.68 : 0.0;
                showFridgeToast(sofaKeenChaiseLid.userData.isOpen ? '📦 Baú da Chaise-longue Keen Aberto (Arrumação)' : '📦 Baú da Chaise-longue Keen Fechado');
            }
            updateSofaUIButtons();
        }

        function toggleSofaBed() {
            if (sofaKeenSlidingSeats) {
                sofaKeenSlidingSeats.userData.isOpen = !sofaKeenSlidingSeats.userData.isOpen;
                sofaKeenSlidingSeats.userData.targetX = sofaKeenSlidingSeats.userData.isOpen ? -0.52 : 0.0;
                showFridgeToast(sofaKeenSlidingSeats.userData.isOpen ? '🛏️ Cama do Sofá Keen Estendida (Modo Cama)' : '🛏️ Sofá Keen Recolhido');
            }
            updateSofaUIButtons();
        }

        function setupFridgeInteraction() {
            const raycaster = new THREE.Raycaster();
            const mouse = new THREE.Vector2();
            let pDownX = 0, pDownY = 0;

            renderer.domElement.addEventListener('pointerdown', (e) => {
                pDownX = e.clientX;
                pDownY = e.clientY;
            });

            renderer.domElement.addEventListener('pointerup', (e) => {
                const dist = Math.hypot(e.clientX - pDownX, e.clientY - pDownY);
                if (dist > 6) return; // Movimento de arrasto da órbita 3D

                const rect = renderer.domElement.getBoundingClientRect();
                mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
                mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

                raycaster.setFromCamera(mouse, camera);
                const allClickables = [
                    ...fridgeClickableObjects, 
                    ...chairClickableObjects, 
                    ...sofaClickableObjects, 
                    ...ovenClickableObjects, 
                    ...tvClickableObjects, 
                    ...windowClickableObjects,
                    ...tableClickableObjects,
                    ...sideboardClickableObjects,
                    ...acClickableObjects,
                    ...loungeClickableObjects,
                    ...curtainClickableObjects,
                    ...lampClickableObjects,
                    ...mirrorClickableObjects
                ];
                const hits = raycaster.intersectObjects(allClickables, true);
                if (hits.length > 0) {
                    let cur = hits[0].object;
                    while (cur && !cur.userData?.type && cur.parent) cur = cur.parent;
                    const uType = cur?.userData?.type;
                    if (uType === 'fridge') {
                        toggleFridge();
                    } else if (uType === 'freezer') {
                        toggleFreezer();
                    } else if (uType === 'chair') {
                        const chair = cur.userData.chairGroup;
                        if (chair) {
                            chair.userData.isPulled = !chair.userData.isPulled;
                            showFridgeToast(chair.userData.isPulled ? '🪑 Cadeira puxada para fora' : '🪑 Cadeira arrumada debaixo da mesa');
                        }
                    } else if (uType === 'sideboard') {
                        showFridgeToast('🗄️ Aparador Ildara 170×45 cm (SKLUM: Madeira de Mangueira, Vidro Estriado e Puxadores Pretos)');
                    } else if (uType === 'ac-unit') {
                        showFridgeToast('❄️ Ar Condicionado Split Mural: 22°C (Modo Silencioso / Eco)');
                    } else if (uType === 'lillesater') {
                        lillesaterSwivelDir = !lillesaterSwivelDir;
                        lillesaterSwivelTargetRot = lillesaterSwivelDir ? (Math.PI * 0.65) : (Math.PI * 0.22);
                        showFridgeToast('🪑 Poltrona Giratória LILLESÄTER (IKEA Axvall branco-bege: 70 × 79 × 71 cm)');
                    } else if (uType === 'lillesater-pouf') {
                        showFridgeToast('🪑 Cadeirão/Pufe sem Costas Axvall branco-bege (70 × 70 × 42 cm)');
                    } else if (uType === 'curtain') {
                        isCurtainsOpen = !isCurtainsOpen;
                        targetCurtainScale = isCurtainsOpen ? 0.22 : 1.0;
                        showFridgeToast(isCurtainsOpen ? '🪟 Cortinas Brancas: Abertas ao meio' : '🪟 Cortinas Brancas: Fechadas');
                    } else if (uType === 'floor-lamp') {
                        setFloorLampModel(currentFloorLamp === 'arstid' ? 'hektar' : 'arstid');
                    } else if (uType === 'sideboard-mirror') {
                        setSideboardMirror(currentSideboardMirror === 'round' ? 'grid' : 'round');
                    } else if (uType === 'petra-table') {
                        showFridgeToast('🪨 Mesa de Centro Orgânica Petra (Gato Preto: 100 × 64 × 38 cm)');
                    } else if (uType === 'dining-table') {
                        toggleTableExtension();
                    } else if (uType === 'sofa-chaise') {
                        toggleSofaChaise();
                    } else if (uType === 'sofa-bed') {
                        toggleSofaBed();
                    } else if (uType === 'oven') {
                        toggleOven();
                    } else if (uType === 'tv') {
                        showFridgeToast('📺 Samsung OLED 77S95H (77" • 178,3 × 109 cm) sobre o móvel de TV');
                    } else if (uType === 'window') {
                        toggleWindow(cur.userData.windowId);
                    }
                }
            });

            renderer.domElement.addEventListener('pointermove', (e) => {
                const rect = renderer.domElement.getBoundingClientRect();
                mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
                mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;

                raycaster.setFromCamera(mouse, camera);
                const allClickables = [
                    ...fridgeClickableObjects, 
                    ...chairClickableObjects, 
                    ...sofaClickableObjects, 
                    ...ovenClickableObjects, 
                    ...tvClickableObjects, 
                    ...windowClickableObjects,
                    ...tableClickableObjects,
                    ...sideboardClickableObjects,
                    ...acClickableObjects,
                    ...loungeClickableObjects,
                    ...curtainClickableObjects,
                    ...lampClickableObjects,
                    ...mirrorClickableObjects
                ];
                const hits = raycaster.intersectObjects(allClickables, true);
                container.style.cursor = hits.length > 0 ? 'pointer' : 'default';
            });
        }

        function animate() {
            requestAnimationFrame(animate);

            // Interpolação física suave (lerp) para abertura/fecho das portas e gavetas do Frigorífico Midea
            if (fridgeDoorLeftGroup && fridgeDoorRightGroup) {
                const targetAngleLeft = isFridgeOpen ? (Math.PI * 0.62) : 0.0;
                const targetAngleRight = isFridgeOpen ? (Math.PI * 0.50) : 0.0; // Exatamente 90 graus na porta direita
                fridgeDoorLeftGroup.rotation.y = THREE.MathUtils.lerp(fridgeDoorLeftGroup.rotation.y, -targetAngleLeft, 0.09);
                fridgeDoorRightGroup.rotation.y = THREE.MathUtils.lerp(fridgeDoorRightGroup.rotation.y, targetAngleRight, 0.09);
            }
            if (fridgeInteriorPointLight) {
                const targetLight = isFridgeOpen ? 1.6 : 0.0;
                fridgeInteriorPointLight.intensity = THREE.MathUtils.lerp(fridgeInteriorPointLight.intensity, targetLight, 0.09);
            }
            if (freezerDrawerTopGroup && freezerDrawerBottomGroup) {
                const targetZTop = isFreezerOpen ? 0.36 : 0.0;
                const targetZBottom = isFreezerOpen ? 0.30 : 0.0;
                freezerDrawerTopGroup.position.z = THREE.MathUtils.lerp(freezerDrawerTopGroup.position.z, targetZTop, 0.09);
                freezerDrawerBottomGroup.position.z = THREE.MathUtils.lerp(freezerDrawerBottomGroup.position.z, targetZBottom, 0.09);
            }

            // Animação suave (lerp) da porta rebatível e luz halogéneo do Forno Multifunções
            if (ovenDoorGroup) {
                const targetOvenRotZ = isOvenOpen ? 1.52 : 0.0;
                ovenDoorGroup.rotation.z = THREE.MathUtils.lerp(ovenDoorGroup.rotation.z, targetOvenRotZ, 0.10);
            }
            if (ovenInteriorPointLight) {
                const targetOvenLight = isOvenOpen ? 1.8 : 0.0;
                ovenInteriorPointLight.intensity = THREE.MathUtils.lerp(ovenInteriorPointLight.intensity, targetOvenLight, 0.10);
            }

            // Animação suave (lerp) das janelas de correr (Cozinha, Portada da Sala e Quartos)
            for (const winKey in windowStates) {
                const win = windowStates[winKey];
                if (win.currentGroup) {
                    win.currentGroup.position.x = THREE.MathUtils.lerp(win.currentGroup.position.x, win.targetX, 0.10);
                }
            }

            // Animação suave (lerp) da extensão da mesa de jantar Nuveta (0.0 = 220 cm, 1.0 = 280 cm)
            tableExtensionProgress = THREE.MathUtils.lerp(tableExtensionProgress, targetTableExtension, 0.08);

            if (tableWest220Group) tableWest220Group.position.x = -0.30 * tableExtensionProgress;
            if (tableEast220Group) tableEast220Group.position.x = 0.30 * tableExtensionProgress;
            if (tableWest180Group) tableWest180Group.position.x = -0.30 * tableExtensionProgress;
            if (tableEast180Group) tableEast180Group.position.x = 0.30 * tableExtensionProgress;
            if (tableCenterLeafGroup) {
                tableCenterLeafGroup.scale.x = Math.max(0.001, tableExtensionProgress);
                tableCenterLeafGroup.visible = (tableExtensionProgress > 0.01);
            }

            // Animação suave (lerp) das 6 cadeiras de jantar Aura ao serem puxadas/arrumadas e na extensão da mesa
            const tP = tableExtensionProgress;
            for (let i = 0; i < animatedChairs.length; i++) {
                const c = animatedChairs[i];
                if (!c.userData.posRetracted || !c.userData.posExtended) continue;

                const isPulled = c.userData.isPulled;
                const rPos = isPulled ? c.userData.posRetracted.pulled : c.userData.posRetracted.tucked;
                const ePos = isPulled ? c.userData.posExtended.pulled : c.userData.posExtended.tucked;

                const targetX = THREE.MathUtils.lerp(rPos.x, ePos.x, tP);
                const targetZ = THREE.MathUtils.lerp(rPos.z, ePos.z, tP);
                const targetRotY = THREE.MathUtils.lerp(c.userData.posRetracted.rotY, c.userData.posExtended.rotY, tP);

                c.position.x = THREE.MathUtils.lerp(c.position.x, targetX, 0.12);
                c.position.z = THREE.MathUtils.lerp(c.position.z, targetZ, 0.12);
                c.rotation.y = THREE.MathUtils.lerp(c.rotation.y, targetRotY, 0.12);
            }

            // Animação suave (lerp) do baú da chaise-longue e cama do sofá Keen
            if (sofaKeenChaiseLid) {
                sofaKeenChaiseLid.rotation.z = THREE.MathUtils.lerp(sofaKeenChaiseLid.rotation.z, sofaKeenChaiseLid.userData.targetRotZ || 0, 0.10);
            }
            if (sofaKeenSlidingSeats) {
                sofaKeenSlidingSeats.position.x = THREE.MathUtils.lerp(sofaKeenSlidingSeats.position.x, sofaKeenSlidingSeats.userData.targetX || 0, 0.10);
            }

            // Rotação suave (lerp) da Poltrona Giratória LILLESÄTER
            if (lillesaterGroup) {
                lillesaterGroup.rotation.y = THREE.MathUtils.lerp(lillesaterGroup.rotation.y, lillesaterSwivelTargetRot, 0.10);
            }

            // Abertura e fecho suave (lerp) ao meio das cortinas brancas da sala
            if (curtainLeftGroup && curtainRightGroup) {
                curtainLeftGroup.scale.x = THREE.MathUtils.lerp(curtainLeftGroup.scale.x, targetCurtainScale, 0.10);
                curtainRightGroup.scale.x = THREE.MathUtils.lerp(curtainRightGroup.scale.x, targetCurtainScale, 0.10);
            }

            const nowWalk = performance.now();
            const dtWalk = Math.min(0.05, (nowWalk - lastWalkTime) / 1000);
            lastWalkTime = nowWalk;

            if (isWalkthroughActive) {
                let fwd = 0;
                let strafe = 0;
                if (walkKeys['ArrowUp'] || walkKeys['KeyW']) fwd += 1;
                if (walkKeys['ArrowDown'] || walkKeys['KeyS']) fwd -= 1;
                if (walkKeys['ArrowRight'] || walkKeys['KeyD']) strafe += 1;
                if (walkKeys['ArrowLeft'] || walkKeys['KeyA']) strafe -= 1;

                if (fwd !== 0 || strafe !== 0) {
                    const len = Math.hypot(fwd, strafe);
                    fwd /= len;
                    strafe /= len;
                    const speed = 2.6 * dtWalk;
                    const sinY = Math.sin(walkYaw);
                    const cosY = Math.cos(walkYaw);
                    const moveX = (-sinY * fwd + cosY * strafe) * speed;
                    const moveZ = (-cosY * fwd - sinY * strafe) * speed;

                    if (!collidesWithWall(camera.position.x + moveX, camera.position.z)) {
                        camera.position.x += moveX;
                    }
                    if (!collidesWithWall(camera.position.x, camera.position.z + moveZ)) {
                        camera.position.z += moveZ;
                    }
                }
                camera.position.y = 1.65;
            } else {
                if (animProgress < 1.0) {
                    animProgress += 0.035;
                    camera.position.lerp(targetCamPos, 0.1);
                    controls.target.lerp(targetControlsTarget, 0.1);
                }
                controls.update();
            }
            updateLabels();
            renderer.render(scene, camera);
        }

        // ========================================================
        // ESTÚDIO DE RENDER REALISTA DA SALA (3 VISTAS + COTAS)
        // ========================================================
        function openRenderStudio() {
            const modal = document.getElementById('render-modal');
            if (modal) modal.classList.add('open');
            // Fechar menus laterais se abertos para visão limpa
            if (typeof appSidebarOpen !== 'undefined' && appSidebarOpen) toggleAppSidebar();
            setTimeout(() => generateSalaRenders(), 80);
        }

        function closeRenderStudio() {
            const modal = document.getElementById('render-modal');
            if (modal) modal.classList.remove('open');
        }

        function createInteriorEnvTexture(offRenderer) {
            const c = document.createElement('canvas');
            c.width = 512; c.height = 256;
            const ctx = c.getContext('2d');
            const grad = ctx.createLinearGradient(0, 0, 0, 256);
            grad.addColorStop(0.0, '#F8FAFC');   // Teto branco luminoso
            grad.addColorStop(0.45, '#ECE6DC');  // Paredes quentes
            grad.addColorStop(0.55, '#D4C2AA');  // Reflexo soalho carvalho
            grad.addColorStop(1.0, '#6B553E');
            ctx.fillStyle = grad;
            ctx.fillRect(0, 0, 512, 256);

            // Simular janela Sul luminosa para reflexos realistas nos espelhos e vidro
            ctx.fillStyle = 'rgba(255, 252, 240, 0.92)';
            ctx.fillRect(190, 55, 130, 110);

            const eqTex = new THREE.CanvasTexture(c);
            eqTex.mapping = THREE.EquirectangularReflectionMapping;
            eqTex.encoding = THREE.sRGBEncoding;

            const pmrem = new THREE.PMREMGenerator(offRenderer);
            pmrem.compileEquirectangularShader();
            const envRT = pmrem.fromEquirectangular(eqTex);
            eqTex.dispose();
            pmrem.dispose();
            return envRT;
        }

        function drawDimensionLine(ctx, x1, y1, x2, y2, label, color = '#38BDF8', offsetLabelY = -8) {
            ctx.save();
            ctx.strokeStyle = color;
            ctx.fillStyle = color;
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.moveTo(x1, y1);
            ctx.lineTo(x2, y2);
            ctx.stroke();

            // Ticks nas extremidades
            const angle = Math.atan2(y2 - y1, x2 - x1);
            const tick = 6;
            [[x1, y1], [x2, y2]].forEach(([px, py]) => {
                ctx.beginPath();
                ctx.moveTo(px - Math.sin(angle) * tick, py + Math.cos(angle) * tick);
                ctx.lineTo(px + Math.sin(angle) * tick, py - Math.cos(angle) * tick);
                ctx.stroke();
            });

            const mx = (x1 + x2) / 2;
            const my = (y1 + y2) / 2 + offsetLabelY;
            ctx.font = 'bold 14px "Plus Jakarta Sans", sans-serif';
            const metrics = ctx.measureText(label);
            const padX = 6, padY = 4;
            ctx.fillStyle = 'rgba(11, 15, 25, 0.88)';
            ctx.fillRect(mx - metrics.width / 2 - padX, my - 11 - padY / 2, metrics.width + padX * 2, 18 + padY);
            ctx.strokeStyle = color;
            ctx.lineWidth = 1;
            ctx.strokeRect(mx - metrics.width / 2 - padX, my - 11 - padY / 2, metrics.width + padX * 2, 18 + padY);
            ctx.fillStyle = '#F8FAFC';
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText(label, mx, my - 1);
            ctx.restore();
        }

        function generateSalaRenders() {
            const grid = document.getElementById('render-grid');
            const statusEl = document.getElementById('render-status-text');
            if (!grid) return;

            if (statusEl) statusEl.textContent = 'A renderizar 3 vistas de alta resolução (PBR + Reflexos + Cotas)...';

            const W = 1440, H = 900;
            const offRenderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
            offRenderer.setSize(W, H);
            offRenderer.shadowMap.enabled = true;
            offRenderer.shadowMap.type = THREE.PCFSoftShadowMap;
            offRenderer.toneMapping = THREE.ACESFilmicToneMapping;
            offRenderer.toneMappingExposure = 1.18;
            offRenderer.outputEncoding = THREE.sRGBEncoding;

            // Guardar estado atual da cena e etiquetas
            const prevEnv = scene.environment;
            const prevBg = scene.background.clone();
            const envRT = createInteriorEnvTexture(offRenderer);
            scene.environment = envRT.texture;
            scene.background = new THREE.Color(0x161D2E);

            // Luzes extra de estúdio na Sala (luz natural da janela Sul + luz de enchimento interior)
            const renderLightsGroup = new THREE.Group();
            const sunBounce = new THREE.DirectionalLight(0xFFF6E8, 0.85);
            sunBounce.position.set(2.4, 2.2, 15.5);
            sunBounce.target.position.set(2.4, 0.5, 10.0);
            renderLightsGroup.add(sunBounce);
            renderLightsGroup.add(sunBounce.target);

            const salaCeilingGlow1 = new THREE.PointLight(0xFFF2DC, 0.65, 9.0);
            salaCeilingGlow1.position.set(2.4, 2.45, 8.8);
            renderLightsGroup.add(salaCeilingGlow1);

            const salaCeilingGlow2 = new THREE.PointLight(0xFFF2DC, 0.70, 9.0);
            salaCeilingGlow2.position.set(2.4, 2.45, 12.25);
            renderLightsGroup.add(salaCeilingGlow2);

            scene.add(renderLightsGroup);

            // --------------------------------------------------------
            // IMAGEM 1: VISTA DE TOPO COM DISTÂNCIAS ENTRE MÓVEIS E PAREDES
            // --------------------------------------------------------
            const aspect = W / H;
            const viewH = 8.4; // cobre Z = 6.75 a 15.15 m
            const viewW = viewH * aspect;
            const orthoCam = new THREE.OrthographicCamera(-viewW / 2, viewW / 2, viewH / 2, -viewH / 2, 0.1, 30);
            const cxTop = 2.35, czTop = 10.85;
            orthoCam.position.set(cxTop, 12.0, czTop);
            orthoCam.up.set(0, 0, -1); // Norte em cima (-Z), Sul em baixo (+Z), Oeste à esquerda (-X), Este à direita (+X)
            orthoCam.lookAt(cxTop, 0, czTop);
            orthoCam.updateMatrixWorld();

            offRenderer.render(scene, orthoCam);

            // Desenhar cotas dinâmicas sobre a vista de topo num Canvas 2D
            const c2d = document.createElement('canvas');
            c2d.width = W; c2d.height = H;
            const ctx = c2d.getContext('2d');
            ctx.drawImage(offRenderer.domElement, 0, 0);

            function w2px(wx, wz) {
                const px = ((wx - cxTop) / viewW + 0.5) * W;
                const py = ((wz - czTop) / viewH + 0.5) * H;
                return [px, py];
            }

            // Cotas reais baseadas nas seleções atuais
            const tableHalfLen = (currentTableModel === 220 ? 1.10 : 0.90) + (isTableExtended ? 0.30 : 0.0);
            const tableXMin = 2.40 - tableHalfLen;
            const tableXMax = 2.40 + tableHalfLen;
            const tableLenCm = Math.round(tableHalfLen * 200);
            const distIldaraToTableCm = Math.round((tableXMin - 0.45) * 100);
            const distTableToEastCm = Math.round((4.70 - tableXMax) * 100);
            const sofaHalf = currentSofaWidth / 2;
            const sofaZMin = 12.25 - sofaHalf;
            const sofaZMax = 12.25 + sofaHalf;
            const tvLenM = (currentBookcaseCols === 2 ? '4,00 m' : '3,10 m');
            const tvZMin = currentBookcaseCols === 2 ? 10.25 : 10.70;
            const tvZMax = currentBookcaseCols === 2 ? 14.25 : 13.80;

            // Largura da Sala (4,70 m)
            const [pSalaW1x, pSalaW1y] = w2px(0.00, 14.65);
            const [pSalaW2x, pSalaW2y] = w2px(4.70, 14.65);
            drawDimensionLine(ctx, pSalaW1x, pSalaW1y, pSalaW2x, pSalaW2y, 'Sala: 4,70 m', '#60A5FA', 14);

            // Tapete ↔ Paredes (65 cm cada lado)
            const [r1x, r1y] = w2px(0.00, 13.95);
            const [r2x, r2y] = w2px(0.65, 13.95);
            drawDimensionLine(ctx, r1x, r1y, r2x, r2y, '65 cm', '#34D399', -12);
            const [r3x, r3y] = w2px(4.05, 13.95);
            const [r4x, r4y] = w2px(4.70, 13.95);
            drawDimensionLine(ctx, r3x, r3y, r4x, r4y, '65 cm', '#34D399', -12);

            // Aparador Ildara ↔ Mesa de Jantar & Mesa ↔ Parede Este
            const [t1x, t1y] = w2px(0.45, 8.65);
            const [t2x, t2y] = w2px(tableXMin, 8.65);
            drawDimensionLine(ctx, t1x, t1y, t2x, t2y, `${distIldaraToTableCm} cm`, '#FBBF24', -14);

            const [t3x, t3y] = w2px(tableXMax, 8.65);
            const [t4x, t4y] = w2px(4.70, 8.65);
            drawDimensionLine(ctx, t3x, t3y, t4x, t4y, `${distTableToEastCm} cm`, '#FBBF24', -14);

            // Comprimento da Mesa Nuveta
            const [tm1x, tm1y] = w2px(tableXMin, 7.80);
            const [tm2x, tm2y] = w2px(tableXMax, 7.80);
            drawDimensionLine(ctx, tm1x, tm1y, tm2x, tm2y, `Mesa ${tableLenCm} × 110 cm`, '#F472B6', -10);

            // TV ↔ Mesa Petra & Mesa Petra ↔ Chaise/Sofá
            const [pt1x, pt1y] = w2px(0.46, 12.25);
            const [pt2x, pt2y] = w2px(1.83, 12.25);
            drawDimensionLine(ctx, pt1x, pt1y, pt2x, pt2y, '137 cm', '#38BDF8', -12);

            const [pt3x, pt3y] = w2px(2.47, 12.25);
            const [pt4x, pt4y] = w2px(3.42, 12.25);
            drawDimensionLine(ctx, pt3x, pt3y, pt4x, pt4y, '95 cm (assentos)', '#38BDF8', -12);

            const [ch1x, ch1y] = w2px(2.47, 13.10);
            const [ch2x, ch2y] = w2px(2.90, 13.10);
            drawDimensionLine(ctx, ch1x, ch1y, ch2x, ch2y, '43 cm', '#34D399', 14);

            // Largura atual do Sofá Keen
            const [sf1x, sf1y] = w2px(4.85, sofaZMin);
            const [sf2x, sf2y] = w2px(4.85, sofaZMax);
            drawDimensionLine(ctx, sf1x, sf1y, sf2x, sf2y, `Sofá ${currentSofaWidth.toFixed(2).replace('.', ',')} m`, '#A78BFA', 0);

            // Comprimento total Móvel TV + Estante
            const [tv1x, tv1y] = w2px(-0.20, tvZMin);
            const [tv2x, tv2y] = w2px(-0.20, tvZMax);
            drawDimensionLine(ctx, tv1x, tv1y, tv2x, tv2y, `TV+Est: ${tvLenM}`, '#FBBF24', 0);

            const imgTopUrl = c2d.toDataURL('image/png');

            // --------------------------------------------------------
            // IMAGEM 2: EYE-LEVEL (1,65 m) — PONTO DE VISTA DA ENTRADA
            // --------------------------------------------------------
            const perspCam = new THREE.PerspectiveCamera(56, W / H, 0.1, 60);
            perspCam.position.set(5.45, 1.65, 7.95);
            perspCam.lookAt(2.05, 1.02, 11.45);
            perspCam.updateMatrixWorld();
            offRenderer.render(scene, perspCam);
            const imgEntranceUrl = offRenderer.domElement.toDataURL('image/png');

            // --------------------------------------------------------
            // IMAGEM 3: EYE-LEVEL (1,65 m) — CANTO INFERIOR DIREITO DA SALA
            // --------------------------------------------------------
            perspCam.position.set(4.32, 1.65, 14.08);
            perspCam.lookAt(1.75, 1.02, 10.45);
            perspCam.updateMatrixWorld();
            offRenderer.render(scene, perspCam);
            const imgCornerUrl = offRenderer.domElement.toDataURL('image/png');

            // Limpar luzes temporárias e restaurar estado original
            scene.remove(renderLightsGroup);
            scene.environment = prevEnv;
            scene.background = prevBg;
            envRT.dispose();
            offRenderer.dispose();

            const cfgSummary = `Sofá ${currentSofaWidth.toFixed(2).replace('.', ',')} m • Mesa ${tableLenCm} cm • ${currentBookcaseCols} ${currentBookcaseCols === 1 ? 'Coluna' : 'Colunas'} Estante • Candeeiro ${currentFloorLamp === 'arstid' ? 'ÅRSTID' : 'HEKTAR'}`;
            if (statusEl) statusEl.textContent = `Renders gerados com a configuração atual: ${cfgSummary}`;

            const renders = [
                {
                    title: '1. Vista de Topo com Distâncias (Cotas)',
                    desc: 'Planta renderizada com as distâncias reais entre paredes, aparador Ildara, mesa Nuveta, Petra, sofá e móvel de TV.',
                    url: imgTopUrl,
                    file: 'Sala_Topo_Distancias.png'
                },
                {
                    title: '2. Vista Eye-Level (1,65 m) — Entrada',
                    desc: 'Perspetiva realista ao entrar na sala, abrangendo consola Nireimi, zona de jantar, aparador Ildara e zona de estar.',
                    url: imgEntranceUrl,
                    file: 'Sala_EyeLevel_Entrada.png'
                },
                {
                    title: '3. Vista Eye-Level (1,65 m) — Canto Inferior Direito',
                    desc: 'Perspetiva a partir do canto Sudeste da sala, evidenciando o Sofá Keen, mesa Petra, cadeirões, TV 77S95H e estante.',
                    url: imgCornerUrl,
                    file: 'Sala_EyeLevel_Canto_Sudeste.png'
                }
            ];

            grid.innerHTML = '';
            renders.forEach(r => {
                const card = document.createElement('div');
                card.className = 'render-card';
                card.innerHTML = `
                    <img src="${r.url}" alt="${r.title}">
                    <div class="render-card-body">
                        <div class="render-card-title">${r.title}</div>
                        <div class="render-card-desc">${r.desc}</div>
                        <a class="btn active" href="${r.url}" download="${r.file}" style="text-decoration: none; margin-top: 4px;">📥 Descarregar PNG</a>
                    </div>
                `;
                grid.appendChild(card);
            });
        }

        animate();
    