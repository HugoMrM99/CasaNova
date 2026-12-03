import os
import shutil

# 1. Map previews to clean ASCII names
preview_mapping = {
    'planta_t3.png': 'Planta_E2_2.2_T3_Fra',
    'planta_garagem.png': 'Planta_Cave',
    'licenca_utilizacao.png': 'LU_Fra',
    'caderneta_predial.png': 'CPU_Art',
    'memoria_descritiva.png': 'Mem',
    'certidao_permanente.png': 'Certid',
    'certificado_energetico.png': 'N_-_ADENE'
}

previews_dir = 'previews'
preview_files = os.listdir(previews_dir)

for clean_name, prefix in preview_mapping.items():
    matches = [f for f in preview_files if f.startswith(prefix) and ('_p1.png' in f or f.endswith('.png'))]
    if matches:
        src = os.path.join(previews_dir, matches[0])
        dst = os.path.join(previews_dir, clean_name)
        shutil.copyfile(src, dst)
        print(f"Preview: Copied {matches[0]} -> {clean_name}")

# Also copy all pages of previews to clean names
for f in preview_files:
    # also create Fra_o variants if needed
    alt = f.replace('ç', '').replace('ã', '').replace('º', '').replace('ó', '').replace('Á', '')
    if alt != f:
        src = os.path.join(previews_dir, f)
        dst = os.path.join(previews_dir, alt)
        if not os.path.exists(dst):
            shutil.copyfile(src, dst)
            print(f"Created fallback: {alt}")

# 2. Map PDFs to clean ASCII names
pdf_mapping = {
    os.path.join('Planta', 'planta_apartamento_t3.pdf'): ('Planta', 'Planta E2 2.2 T3'),
    os.path.join('Planta', 'planta_garagem_cave.pdf'): ('Planta', 'Planta Cave'),
    os.path.join('Documentos', 'licenca_utilizacao_cmg.pdf'): ('Documentos', 'LU Fra'),
    os.path.join('Documentos', 'caderneta_predial_urbana.pdf'): ('Documentos', 'CPU_Art'),
    os.path.join('Documentos', 'memoria_descritiva_solaris.pdf'): ('Documentos', 'Mem'),
    os.path.join('Documentos', 'certidao_permanente.pdf'): ('Documentos', 'Certid'),
    os.path.join('Documentos', 'certificado_energetico_adene.pdf'): ('Documentos', 'N - ADENE')
}

for dst_path, (folder, prefix) in pdf_mapping.items():
    matches = [f for f in os.listdir(folder) if f.startswith(prefix) and f.endswith('.pdf')]
    if matches:
        src = os.path.join(folder, matches[0])
        shutil.copyfile(src, dst_path)
        print(f"PDF: Copied {src} -> {dst_path}")

print("Done standardizing names!")
