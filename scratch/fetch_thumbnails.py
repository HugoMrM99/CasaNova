import urllib.request
import urllib.parse
import re

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'
}

def get_google_thumb(q):
    url = 'https://www.google.com/search?tbm=isch&q=' + urllib.parse.quote(q)
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            html = r.read().decode('latin1', errors='ignore')
            m = re.findall(r'(https://encrypted-tbn\d\.gstatic\.com/images\?q=tbn:[^"&]+)', html)
            return m[0] if m else None
    except Exception as e:
        return f'Err: {e}'

for item in ['LG OLED 65C4 TV', 'Balay 3HB4841X0 forno', 'Balay 3EB865FR placa', 'LG GBB72 frigorifico']:
    print(item, '->', get_google_thumb(item))
