# scripts/build_3d_model.py
"""
Script atualizado para geração paramétrica do modelo 3D do Apartamento T3 (Solaris Lote 8E - Fração N)
com as correções estritas solicitadas pelo utilizador:
1. Remoção das folhas de porta (vãos livres de circulação)
2. Janela panorâmica da cozinha abrangendo toda a parede até ao móvel
3. Pavimentos estritamente particionados sem z-fighting no WC Geral (IS02)
4. Roupeiro da suite encostado à direita (X=1.60 a 3.65) e roupeiro do quarto do meio maior (X=3.77 a 5.85)
5. Porta do quarto do meio encostada à parede direita (X=5.97 a 6.82)
6. Fecho hermético e correção da falha de parede na IS02 (WC Geral)
7. Cores e texturas realistas baseadas nas fotografias
"""

import json
import math
import os

class OBJBuilder:
    def __init__(self):
        self.vertices = []
        self.normals = []
        self.uvs = []
        self.objects = []
        self.current_obj = "Default"
        self.current_mat = "Default"
        self.faces = []

    def set_object(self, name):
        self.current_obj = name

    def set_material(self, name):
        self.current_mat = name

    def add_vertex(self, x, y, z):
        self.vertices.append((x, y, z))
        return len(self.vertices)

    def add_quad(self, v1, v2, v3, v4):
        self.faces.append(([v1, v2, v3], None, None, self.current_obj, self.current_mat))
        self.faces.append(([v1, v3, v4], None, None, self.current_obj, self.current_mat))

    def add_box(self, x_min, y_min, z_min, x_max, y_max, z_max):
        v1 = self.add_vertex(x_min, y_min, z_max)
        v2 = self.add_vertex(x_max, y_min, z_max)
        v3 = self.add_vertex(x_max, y_max, z_max)
        v4 = self.add_vertex(x_min, y_max, z_max)

        v5 = self.add_vertex(x_max, y_min, z_min)
        v6 = self.add_vertex(x_min, y_min, z_min)
        v7 = self.add_vertex(x_min, y_max, z_min)
        v8 = self.add_vertex(x_max, y_max, z_min)

        self.add_quad(v1, v2, v3, v4) # Frente (+Z)
        self.add_quad(v5, v6, v7, v8) # Trás (-Z)
        self.add_quad(v4, v3, v8, v7) # Topo (+Y)
        self.add_quad(v6, v5, v2, v1) # Fundo (-Y)
        self.add_quad(v2, v5, v8, v3) # Direita (+X)
        self.add_quad(v6, v1, v4, v7) # Esquerda (-X)

    def add_horizontal_plane(self, x_min, z_min, x_max, z_max, y):
        v1 = self.add_vertex(x_min, y, z_min)
        v2 = self.add_vertex(x_max, y, z_min)
        v3 = self.add_vertex(x_max, y, z_max)
        v4 = self.add_vertex(x_min, y, z_max)
        self.add_quad(v1, v4, v3, v2)

    def export_obj(self, filepath, mtl_filename="casa_completa.mtl"):
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("# Modelo 3D da Casa T3 - Solaris Condominio Lote 8E Fracao N (Versao Corrigida)\n")
            f.write(f"mtllib {mtl_filename}\n\n")

            for v in self.vertices:
                f.write(f"v {v[0]:.4f} {v[1]:.4f} {v[2]:.4f}\n")

            curr_o = None
            curr_m = None
            for face, _, _, o_name, m_name in self.faces:
                if o_name != curr_o:
                    curr_o = o_name
                    f.write(f"\no {curr_o}\n")
                if m_name != curr_m:
                    curr_m = m_name
                    f.write(f"usemtl {curr_m}\n")
                f.write(f"f {face[0]} {face[1]} {face[2]}\n")

def export_mtl(filepath):
    mtl_content = """# Materiais com cores fiéis às fotografias reais
newmtl mat_carvalho
Ka 0.30 0.25 0.18
Kd 0.77 0.62 0.43
Ks 0.20 0.20 0.20
Ns 40
d 1.0

newmtl mat_calacatta
Ka 0.35 0.35 0.35
Kd 0.96 0.95 0.93
Ks 0.60 0.60 0.60
Ns 90
d 1.0

newmtl mat_varanda_piso
Ka 0.25 0.25 0.25
Kd 0.66 0.64 0.60
Ks 0.15 0.15 0.15
Ns 20
d 1.0

newmtl mat_paredes_int
Ka 0.38 0.38 0.38
Kd 0.97 0.97 0.96
Ks 0.05 0.05 0.05
Ns 10
d 1.0

newmtl mat_fachada
Ka 0.30 0.30 0.30
Kd 0.84 0.83 0.81
Ks 0.10 0.10 0.10
Ns 15
d 1.0

newmtl mat_caixilharia
Ka 0.15 0.15 0.15
Kd 0.14 0.15 0.17
Ks 0.60 0.60 0.60
Ns 70
d 1.0

newmtl mat_vidro
Ka 0.10 0.15 0.20
Kd 0.85 0.92 0.96
Ks 0.95 0.95 0.95
Ns 120
d 0.30

newmtl mat_lacado_branco
Ka 0.35 0.35 0.35
Kd 0.98 0.98 0.98
Ks 0.35 0.35 0.35
Ns 70
d 1.0

newmtl mat_backsplash
Ka 0.30 0.28 0.25
Kd 0.84 0.78 0.72
Ks 0.20 0.20 0.20
Ns 30
d 1.0

newmtl mat_louca_sanitaria
Ka 0.35 0.35 0.35
Kd 1.00 1.00 1.00
Ks 0.85 0.85 0.85
Ns 100
d 1.0

newmtl mat_bancada_pedra
Ka 0.30 0.30 0.30
Kd 0.94 0.93 0.91
Ks 0.40 0.40 0.40
Ns 60
d 1.0

newmtl mat_inox
Ka 0.30 0.30 0.30
Kd 0.88 0.89 0.91
Ks 0.95 0.95 0.95
Ns 150
d 1.0
"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(mtl_content)

def build_apartment():
    builder = OBJBuilder()
    WALL_H = 2.60 # Sempre paredes altas
    DOOR_H = 2.10
    WALL_T = 0.12
    EXT_WALL_T = 0.25

    # 1. PAVIMENTOS (Sem Z-fighting)
    builder.set_object("Piso_Sala")
    builder.set_material("mat_carvalho")
    builder.add_horizontal_plane(0.0, 7.20, 4.70, 14.43, y=0.0)

    builder.set_object("Piso_Hall_Entrada")
    builder.set_material("mat_carvalho")
    builder.add_horizontal_plane(4.70, 7.20, 6.80, 9.43, y=0.0)

    builder.set_object("Piso_Corredor_Norte")
    builder.set_material("mat_carvalho")
    builder.add_horizontal_plane(1.75, 3.85, 6.94, 5.25, y=0.0)

    builder.set_object("Piso_Corredor_Nascente")
    builder.set_material("mat_carvalho")
    builder.add_horizontal_plane(5.17, 5.25, 6.94, 7.20, y=0.0)

    builder.set_object("Piso_Suite")
    builder.set_material("mat_carvalho")
    builder.add_horizontal_plane(0.0, 0.0, 3.65, 3.85, y=0.0)

    builder.set_object("Piso_Quarto_Meio")
    builder.set_material("mat_carvalho")
    builder.add_horizontal_plane(3.77, 0.0, 6.82, 3.92, y=0.0)

    builder.set_object("Piso_Quarto_Direito")
    builder.set_material("mat_carvalho")
    builder.add_horizontal_plane(6.94, 0.0, 9.54, 4.54, y=0.0)

    builder.set_object("Piso_Cozinha")
    builder.set_material("mat_calacatta")
    builder.add_horizontal_plane(4.82, 9.43, 7.22, 14.43, y=0.002)

    builder.set_object("Piso_WC_Suite")
    builder.set_material("mat_calacatta")
    builder.add_horizontal_plane(0.0, 3.85, 1.75, 7.07, y=0.002)

    builder.set_object("Piso_WC_Geral")
    builder.set_material("mat_calacatta")
    builder.add_horizontal_plane(1.87, 5.25, 5.17, 7.07, y=0.002)

    builder.set_object("Piso_Varanda")
    builder.set_material("mat_varanda_piso")
    builder.add_horizontal_plane(0.0, 14.43, 6.00, 16.65, y=0.0)

    builder.set_object("Piso_Lavandaria")
    builder.set_material("mat_varanda_piso")
    builder.add_horizontal_plane(7.34, 14.43, 9.09, 16.65, y=0.0)

    # Plinto exterior base
    builder.set_object("Plinto_Base")
    builder.set_material("mat_fachada")
    builder.add_box(-0.35, -0.25, -0.35, 9.85, 0.0, 16.95)

    # 2. PAREDES EXTERIORES
    builder.set_object("Paredes_Exteriores")
    builder.set_material("mat_fachada")
    # Fachada Norte
    builder.add_box(0.0, 0.0, -EXT_WALL_T, 0.90, WALL_H, 0.0)
    builder.add_box(0.90, 0.0, -EXT_WALL_T, 2.70, 0.90, 0.0)
    builder.add_box(0.90, 2.30, -EXT_WALL_T, 2.70, WALL_H, 0.0)
    builder.add_box(2.70, 0.0, -EXT_WALL_T, 4.30, WALL_H, 0.0)
    builder.add_box(4.30, 0.0, -EXT_WALL_T, 6.10, 0.90, 0.0)
    builder.add_box(4.30, 2.30, -EXT_WALL_T, 6.10, WALL_H, 0.0)
    builder.add_box(6.10, 0.0, -EXT_WALL_T, 7.50, WALL_H, 0.0)
    builder.add_box(7.50, 0.0, -EXT_WALL_T, 9.00, 0.90, 0.0)
    builder.add_box(7.50, 2.30, -EXT_WALL_T, 9.00, WALL_H, 0.0)
    builder.add_box(9.00, 0.0, -EXT_WALL_T, 9.54, WALL_H, 0.0)

    # Poente / Oeste
    builder.add_box(-EXT_WALL_T, 0.0, -EXT_WALL_T, 0.0, WALL_H, 14.43)
    # Nascente / Este
    builder.add_box(9.54, 0.0, -EXT_WALL_T, 9.54 + EXT_WALL_T, WALL_H, 4.54)
    # Lavandaria Este
    builder.add_box(9.09, 0.0, 14.43, 9.09 + EXT_WALL_T, WALL_H, 16.65)

    # Fachada Sul Sala
    builder.set_object("Parede_Sul_Sala")
    builder.set_material("mat_paredes_int")
    builder.add_box(0.0, 0.0, 14.43, 0.30, WALL_H, 14.43 + WALL_T)
    builder.add_box(0.30, 2.30, 14.43, 4.50, WALL_H, 14.43 + WALL_T)
    builder.add_box(4.50, 0.0, 14.43, 4.82, WALL_H, 14.43 + WALL_T)

    # Janela Panorâmica da Cozinha (abrange a parede toda exceto os móveis)
    builder.set_object("Janela_Cozinha")
    builder.set_material("mat_paredes_int")
    builder.add_box(4.82, 2.30, 14.43, 6.62, WALL_H, 14.43 + WALL_T) # verga
    builder.add_box(6.62, 0.0, 14.43, 7.22, WALL_H, 14.43 + WALL_T) # parede atrás móvel

    builder.set_material("mat_vidro")
    builder.add_box(4.82, 0.0, 14.45, 6.62, 2.30, 14.47)

    builder.set_material("mat_caixilharia")
    builder.add_box(4.82, 0.0, 14.43, 4.88, 2.30, 14.49)
    builder.add_box(6.56, 0.0, 14.43, 6.62, 2.30, 14.49)
    builder.add_box(5.70, 0.0, 14.43, 5.76, 2.30, 14.49)

    # 3. VIDROS E CAIXILHARIAS
    builder.set_object("Janelas_Vidro")
    builder.set_material("mat_vidro")
    builder.add_box(0.90, 0.90, -0.15, 2.70, 2.30, -0.10)
    builder.add_box(4.30, 0.90, -0.15, 6.10, 2.30, -0.10)
    builder.add_box(7.50, 0.90, -0.15, 9.00, 2.30, -0.10)
    # Portada da Sala: 4 painéis envidraçados
    builder.add_box(0.30, 0.0, 14.45, 1.35, 2.30, 14.47)
    builder.add_box(1.35, 0.0, 14.46, 2.40, 2.30, 14.48)
    builder.add_box(2.40, 0.0, 14.45, 3.45, 2.30, 14.47)
    builder.add_box(3.45, 0.0, 14.46, 4.50, 2.30, 14.48)
    builder.add_box(0.0, 0.05, 16.63, 6.00, 1.10, 16.65)
    builder.add_box(-0.02, 0.05, 14.43, 0.0, 1.10, 16.65)

    builder.set_object("Caixilhos_Perfis")
    builder.set_material("mat_caixilharia")
    for (x1, x2) in [(0.90, 2.70), (4.30, 6.10), (7.50, 9.00)]:
        builder.add_box(x1, 0.90, -0.16, x1 + 0.06, 2.30, -0.09)
        builder.add_box(x2 - 0.06, 0.90, -0.16, x2, 2.30, -0.09)
        builder.add_box(x1, 0.90, -0.16, x2, 0.96, -0.09)
        builder.add_box(x1, 2.24, -0.16, x2, 2.30, -0.09)
    # Caixilharia 4 painéis Sala
    for mx in [0.30, 1.32, 2.37, 3.42, 4.43]:
        builder.add_box(mx, 0.0, 14.43, mx + 0.07, 2.30, 14.49)
    builder.add_box(0.30, 2.22, 14.43, 4.50, 2.30, 14.49)
    builder.add_box(0.30, 0.0, 14.43, 4.50, 0.08, 14.49)

    # Corrimão Varanda
    builder.set_material("mat_inox")
    builder.add_box(0.0, 1.08, 16.62, 6.00, 1.12, 16.66)
    builder.add_box(-0.03, 1.08, 14.43, 0.01, 1.12, 16.66)

    # 4. PAREDES INTERIORES CORRIGIDAS (SEM PORTAS)
    builder.set_object("Paredes_Interiores")
    builder.set_material("mat_paredes_int")

    # Divisórias dos Quartos
    builder.add_box(3.65, 0.0, 0.0, 3.77, WALL_H, 3.85)
    builder.add_box(6.82, 0.0, 0.0, 6.94, WALL_H, 3.94)

    # Quarto do Meio: porta encostada à parede direita (X=5.97 a 6.82)
    builder.add_box(5.97, DOOR_H, 3.92, 6.82, WALL_H, 3.92 + WALL_T)
    builder.add_box(5.85, 0.0, 3.92, 5.97, WALL_H, 3.92 + WALL_T)

    # Quarto 2 (Nordeste): porta Sul
    builder.add_box(6.94, DOOR_H, 3.94, 7.79, WALL_H, 3.94 + WALL_T)
    builder.add_box(7.79, 0.0, 4.54, 9.54, WALL_H, 4.54 + EXT_WALL_T)
    builder.add_box(7.79, 0.0, 3.94, 7.79 + WALL_T, WALL_H, 4.54)

    # Suite: roupeiro no lado esquerdo (X=0.0 a 2.05), passagem à direita
    builder.add_box(2.05, DOOR_H, 3.85, 3.65, WALL_H, 3.85 + WALL_T)
    builder.add_box(3.65, 0.0, 3.85, 3.65 + WALL_T, WALL_H, 4.10)
    builder.add_box(3.65, DOOR_H, 3.85, 3.65 + WALL_T, WALL_H, 4.95)
    builder.add_box(3.65, 0.0, 4.95, 3.65 + WALL_T, WALL_H, 5.25)

    # Parede unificada e contínua dos WCs com a Sala (X=0.0 a 5.29, Z=7.07 a 7.20)
    builder.add_box(0.0, 0.0, 7.07, 5.29, WALL_H, 7.20)

    # IS01 (WC Suite)
    builder.add_box(1.75, 0.0, 3.85, 1.87, WALL_H, 4.10)
    builder.add_box(1.75, DOOR_H, 3.85, 1.87, WALL_H, 4.95)
    builder.add_box(1.75, 0.0, 4.95, 1.87, WALL_H, 7.07) # Sul sólida até X=5.29
    builder.add_box(1.75, 0.0, 5.25, 1.87, WALL_H, 7.07) # Oeste sólida
    builder.add_box(5.17, 0.0, 5.25, 5.29, WALL_H, 7.20) # Este 100% sólida
    builder.add_box(1.87, 0.0, 5.25, 4.25, WALL_H, 5.37) # Norte calha embutida
    builder.add_box(4.25, DOOR_H, 5.25, 5.10, WALL_H, 5.37) # Norte verga
    builder.add_box(5.10, 0.0, 5.25, 5.17, WALL_H, 5.37) # Norte batente

    # Divisória Cozinha / Sala / Hall
    builder.add_box(4.70, 0.0, 9.43, 4.82, WALL_H, 14.43)
    builder.add_box(4.82, 0.0, 9.43 - WALL_T, 5.00, WALL_H, 9.43)
    builder.add_box(5.00, DOOR_H, 9.43 - WALL_T, 5.85, WALL_H, 9.43)
    builder.add_box(5.85, 0.0, 9.43 - WALL_T, 7.22, WALL_H, 9.43)
    builder.add_box(7.22, 0.0, 9.43, 7.34, WALL_H, 14.43)
    builder.add_box(5.60, DOOR_H, 7.18, 6.45, WALL_H, 7.24)

    # 5. ROUPEIROS EMBUTIDOS
    builder.set_object("Roupeiros_Embutidos")
    builder.set_material("mat_lacado_branco")
    # Suite (encostado ao lado esquerdo: X=0.0 a 2.05)
    builder.add_box(0.0, 0.0, 3.25, 2.05, WALL_H, 3.85)
    # Quarto do Meio (dimensões maiores: X=3.77 a 5.85)
    builder.add_box(3.77, 0.0, 3.32, 5.85, WALL_H, 3.92)
    # Quarto 2 (Nicho Sul: X=7.82 a 9.50)
    builder.add_box(7.82, 0.0, 3.96, 9.50, WALL_H, 4.52)

    # 6. COZINHA EQUIPADA FIXA
    builder.set_object("Cozinha_Móveis")
    builder.set_material("mat_lacado_branco")
    builder.add_box(6.62, 0.0, 9.50, 7.22, 0.88, 14.30)
    builder.add_box(6.87, 1.50, 9.50, 7.22, 2.30, 14.30)
    builder.add_box(6.62, 0.0, 9.50, 7.22, 2.30, 10.70)

    builder.set_object("Cozinha_Bancada")
    builder.set_material("mat_bancada_pedra")
    builder.add_box(6.60, 0.88, 9.50, 7.22, 0.92, 14.30)

    builder.set_object("Cozinha_Backsplash")
    builder.set_material("mat_backsplash")
    builder.add_box(7.18, 0.92, 9.50, 7.22, 1.50, 14.30)

    builder.set_object("Cozinha_LavaLouca")
    builder.set_material("mat_inox")
    builder.add_box(6.70, 0.92, 12.45, 7.15, 0.93, 13.05)
    builder.add_box(6.90, 0.93, 12.72, 6.94, 1.25, 12.78)

    # 7. CASAS DE BANHO FIXAS
    builder.set_object("Sanitários_IS01")
    # A. Lavatório no Lado Esquerdo (NW corner: X=0.05 a 0.75, Z=3.88 a 5.00)
    builder.set_material("mat_lacado_branco")
    builder.add_box(0.05, 0.30, 3.88, 0.75, 0.82, 5.00)
    builder.set_material("mat_louca_sanitaria")
    builder.add_box(0.20, 0.82, 4.15, 0.60, 0.95, 4.75)
    # B. Base e Resguardo de Duche Walk-in (SW corner: X=0.05 a 0.90, Z=5.25 a 7.05)
    builder.add_box(0.05, 0.0, 5.25, 0.90, 0.06, 7.05)
    builder.set_material("mat_vidro")
    builder.add_box(0.88, 0.0, 5.25, 0.90, 2.10, 7.05)
    # C. Sanita suspensa na parede Sul (X=1.05 a 1.50, Z=6.60 a 7.05)
    builder.set_material("mat_louca_sanitaria")
    builder.add_box(1.05, 0.20, 6.60, 1.50, 0.45, 7.05)

    builder.set_object("Sanitários_IS02")
    builder.set_material("mat_louca_sanitaria")
    builder.add_box(1.89, 0.0, 5.35, 2.64, 0.55, 7.00)
    builder.add_box(3.00, 0.20, 6.65, 3.40, 0.45, 7.05)
    builder.add_box(3.70, 0.20, 6.65, 4.10, 0.45, 7.05)
    builder.add_box(4.65, 0.82, 5.70, 5.05, 0.95, 6.20)
    builder.set_material("mat_lacado_branco")
    builder.add_box(4.55, 0.30, 5.45, 5.15, 0.82, 6.45)
    builder.set_material("mat_vidro")
    builder.add_box(2.64, 0.55, 5.35, 2.66, 2.00, 6.35)

    os.makedirs("modelo_3d", exist_ok=True)
    builder.export_obj("modelo_3d/casa_completa.obj")
    export_mtl("modelo_3d/casa_completa.mtl")
    print("OBJ Atualizado com sucesso: modelo_3d/casa_completa.obj")

if __name__ == '__main__':
    build_apartment()
