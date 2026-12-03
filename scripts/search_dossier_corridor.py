import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('Dossier_Tecnico_Nova_Casa.md', 'r', encoding='utf-8') as f:
    text = f.read()

for line in text.splitlines():
    if any(k in line.lower() for k in ['corredor', 'circula', 'distribui', 'hall']):
        print(line)
