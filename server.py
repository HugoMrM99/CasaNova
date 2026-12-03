# server.py
"""
Servidor Web Local Multithreaded para o Portal da Nova Casa (Solaris Condomínio - Fração N)
Utiliza ThreadingTCPServer para servir fotografias, PDFs, Three.js e modelos 3D concorrentemente sem bloqueios.
Inclui fallback inteligente para resolução de ficheiros com caracteres especiais/acentos.
"""

import http.server
import socketserver
import os
import urllib.parse
import sys

PORT = 8080
FALLBACK_PORT = 5000

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        super().end_headers()

    def guess_type(self, path):
        if path.endswith('.obj') or path.endswith('.mtl'):
            return 'text/plain'
        if path.endswith('.md'):
            return 'text/markdown; charset=utf-8'
        if path.endswith('.json'):
            return 'application/json; charset=utf-8'
        if path.endswith('.pdf'):
            return 'application/pdf'
        if path.endswith('.jpeg') or path.endswith('.jpg'):
            return 'image/jpeg'
        if path.endswith('.png'):
            return 'image/png'
        return super().guess_type(path)

    def translate_path(self, path):
        decoded_path = urllib.parse.unquote(path)
        real_path = super().translate_path(decoded_path)
        
        # Se o caminho existir, devolve logo
        if os.path.exists(real_path):
            return real_path

        # Fallback inteligente para resolução de acentuação e separadores
        dirname, basename = os.path.split(real_path)
        if os.path.isdir(dirname):
            candidates = os.listdir(dirname)
            # 1. Match exato ignorando maiúsculas
            for c in candidates:
                if c.lower() == basename.lower():
                    return os.path.join(dirname, c)
            
            # 2. Match simplificado (removendo acentos e pontuação comum)
            def clean(s):
                for ch in ['_', ' ', '-', 'ç', 'ã', 'á', 'à', 'ó', 'é', 'º', 'ª', 'Á', 'Ó', 'É']:
                    s = s.replace(ch, '')
                return s.lower()
            
            target_clean = clean(basename)
            for c in candidates:
                if clean(c) == target_clean:
                    return os.path.join(dirname, c)

        return real_path

class ThreadedHTTPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True
    allow_reuse_address = True

def run_server():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(current_dir)

    for port in [PORT, FALLBACK_PORT, 8088]:
        try:
            httpd = ThreadedHTTPServer(("", port), CustomHandler)
            print(f"==================================================")
            print(f" PORTAL DA NOVA CASA ATIVO LOCALMENTE (MULTITHREADED)")
            print(f" Aceda no seu browser: http://localhost:{port}")
            print(f"==================================================")
            sys.stdout.flush()
            httpd.serve_forever()
            break
        except OSError:
            continue

if __name__ == '__main__':
    run_server()
