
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
                            <img src="/Fotos/${item.file}" alt="${item.title}" loading="lazy">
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
                    <img src="/${doc.preview}" alt="${doc.title}" loading="lazy">
                </div>
                <p style="font-size: 0.8rem; color: #9CA3AF; line-height: 1.4;">${doc.desc}</p>
                <div class="doc-actions">
                    <a class="doc-btn" href="/${doc.pdf}" target="_blank">📄 Abrir PDF</a>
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

            // Base bege areia quente
            ctx.fillStyle = '#DDD6C9';
            ctx.fillRect(0, 0, 512, 512);

            // Grão fino e laçadas texturadas bouclé
            const yarnTones = ['#EAE4D9', '#D5CDBC', '#ECE6DC', '#CFC6B3', '#E3DCD0'];
            for (let i = 0; i < 14000; i++) {
                const x = Math.random() * 512;
                const y = Math.random() * 512;
                const rad = 0.7 + Math.random() * 1.8;
                ctx.fillStyle = yarnTones[Math.floor(Math.random() * yarnTones.length)];
                ctx.globalAlpha = 0.25 + Math.random() * 0.35;
                ctx.beginPath();
                ctx.arc(x, y, rad, 0, Math.PI * 2);
                ctx.fill();
            }
            ctx.globalAlpha = 1.0;

            // Linhas subtis de trama tecida
            ctx.strokeStyle = 'rgba(160, 150, 135, 0.12)';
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
            texture.repeat.set(6, 6);
            return texture;
        }

        const texAshWood = createRealisticAshWoodTexture('#534334');
        const texBeigeRug = createRealisticBeigeBoucleRugTexture();
        const matRugLiving = new THREE.MeshStandardMaterial({
            color: 0xDDD6C9,
            map: texBeigeRug,
            roughness: 0.96,
            metalness: 0.0
        });
        const matAshWood = new THREE.MeshStandardMaterial({ 
            map: texAshWood, 
            roughness: 0.44, 
            metalness: 0.02 
        });
                // Cadeira de Jantar AURA (Northdeco) - Estofo em Bege Claro / Lino Arena
        const matAuraFabric = new THREE.MeshStandardMaterial({ 
            color: 0xD6CFC2, // Tecido texturado Bege Areia / Lino Claro (#D6CFC2)
            roughness: 0.85, 
            metalness: 0.01 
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

        function createBox(x1, y1, z1, x2, y2, z2, material, castShadow = true) {
            const w = Math.abs(x2 - x1); const h = Math.abs(y2 - y1); const d = Math.abs(z2 - z1);
            const geo = new THREE.BoxGeometry(w, h, d);
            const mesh = new THREE.Mesh(geo, material);
            mesh.position.set((x1 + x2) / 2, (y1 + y2) / 2, (z1 + z2) / 2);
            mesh.castShadow = castShadow; mesh.receiveShadow = true;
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

        // Componentes Interativos da Televisão (65" vs 75")
        const tvGroup = new THREE.Group();
        const tv65Group = new THREE.Group();
        const tv75Group = new THREE.Group();
        const tvClickableObjects = [];
        let currentTvSize = 65;

        // Componentes Interativos da Mesa de Jantar Nuveta (220 cm vs 280 cm)
        const diningTableMasterGroup = new THREE.Group();
        const tableWestHalfGroup = new THREE.Group();
        const tableEastHalfGroup = new THREE.Group();
        const tableCenterLeafGroup = new THREE.Group();
        const tableClickableObjects = [];
        let isTableExtended = false; // Inicia na posição recolhida (220 cm) conforme solicitado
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

            function addChairPart(mesh) {
                mesh.userData = { type: 'chair', chairGroup: chairGroup };
                chairGroup.add(mesh);
                chairClickableObjects.push(mesh);
                return mesh;
            }

            // Pernas em metal com efeito nogueira (4 pernas)
            // Dianteiras (altura 41 cm)
            addChairPart(createBox(-0.21, 0.0, 0.16, -0.17, 0.41, 0.20, matAuraLegs));
            addChairPart(createBox(0.17, 0.0, 0.16, 0.21, 0.41, 0.20, matAuraLegs));
            // Traseiras (sobem do chão até à base do encosto: 65 cm)
            addChairPart(createBox(-0.19, 0.0, -0.19, -0.15, 0.65, -0.15, matAuraLegs));
            addChairPart(createBox(0.15, 0.0, -0.19, 0.19, 0.65, -0.15, matAuraLegs));
            // Estrutura de travessa sob o assento
            addChairPart(createBox(-0.18, 0.38, -0.16, 0.18, 0.41, 0.17, matAuraLegs));

            // Assento redondo almofadado em tecido verde (altura do assento = 46 cm)
            const seatGeo = new THREE.CylinderGeometry(0.24, 0.24, 0.06, 24);
            seatGeo.scale(1.0, 1.0, 0.95);
            const seatMesh = new THREE.Mesh(seatGeo, matAuraFabric);
            seatMesh.position.set(0, 0.43, 0.01);
            seatMesh.castShadow = true;
            seatMesh.receiveShadow = true;
            addChairPart(seatMesh);

            // Encosto curvo envolvente característico da cadeira Aura (altura 77 cm)
            // Centro acolchoado
            addChairPart(createBox(-0.19, 0.62, -0.19, 0.19, 0.77, -0.12, matAuraFabric));
            // Abas curvas laterais envolventes
            addChairPart(createBox(-0.24, 0.62, -0.16, -0.18, 0.77, -0.07, matAuraFabric));
            addChairPart(createBox(0.18, 0.62, -0.16, 0.24, 0.77, -0.07, matAuraFabric));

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
            // Passagem do Corredor para o Hall de Entrada (vão livre de 90 cm entre a parede esquerda e a parede Este)
            fixedArchitectureGroup.add(createFloorPlane(6.32, 7.07, 7.22, 7.20, matFloorWood, 0.001));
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

            // CORREDOR DOS QUARTOS & PORTAL DE TRANSIÇÃO (AS DUAS PEQUENAS PAREDES DO LADO ESQUERDO CONFORME PLANTA):
            // Alinhamento estrito com a planta: a parede direita segue o eixo horizontal da parede mais à direita da cozinha (X=7.22m) 100% contínua e sem dentes.
            // As duas pequenas paredes situam-se rigorosamente no LADO ESQUERDO (Poente), enquadrando o vão de 90 cm da porta:
            // 1. Pequena parede 1 Poente (troço horizontal que prolonga a parede da IS02 de X=5.29 até X=6.32m, Z=7.07 a 7.20m):
            fixedArchitectureGroup.add(createBox(5.29, 0.0, 7.07, 6.32, WALL_H, 7.20, matWallInterior));
            // 2. Pequena parede 2 Poente (retorno vertical a Norte que enquadra o vão da porta: X=6.20 a 6.32m, Z=6.69 a 7.07m):
            fixedArchitectureGroup.add(createBox(6.20, 0.0, 6.69, 6.32, WALL_H, 7.07, matWallInterior));
            // 3. Verga superior do vão livre de passagem (largura 90 cm: de X=6.32m à parede Este X=7.22m):
            fixedArchitectureGroup.add(createBox(6.32, DOOR_H, 7.07, 7.22, WALL_H, 7.20, matWallInterior));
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
            // A. MÓVEL DE TV EM FOLHA DE FREIXO ESCURO (COR E TEXTURA DA MESA NUVETA) E TELEVISÃO 65"
            // Afastado da janela da varanda (Z recuado 25 cm para Norte: Z=10.95 a 13.55m, altura 42 cm)
            looseFurnitureGroup.add(createBox(0.04, 0.0, 10.95, 0.45, 0.42, 13.55, matAshWood));
            looseFurnitureGroup.add(createBox(0.03, 0.42, 10.93, 0.46, 0.45, 13.57, matAshWood)); // tampo fino em freixo

            // Sistema de Televisão OLED Alternável (65 Polegadas vs 75 Polegadas)
            // Barra de som universal no móvel de TV
            looseFurnitureGroup.add(createBox(0.12, 0.47, 11.80, 0.22, 0.54, 12.70, matFrames));
            looseFurnitureGroup.add(tvGroup);
            tvGroup.add(tv65Group);
            tvGroup.add(tv75Group);

            function addTvPart(group, mesh) {
                mesh.userData = { type: 'tv' };
                group.add(mesh);
                tvClickableObjects.push(mesh);
                return mesh;
            }

            // Opção 1: Televisão OLED 65" (144 cm x 81 cm, Diagonal 165 cm, centro Z=12.25)
            addTvPart(tv65Group, createBox(0.08, 0.72, 11.52, 0.12, 1.55, 12.98, matFrames)); // Moldura e traseira 65"
            addTvPart(tv65Group, createBox(0.12, 0.73, 11.53, 0.125, 1.54, 12.97, matOledScreen)); // Ecrã OLED 65"
            addTvPart(tv65Group, createBox(0.05, 0.42, 12.15, 0.12, 0.72, 12.35, matFrames)); // Suporte/coluna 65"

            // Opção 2: Televisão OLED 75" (166 cm x 93.5 cm, Diagonal 190.5 cm, centro Z=12.25)
            addTvPart(tv75Group, createBox(0.08, 0.69, 11.41, 0.12, 1.645, 13.09, matFrames)); // Moldura e traseira 75"
            addTvPart(tv75Group, createBox(0.12, 0.70, 11.42, 0.125, 1.635, 13.08, matOledScreen)); // Ecrã OLED 75"
            addTvPart(tv75Group, createBox(0.05, 0.42, 12.15, 0.12, 0.70, 12.35, matFrames)); // Suporte/coluna 75"

            tv65Group.visible = true;
            tv75Group.visible = false;

            // TAPETE BEGE DA ZONA DE ESTAR (Grande Formato 3.00 x 3.10 m em Lã/Bouclé Texturado)
            // Posicionado entre o móvel de TV e os sofás Keen/Craig, ancorando a zona de estar
            looseFurnitureGroup.add(createBox(0.80, 0.002, 10.60, 3.80, 0.014, 13.70, matRugLiving));

            // B. SISTEMA DE SOFÁS ALTERNÁVEIS (KEEN EM L vs CRAIG EM U) - AFASTADOS DA JANELA DA VARANDA
            looseFurnitureGroup.add(sofaKeenGroup);
            looseFurnitureGroup.add(sofaCraigGroup);

            // ========================================================
            // OPÇÃO 1: SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN (273 x 160 x 98 cm)
            // Com animação interativa do Baú de Arrumação e Extensão da Cama
            // ========================================================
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

            // Pés estruturais do sofá Keen
            sofaKeenGroup.add(createBox(3.62, 0.0, 10.97, 3.72, 0.03, 11.07, matSofaFeet));
            sofaKeenGroup.add(createBox(3.10, 0.0, 11.12, 3.20, 0.03, 11.22, matSofaFeet));
            sofaKeenGroup.add(createBox(3.10, 0.0, 11.88, 3.20, 0.03, 11.98, matSofaFeet));
            sofaKeenGroup.add(createBox(3.62, 0.0, 13.56, 3.72, 0.03, 13.66, matSofaFeet));
            sofaKeenGroup.add(createBox(4.55, 0.0, 10.97, 4.65, 0.03, 11.07, matSofaFeet));
            sofaKeenGroup.add(createBox(4.55, 0.0, 13.56, 4.65, 0.03, 13.66, matSofaFeet));

            // Apoios de Braço Keen (Norte=Chaise, Sul=Cama)
            sofaKeenGroup.add(regKeenChaise(createBox(3.60, 0.03, 10.95, 4.68, 0.60, 11.10, matSofaGreen)));
            sofaKeenGroup.add(regKeenBed(createBox(3.60, 0.03, 13.53, 4.68, 0.60, 13.68, matSofaGreen)));

            // Encosto principal traseiro encostado à parede Este
            sofaKeenGroup.add(regKeenChaise(createBox(4.44, 0.03, 11.10, 4.68, 0.70, 12.00, matSofaGreen)));
            sofaKeenGroup.add(regKeenBed(createBox(4.44, 0.03, 12.00, 4.68, 0.70, 13.53, matSofaGreen)));

            // Módulo Chaise-longue Keen: Base Oca com Baú de Arrumação (Z=11.10 a 12.00m)
            sofaKeenGroup.add(regKeenChaise(createBox(3.08, 0.03, 11.10, 4.44, 0.06, 12.00, matSofaGreen))); // fundo interior
            sofaKeenGroup.add(regKeenChaise(createBox(3.08, 0.06, 11.10, 3.12, 0.36, 12.00, matSofaGreen))); // lateral frente
            sofaKeenGroup.add(regKeenChaise(createBox(4.40, 0.06, 11.10, 4.44, 0.36, 12.00, matSofaGreen))); // lateral trás
            sofaKeenGroup.add(regKeenChaise(createBox(3.12, 0.06, 11.10, 4.40, 0.36, 11.14, matSofaGreen))); // lateral norte
            sofaKeenGroup.add(regKeenChaise(createBox(3.12, 0.06, 11.96, 4.40, 0.36, 12.00, matSofaGreen))); // lateral sul
            // Arrumação interior no baú: edredão dobrado e almofadas
            sofaKeenGroup.add(regKeenChaise(createBox(3.18, 0.06, 11.18, 4.34, 0.26, 11.92, matBedLinen)));
            sofaKeenGroup.add(regKeenChaise(createBox(3.28, 0.26, 11.24, 3.88, 0.33, 11.86, matBedLinen)));

            // Tampa rebatível da Chaise-longue Keen (Pivot no eixo posterior X=4.42, Y=0.36, Z=11.55)
            sofaKeenChaiseLid.position.set(4.42, 0.36, 11.55);
            sofaKeenChaiseLid.userData = { type: 'sofa-chaise', isOpen: false, targetRotZ: 0.0 };
            sofaKeenGroup.add(sofaKeenChaiseLid);

            // Almofadas da tampa rebatível da chaise (coordenadas locais relativas ao pivot)
            const keenChaiseCushion = createBox(-1.34, 0.0, -0.45, 0.02, 0.11, 0.45, matSofaGreen);
            keenChaiseCushion.userData = { type: 'sofa-chaise' };
            sofaKeenChaiseLid.add(keenChaiseCushion);
            sofaClickableObjects.push(keenChaiseCushion);

            const keenChaiseTab = createBox(-1.36, 0.02, -0.05, -1.34, 0.05, 0.05, matSofaFeet);
            keenChaiseTab.userData = { type: 'sofa-chaise' };
            sofaKeenChaiseLid.add(keenChaiseTab);
            sofaClickableObjects.push(keenChaiseTab);

            const keenChaiseLumbar = createBox(-0.24, 0.11, -0.43, 0.02, 0.41, 0.43, matSofaCushion);
            keenChaiseLumbar.userData = { type: 'sofa-chaise' };
            sofaKeenChaiseLid.add(keenChaiseLumbar);
            sofaClickableObjects.push(keenChaiseLumbar);

            sofaKeenGroup.add(regKeenChaise(createBox(4.40, 0.68, 11.11, 4.67, 0.98, 11.99, matSofaCushion))); // encosto fixo topo

            // Base estrutural fixa sob os 2 assentos normais Keen
            sofaKeenGroup.add(regKeenBed(createBox(3.64, 0.03, 12.00, 4.44, 0.34, 13.53, matSofaGreen)));
            // Colchão de extensão de cama suplementar fixo (revelado quando os assentos deslizam para a frente)
            sofaKeenGroup.add(regKeenBed(createBox(3.64, 0.22, 12.02, 4.40, 0.46, 13.51, matSofaGreen)));
            // Almofadas de encosto fixas
            sofaKeenGroup.add(regKeenBed(createBox(4.18, 0.47, 12.02, 4.44, 0.77, 12.74, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.40, 0.68, 12.01, 4.67, 0.98, 12.75, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.18, 0.47, 12.78, 4.44, 0.77, 13.51, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.40, 0.68, 12.77, 4.67, 0.98, 13.52, matSofaCushion)));

            // Assentos deslizantes Keen (Extensão da Cama para a frente em -X ao clicar)
            sofaKeenSlidingSeats.position.set(0, 0, 0);
            sofaKeenSlidingSeats.userData = { type: 'sofa-bed', isOpen: false, targetX: 0.0 };
            sofaKeenGroup.add(sofaKeenSlidingSeats);

            function addKeenSlidingMesh(m) {
                m.userData = { type: 'sofa-bed' };
                sofaKeenSlidingSeats.add(m);
                sofaClickableObjects.push(m);
                return m;
            }
            // Gavetão e almofadas deslizantes dos assentos
            addKeenSlidingMesh(createBox(3.58, 0.04, 12.02, 4.42, 0.36, 13.51, matSofaGreen));
            addKeenSlidingMesh(createBox(3.60, 0.36, 12.00, 4.44, 0.47, 12.76, matSofaGreen)); // assento central
            addKeenSlidingMesh(createBox(3.60, 0.36, 12.76, 4.44, 0.47, 13.53, matSofaGreen)); // assento sul
            addKeenSlidingMesh(createBox(3.55, 0.20, 12.65, 3.58, 0.24, 12.85, matSofaFeet)); // fita de puxar


            // ========================================================
            // OPÇÃO 2: SOFÁ EM U 4 LUGARES CRAIG COM PUFE E CAMA (333 x 209 x 93 cm)
            // Com animação interativa do Baú de Arrumação e Extensão da Cama
            // ========================================================
            function regCraigChaise(m) {
                m.userData = { type: 'sofa-chaise' };
                sofaClickableObjects.push(m);
                return m;
            }
            function regCraigBed(m) {
                m.userData = { type: 'sofa-bed' };
                sofaClickableObjects.push(m);
                return m;
            }

            sofaCraigGroup.add(createBox(2.62, 0.0, 10.40, 2.70, 0.12, 10.48, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(2.62, 0.0, 11.27, 2.70, 0.12, 11.35, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.80, 0.0, 11.95, 3.88, 0.12, 12.03, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 12.75, 3.18, 0.12, 12.83, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(3.10, 0.0, 13.60, 3.18, 0.12, 13.68, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 10.40, 4.63, 0.12, 10.48, matSofaCraigLegs));
            sofaCraigGroup.add(createBox(4.55, 0.0, 13.60, 4.63, 0.12, 13.68, matSofaCraigLegs));

            // Apoio de Braço Norte e Sul
            sofaCraigGroup.add(regCraigChaise(createBox(3.79, 0.12, 10.37, 4.68, 0.66, 10.52, matSofaCraig)));
            sofaCraigGroup.add(regCraigBed(createBox(3.79, 0.12, 13.55, 4.68, 0.66, 13.70, matSofaCraig)));
            sofaCraigGroup.add(regCraigBed(createBox(4.46, 0.12, 10.52, 4.68, 0.68, 13.55, matSofaCraig)));

            // A. LADO NORTE: CHAISE LONGUE CRAIG COM BAÚ DE ARRUMAÇÃO
            sofaCraigGroup.add(regCraigChaise(createBox(2.59, 0.12, 10.52, 4.46, 0.15, 11.37, matSofaCraig))); // fundo do baú
            sofaCraigGroup.add(regCraigChaise(createBox(2.59, 0.15, 10.52, 2.63, 0.38, 11.37, matSofaCraig))); // frente
            sofaCraigGroup.add(regCraigChaise(createBox(4.42, 0.15, 10.52, 4.46, 0.38, 11.37, matSofaCraig))); // trás
            sofaCraigGroup.add(regCraigChaise(createBox(2.63, 0.15, 10.52, 4.42, 0.38, 10.56, matSofaCraig))); // norte
            sofaCraigGroup.add(regCraigChaise(createBox(2.63, 0.15, 11.33, 4.42, 0.38, 11.37, matSofaCraig))); // sul
            // Lençóis e almofadas no baú Craig
            sofaCraigGroup.add(regCraigChaise(createBox(2.68, 0.15, 10.60, 4.34, 0.32, 11.30, matBedLinen)));

            // Tampa móvel da Chaise-longue Craig (Pivot em X=4.44, Y=0.38, Z=10.95)
            sofaCraigChaiseLid.position.set(4.44, 0.38, 10.95);
            sofaCraigChaiseLid.userData = { type: 'sofa-chaise', isOpen: false, targetRotZ: 0.0 };
            sofaCraigGroup.add(sofaCraigChaiseLid);

            const craigChaiseCushion = createBox(2.59 - 4.44, 0.0, 10.52 - 10.95, 4.46 - 4.44, 0.505 - 0.38, 11.37 - 10.95, matSofaCraig);
            craigChaiseCushion.userData = { type: 'sofa-chaise' };
            sofaCraigChaiseLid.add(craigChaiseCushion);
            sofaClickableObjects.push(craigChaiseCushion);

            const craigChaiseBack = createBox(4.20 - 4.44, 0.505 - 0.38, 10.54 - 10.95, 4.46 - 4.44, 0.93 - 0.38, 11.35 - 10.95, matSofaCraigCushion);
            craigChaiseBack.userData = { type: 'sofa-chaise' };
            sofaCraigChaiseLid.add(craigChaiseBack);
            sofaClickableObjects.push(craigChaiseBack);

            // B. MÓDULO CENTRAL: 2 LUGARES RETOS CRAIG COM CAMA DESLIZANTE
            sofaCraigGroup.add(regCraigBed(createBox(3.83, 0.12, 11.37, 4.46, 0.36, 12.70, matSofaCraig))); // base fixa
            sofaCraigGroup.add(regCraigBed(createBox(3.81, 0.22, 11.41, 4.42, 0.49, 12.66, matSofaCraig))); // extensão cama fixa
            sofaCraigGroup.add(regCraigBed(createBox(4.20, 0.505, 11.39, 4.46, 0.93, 12.02, matSofaCraigCushion)));
            sofaCraigGroup.add(regCraigBed(createBox(4.20, 0.505, 12.04, 4.46, 0.93, 12.68, matSofaCraigCushion)));

            // Assento central deslizante (Modo Cama)
            sofaCraigSlidingSeats.position.set(0, 0, 0);
            sofaCraigSlidingSeats.userData = { type: 'sofa-bed', isOpen: false, targetX: 0.0 };
            sofaCraigGroup.add(sofaCraigSlidingSeats);

            const craigBedFront = createBox(3.77, 0.12, 11.39, 3.83, 0.38, 12.68, matSofaCraig);
            craigBedFront.userData = { type: 'sofa-bed' };
            sofaCraigSlidingSeats.add(craigBedFront);
            sofaClickableObjects.push(craigBedFront);

            const craigBedCushion = createBox(3.79, 0.38, 11.37, 4.46, 0.505, 12.70, matSofaCraig);
            craigBedCushion.userData = { type: 'sofa-bed' };
            sofaCraigSlidingSeats.add(craigBedCushion);
            sofaClickableObjects.push(craigBedCushion);

            // C. LADO SUL: PUFE / CHAISE INTEGRADA
            sofaCraigGroup.add(regCraigBed(createBox(3.08, 0.12, 12.70, 4.46, 0.38, 13.55, matSofaCraig)));
            sofaCraigGroup.add(regCraigBed(createBox(3.08, 0.38, 12.70, 4.46, 0.505, 13.55, matSofaCraig)));
            sofaCraigGroup.add(regCraigBed(createBox(4.20, 0.505, 12.72, 4.46, 0.93, 13.53, matSofaCraigCushion)));

            // Inicialmente o Craig fica oculto (Keen é o padrão ativo)
            sofaCraigGroup.visible = false;

            // C. MESA DE JANTAR OVAL EXTENSÍVEL NUVETA (SKLUM) INTERATIVA (220 cm vs 280 cm)
            // Em MDF e Folheado de Freixo Escuro (#534334)
            // Dimensão 1 (Recolhida): 220 x 110 x 76 cm (Inicia nesta posição)
            // Dimensão 2 (Estendida): 280 x 110 x 76 cm (+60 cm por abertura da folha central)
            diningTableMasterGroup.position.set(2.50, 0, 8.75);
            looseFurnitureGroup.add(diningTableMasterGroup);

            function addTablePart(group, mesh) {
                mesh.userData = { type: 'dining-table' };
                group.add(mesh);
                tableClickableObjects.push(mesh);
                return mesh;
            }

            // 1. Pedestais / Pés Esculturais Curvos Nuveta em Freixo Escuro (2 pedestais maciços curvos)
            // Pedestal Oeste (world X=1.85m, Z=8.75m, local x=-0.65m)
            const legGeo1 = new THREE.CylinderGeometry(0.18, 0.22, 0.73, 32);
            legGeo1.scale(0.70, 1.0, 1.35); // largo em Z (profundidade), estreito em X (comprimento)
            const legMesh1 = new THREE.Mesh(legGeo1, matAshWood);
            legMesh1.position.set(-0.65, 0.365, 0);
            legMesh1.castShadow = true;
            legMesh1.receiveShadow = true;
            addTablePart(diningTableMasterGroup, legMesh1);

            // Pedestal Este (world X=3.15m, Z=8.75m, local x=+0.65m)
            const legGeo2 = new THREE.CylinderGeometry(0.18, 0.22, 0.73, 32);
            legGeo2.scale(0.70, 1.0, 1.35);
            const legMesh2 = new THREE.Mesh(legGeo2, matAshWood);
            legMesh2.position.set(0.65, 0.365, 0);
            legMesh2.castShadow = true;
            legMesh2.receiveShadow = true;
            addTablePart(diningTableMasterGroup, legMesh2);

            // Calha estrutural sob o tampo
            addTablePart(diningTableMasterGroup, createBox(-0.85, 0.69, -0.15, 0.85, 0.73, 0.15, matAshWood));

            // 2. Tampos Móveis com Extrusão Orgânica Bevel
            const rTable = 0.55;
            const halfStraightRetracted = 0.55; // 220 cm total: 110 cm reto (half=0.55) + 2x0.55 arcos
            const extrudeSettingsTable = {
                depth: 0.03,
                bevelEnabled: true,
                bevelSegments: 4,
                steps: 1,
                bevelSize: 0.010,
                bevelThickness: 0.008
            };

            // Metade Oeste do Tampo (Semi-oval com topo curvo a Oeste)
            const westShape = new THREE.Shape();
            westShape.moveTo(0, rTable);
            westShape.lineTo(-halfStraightRetracted, rTable);
            westShape.absarc(-halfStraightRetracted, 0, rTable, Math.PI / 2, 3 * Math.PI / 2, false);
            westShape.lineTo(0, -rTable);
            westShape.lineTo(0, rTable);
            const geoWest = new THREE.ExtrudeGeometry(westShape, extrudeSettingsTable);
            geoWest.rotateX(Math.PI / 2);
            const meshWest = new THREE.Mesh(geoWest, matAshWood);
            meshWest.position.set(0, 0.73 + 0.03, 0);
            meshWest.castShadow = true;
            meshWest.receiveShadow = true;
            addTablePart(tableWestHalfGroup, meshWest);
            diningTableMasterGroup.add(tableWestHalfGroup);

            // Metade Este do Tampo (Semi-oval com topo curvo a Este)
            const eastShape = new THREE.Shape();
            eastShape.moveTo(0, -rTable);
            eastShape.lineTo(halfStraightRetracted, -rTable);
            eastShape.absarc(halfStraightRetracted, 0, rTable, -Math.PI / 2, Math.PI / 2, false);
            eastShape.lineTo(0, rTable);
            eastShape.lineTo(0, -rTable);
            const geoEast = new THREE.ExtrudeGeometry(eastShape, extrudeSettingsTable);
            geoEast.rotateX(Math.PI / 2);
            const meshEast = new THREE.Mesh(geoEast, matAshWood);
            meshEast.position.set(0, 0.73 + 0.03, 0);
            meshEast.castShadow = true;
            meshEast.receiveShadow = true;
            addTablePart(tableEastHalfGroup, meshEast);
            diningTableMasterGroup.add(tableEastHalfGroup);

            // Folha de Extensão Central (Comprimento 60 cm de X=-0.30 a +0.30, Profundidade 110 cm de Z=-0.55 a +0.55)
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
            diningTableMasterGroup.add(tableCenterLeafGroup);

            // Configuração Inicial da Mesa: Recolhida (220 cm)
            tableWestHalfGroup.position.set(0, 0, 0);
            tableEastHalfGroup.position.set(0, 0, 0);
            tableCenterLeafGroup.position.set(0, 0, 0);
            tableCenterLeafGroup.scale.set(0.001, 1, 1);
            tableCenterLeafGroup.visible = false;

            // 3. 6 CADEIRAS DE JANTAR AURA (NORTHDECO - NOGAL / VERDE) INTERATIVAS
            // Começam na configuração recolhida: 2 nos topos curvos (Oeste e Este) e 4 nas laterais (2 a Norte, 2 a Sul)
            // Quando estendida: 3 de cada lado (3 a Norte, 3 a Sul)
            const chairsConfig = [
                // Cadeira 0: Topo Curvo Oeste (quando recolhida) -> Lado Norte-Oeste (quando estendida)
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
                },
                // Cadeira 1: Norte-Oeste (recolhida) -> Norte-Centro (estendida)
                {
                    retracted: {
                        tucked: { x: 2.10, z: 8.16 },
                        pulled: { x: 2.10, z: 7.74 },
                        rotY: 0
                    },
                    extended: {
                        tucked: { x: 2.50, z: 8.16 },
                        pulled: { x: 2.50, z: 7.74 },
                        rotY: 0
                    }
                },
                // Cadeira 2: Norte-Este (recolhida) -> Norte-Este (estendida)
                {
                    retracted: {
                        tucked: { x: 2.90, z: 8.16 },
                        pulled: { x: 2.90, z: 7.74 },
                        rotY: 0
                    },
                    extended: {
                        tucked: { x: 3.50, z: 8.16 },
                        pulled: { x: 3.50, z: 7.74 },
                        rotY: 0
                    }
                },
                // Cadeira 3: Sul-Oeste (recolhida) -> Sul-Oeste (estendida)
                {
                    retracted: {
                        tucked: { x: 2.10, z: 9.34 },
                        pulled: { x: 2.10, z: 9.76 },
                        rotY: Math.PI // virada para Norte
                    },
                    extended: {
                        tucked: { x: 1.50, z: 9.34 },
                        pulled: { x: 1.50, z: 9.76 },
                        rotY: Math.PI
                    }
                },
                // Cadeira 4: Sul-Este (recolhida) -> Sul-Centro (estendida)
                {
                    retracted: {
                        tucked: { x: 2.90, z: 9.34 },
                        pulled: { x: 2.90, z: 9.76 },
                        rotY: Math.PI
                    },
                    extended: {
                        tucked: { x: 2.50, z: 9.34 },
                        pulled: { x: 2.50, z: 9.76 },
                        rotY: Math.PI
                    }
                },
                // Cadeira 5: Topo Curvo Este (quando recolhida) -> Lado Sul-Este (quando estendida)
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
                }
            ];

            chairsConfig.forEach((cfg, idx) => {
                looseFurnitureGroup.add(createAuraChair(idx, cfg.retracted, cfg.extended));
            });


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
        let badgesVisible = true;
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

        function animateCamera(camPos, targetPos) {
            targetCamPos = new THREE.Vector3(camPos.x, camPos.y, camPos.z);
            targetControlsTarget = new THREE.Vector3(targetPos.x, targetPos.y, targetPos.z);
            animProgress = 0.0;
        }

        function setCameraView(type) {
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

        function toggleBadges() {
            badgesVisible = !badgesVisible;
            labelsContainer.style.display = badgesVisible ? 'block' : 'none';
            document.getElementById('btn-badges-toggle').classList.toggle('active', badgesVisible);
        }

        // Alternar entre o Sofá KEEN e o Sofá CRAIG
        let activeSofaModel = 'keen';
        let currentSofaModel = 'keen';
        function switchSofaModel(model) {
            activeSofaModel = model;
            currentSofaModel = model;
            const isKeen = model === 'keen';
            const btnKeen = document.getElementById('btn-sofa-keen');
            const btnCraig = document.getElementById('btn-sofa-craig');
            if (btnKeen) btnKeen.classList.toggle('active', isKeen);
            if (btnCraig) btnCraig.classList.toggle('active', !isKeen);
            
            if (sofaKeenGroup) sofaKeenGroup.visible = isKeen;
            if (sofaCraigGroup) sofaCraigGroup.visible = !isKeen;

            updateSofaUIButtons();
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

        function setTvSize(size) {
            currentTvSize = size;
            const is65 = (size === 65);
            if (tv65Group) tv65Group.visible = is65;
            if (tv75Group) tv75Group.visible = !is65;
            const btn65 = document.getElementById('btn-tv-65');
            const btn75 = document.getElementById('btn-tv-75');
            if (btn65) btn65.classList.toggle('active', is65);
            if (btn75) btn75.classList.toggle('active', !is65);
            showFridgeToast(`📺 Televisão OLED: Tamanho alterado para ${size}" (${size === 65 ? '165 cm' : '190 cm'})`);
        }

        function toggleOven() {
            isOvenOpen = !isOvenOpen;
            showFridgeToast(isOvenOpen ? '🔥 Forno Multifunções Embutido: Porta Aberta (Luz Halogéneo ON)' : '🔥 Forno Multifunções: Porta Fechada');
        }

        function setTableExtension(extended) {
            isTableExtended = extended;
            targetTableExtension = isTableExtended ? 1.0 : 0.0;

            showFridgeToast(isTableExtended 
                ? '🍽️ Mesa de Jantar Nuveta: Estendida para 280 cm (3 cadeiras de cada lado)' 
                : '🍽️ Mesa de Jantar Nuveta: Recolhida para 220 cm (2 cadeiras nos topos curvos)');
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
            const isKeen = (activeSofaModel === 'keen');
            if (isKeen && sofaKeenChaiseLid) {
                sofaKeenChaiseLid.userData.isOpen = !sofaKeenChaiseLid.userData.isOpen;
                sofaKeenChaiseLid.userData.targetRotZ = sofaKeenChaiseLid.userData.isOpen ? -0.68 : 0.0;
                showFridgeToast(sofaKeenChaiseLid.userData.isOpen ? '📦 Baú da Chaise-longue Keen Aberto (Arrumação)' : '📦 Baú da Chaise-longue Keen Fechado');
            } else if (!isKeen && sofaCraigChaiseLid) {
                sofaCraigChaiseLid.userData.isOpen = !sofaCraigChaiseLid.userData.isOpen;
                sofaCraigChaiseLid.userData.targetRotZ = sofaCraigChaiseLid.userData.isOpen ? -0.68 : 0.0;
                showFridgeToast(sofaCraigChaiseLid.userData.isOpen ? '📦 Baú da Chaise-longue Craig Aberto (Arrumação)' : '📦 Baú da Chaise-longue Craig Fechado');
            }
            updateSofaUIButtons();
        }

        function toggleSofaBed() {
            const isKeen = (activeSofaModel === 'keen');
            if (isKeen && sofaKeenSlidingSeats) {
                sofaKeenSlidingSeats.userData.isOpen = !sofaKeenSlidingSeats.userData.isOpen;
                sofaKeenSlidingSeats.userData.targetX = sofaKeenSlidingSeats.userData.isOpen ? -0.52 : 0.0;
                showFridgeToast(sofaKeenSlidingSeats.userData.isOpen ? '🛏️ Cama do Sofá Keen Estendida (Modo Cama)' : '🛏️ Sofá Keen Recolhido');
            } else if (!isKeen && sofaCraigSlidingSeats) {
                sofaCraigSlidingSeats.userData.isOpen = !sofaCraigSlidingSeats.userData.isOpen;
                sofaCraigSlidingSeats.userData.targetX = sofaCraigSlidingSeats.userData.isOpen ? -0.55 : 0.0;
                showFridgeToast(sofaCraigSlidingSeats.userData.isOpen ? '🛏️ Cama do Sofá Craig Estendida (Modo Cama)' : '🛏️ Sofá Craig Recolhido');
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
                    ...tableClickableObjects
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
                    } else if (uType === 'dining-table') {
                        toggleTableExtension();
                    } else if (uType === 'sofa-chaise') {
                        toggleSofaChaise();
                    } else if (uType === 'sofa-bed') {
                        toggleSofaBed();
                    } else if (uType === 'oven') {
                        toggleOven();
                    } else if (uType === 'tv') {
                        setTvSize(currentTvSize === 65 ? 75 : 65);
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
                    ...tableClickableObjects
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

            if (tableWestHalfGroup) {
                tableWestHalfGroup.position.x = -0.30 * tableExtensionProgress;
            }
            if (tableEastHalfGroup) {
                tableEastHalfGroup.position.x = 0.30 * tableExtensionProgress;
            }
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

            // Animação suave (lerp) do baú da chaise-longue e cama do sofá Craig
            if (sofaCraigChaiseLid) {
                sofaCraigChaiseLid.rotation.z = THREE.MathUtils.lerp(sofaCraigChaiseLid.rotation.z, sofaCraigChaiseLid.userData.targetRotZ || 0, 0.10);
            }
            if (sofaCraigSlidingSeats) {
                sofaCraigSlidingSeats.position.x = THREE.MathUtils.lerp(sofaCraigSlidingSeats.position.x, sofaCraigSlidingSeats.userData.targetX || 0, 0.10);
            }
            if (animProgress < 1.0) {
                animProgress += 0.035;
                camera.position.lerp(targetCamPos, 0.1);
                controls.target.lerp(targetControlsTarget, 0.1);
            }
            controls.update();
            updateLabels();
            renderer.render(scene, camera);
        }

        animate();
    