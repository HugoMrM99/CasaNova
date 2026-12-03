import os

def update_files():
    for filename in ['index.html', 'Visualizador_3D_Casa.html']:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()

        # Find the block for the rug and sofa Keen
        start_marker = '            // TAPETE BEGE TAUPE DA ZONA DE ESTAR (Grande Formato 3.40 x 3.70 m em Lã/Bouclé com Padrão Geométrico)'
        end_marker = '            addKeenSlidingMesh(createBox(3.55, 0.20, 12.70, 3.58, 0.24, 12.80, matSofaFeet)); // fita de puxar'

        assert start_marker in content, f"start_marker not found in {filename}"
        assert end_marker in content, f"end_marker not found in {filename}"

        start_idx = content.find(start_marker)
        end_idx = content.find(end_marker) + len(end_marker)

        new_block = '''            // TAPETE BEGE TAUPE DA ZONA DE ESTAR (Grande Formato 3.40 x 3.70 m em Lã/Bouclé com Padrão Geométrico)
            // Rigorosamente centrado entre a Parede Poente (X=0.00 m) e a Parede Nascente (X=4.70 m) da Sala:
            // Centro exato em X=2.35 m -> X=0.65 m a X=4.05 m (margem idêntica de 65 cm para ambas as paredes!)
            // Centrado também em Z com o Sofá Keen de 3,00 m (Z=10.75 a 13.75 m): Z=10.40 a 14.10 m (margem de 35 cm a Norte e Sul)
            looseFurnitureGroup.add(createBox(0.65, 0.002, 10.40, 4.05, 0.016, 14.10, matRugLiving));

            // B. MÓVEL CONSOLA / APARADOR DE APOIO ATRÁS DO SOFÁ (18 CM DE LARGURA, 3,00 M DE COMPRIMENTO: Z=10.75 a 13.75 m)
            // Em freixo escuro (#534334) a condizer com o móvel de TV e a mesa Nuveta, encostado à parede Este (X=4.52 a 4.70 m)
            const sofaConsoleTableGroup = new THREE.Group();
            looseFurnitureGroup.add(sofaConsoleTableGroup);

            // Tampo superior da consola (altura alinhada com o encosto do sofá a Y=0.70 m)
            sofaConsoleTableGroup.add(createBox(4.51, 0.675, 10.74, 4.70, 0.705, 13.76, matAshWood));
            // Prateleira inferior de apoio para arrumação/livros
            sofaConsoleTableGroup.add(createBox(4.53, 0.18, 10.82, 4.69, 0.205, 13.68, matAshWood));
            // Painéis laterais e pernas estruturais de suporte
            sofaConsoleTableGroup.add(createBox(4.52, 0.0, 10.75, 4.69, 0.675, 10.78, matAshWood)); // topo Norte
            sofaConsoleTableGroup.add(createBox(4.52, 0.0, 13.72, 4.69, 0.675, 13.75, matAshWood)); // topo Sul
            sofaConsoleTableGroup.add(createBox(4.53, 0.0, 11.73, 4.69, 0.675, 11.76, matAshWood)); // pilar intermédio 1
            sofaConsoleTableGroup.add(createBox(4.53, 0.0, 12.74, 4.69, 0.675, 12.77, matAshWood)); // pilar intermédio 2
            // Rodapé posterior encostado à parede
            sofaConsoleTableGroup.add(createBox(4.68, 0.0, 10.75, 4.70, 0.675, 13.75, matAshWood));

            // Elementos Decorativos de Design sobre a consola:
            // 1. Candeeiro de mesa nórdico com cúpula cilíndrica e haste metálica
            sofaConsoleTableGroup.add(createBox(4.57, 0.705, 10.96, 4.65, 0.725, 11.04, matInox)); // base
            sofaConsoleTableGroup.add(createBox(4.60, 0.725, 10.99, 4.62, 0.88, 11.01, matInox)); // haste
            sofaConsoleTableGroup.add(createBox(4.55, 0.88, 10.94, 4.67, 0.98, 11.06, matBedLinen)); // cúpula difusora
            // 2. Livros de arte / arquitetura empilhados
            sofaConsoleTableGroup.add(createBox(4.55, 0.705, 12.18, 4.67, 0.735, 12.38, matKitchenCabinets));
            sofaConsoleTableGroup.add(createBox(4.56, 0.735, 12.20, 4.66, 0.755, 12.36, matSofaFeet));
            // 3. Jarra de cerâmica artística em tom bege mate
            sofaConsoleTableGroup.add(createBox(4.56, 0.705, 13.44, 4.66, 0.86, 13.54, matSanitary));

            // C. SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN (3,00 m de largura: Z=10.75 a 13.75 m)
            // Posicionado à frente do móvel consola (recuado 18 cm para X=4.50 m)
            looseFurnitureGroup.add(sofaKeenGroup);

            // ========================================================
            // SOFÁ CHAISE LONGUE COM ARRUMAÇÃO KEEN (300 x 160 x 98 cm)
            // Com animação interativa do Baú de Arrumação e Extensão da Cama (Clique 3D)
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

            // Pés estruturais do sofá Keen (6 pés)
            sofaKeenGroup.add(createBox(2.92, 0.0, 10.92, 3.02, 0.03, 11.02, matSofaFeet)); // Chaise frente Norte
            sofaKeenGroup.add(createBox(2.92, 0.0, 11.78, 3.02, 0.03, 11.88, matSofaFeet)); // Chaise frente Sul
            sofaKeenGroup.add(createBox(3.44, 0.0, 10.77, 3.54, 0.03, 10.87, matSofaFeet)); // Braço Norte frente
            sofaKeenGroup.add(createBox(4.37, 0.0, 10.77, 4.47, 0.03, 10.87, matSofaFeet)); // Braço Norte trás
            sofaKeenGroup.add(createBox(3.44, 0.0, 13.63, 3.54, 0.03, 13.73, matSofaFeet)); // Braço Sul frente
            sofaKeenGroup.add(createBox(4.37, 0.0, 13.63, 4.47, 0.03, 13.73, matSofaFeet)); // Braço Sul trás

            // Apoios de Braço Keen (Norte: Z=10.75..10.90m, Sul: Z=13.60..13.75m)
            sofaKeenGroup.add(regKeenChaise(createBox(3.42, 0.03, 10.75, 4.50, 0.60, 10.90, matSofaGreen)));
            sofaKeenGroup.add(regKeenBed(createBox(3.42, 0.03, 13.60, 4.50, 0.60, 13.75, matSofaGreen)));

            // Encosto principal traseiro encostado à consola de apoio
            sofaKeenGroup.add(regKeenChaise(createBox(4.26, 0.03, 10.90, 4.50, 0.70, 11.90, matSofaGreen)));
            sofaKeenGroup.add(regKeenBed(createBox(4.26, 0.03, 11.90, 4.50, 0.70, 13.60, matSofaGreen)));

            // Módulo Chaise-longue Keen: Base Oca com Baú de Arrumação (Z=10.90 a 11.90m, largura 1.00m)
            sofaKeenGroup.add(regKeenChaise(createBox(2.90, 0.03, 10.90, 4.26, 0.06, 11.90, matSofaGreen))); // fundo interior
            sofaKeenGroup.add(regKeenChaise(createBox(2.90, 0.06, 10.90, 2.94, 0.36, 11.90, matSofaGreen))); // lateral frente
            sofaKeenGroup.add(regKeenChaise(createBox(4.22, 0.06, 10.90, 4.26, 0.36, 11.90, matSofaGreen))); // lateral trás
            sofaKeenGroup.add(regKeenChaise(createBox(2.94, 0.06, 10.90, 4.22, 0.36, 10.94, matSofaGreen))); // lateral norte
            sofaKeenGroup.add(regKeenChaise(createBox(2.94, 0.06, 11.86, 4.22, 0.36, 11.90, matSofaGreen))); // lateral sul
            // Arrumação interior no baú: edredão dobrado e almofadas
            sofaKeenGroup.add(regKeenChaise(createBox(3.00, 0.06, 10.98, 4.16, 0.26, 11.82, matBedLinen)));
            sofaKeenGroup.add(regKeenChaise(createBox(3.10, 0.26, 11.04, 3.70, 0.33, 11.76, matBedLinen)));

            // Tampa rebatível da Chaise-longue Keen (Pivot no eixo posterior X=4.24, Y=0.36, Z=11.40)
            sofaKeenChaiseLid.position.set(4.24, 0.36, 11.40);
            sofaKeenChaiseLid.userData = { type: 'sofa-chaise', isOpen: false, targetRotZ: 0.0 };
            sofaKeenGroup.add(sofaKeenChaiseLid);

            // Almofadas da tampa rebatível da chaise (coordenadas locais relativas ao pivot Z=11.40)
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

            sofaKeenGroup.add(regKeenChaise(createBox(4.22, 0.68, 10.91, 4.49, 0.98, 11.89, matSofaCushion))); // encosto fixo topo

            // Base estrutural fixa sob os 2 assentos normais Keen (Z=11.90 a 13.60m)
            sofaKeenGroup.add(regKeenBed(createBox(3.46, 0.03, 11.90, 4.26, 0.34, 13.60, matSofaGreen)));
            // Colchão de extensão de cama suplementar fixo (revelado quando os assentos deslizam para a frente, mesma cor que o sofá)
            sofaKeenGroup.add(regKeenBed(createBox(3.46, 0.22, 11.92, 4.22, 0.46, 13.58, matSofaGreen)));
            // Almofadas de encosto fixas (Assento Central: Z=11.90..12.75m, Assento Sul: Z=12.75..13.60m)
            sofaKeenGroup.add(regKeenBed(createBox(4.00, 0.47, 11.92, 4.26, 0.77, 12.73, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.22, 0.68, 11.91, 4.49, 0.98, 12.74, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.00, 0.47, 12.77, 4.26, 0.77, 13.58, matSofaCushion)));
            sofaKeenGroup.add(regKeenBed(createBox(4.22, 0.68, 12.76, 4.49, 0.98, 13.59, matSofaCushion)));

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
            addKeenSlidingMesh(createBox(3.40, 0.04, 11.92, 4.24, 0.36, 13.58, matSofaGreen));
            addKeenSlidingMesh(createBox(3.42, 0.36, 11.91, 4.26, 0.47, 12.74, matSofaGreen)); // assento central
            addKeenSlidingMesh(createBox(3.42, 0.36, 12.76, 4.26, 0.47, 13.59, matSofaGreen)); // assento sul
            addKeenSlidingMesh(createBox(3.37, 0.20, 12.70, 3.40, 0.24, 12.80, matSofaFeet)); // fita de puxar'''

        content = content[:start_idx] + new_block + content[end_idx:]

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"Successfully updated {filename}")

if __name__ == '__main__':
    update_files()
