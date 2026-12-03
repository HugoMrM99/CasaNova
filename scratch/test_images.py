import urllib.request
import urllib.parse
import re
import json

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36'
}

def find_yahoo_image(query):
    url = 'https://images.search.yahoo.com/search/images?p=' + urllib.parse.quote(query + ' product')
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            html = r.read().decode('utf-8', errors='ignore')
            # Look for img tags with tse or yimg or similar
            matches = re.findall(r'src="(https://tse\d\.mm\.bing\.net/th\?[^"]+)"', html)
            if not matches:
                matches = re.findall(r'src="(https://[^"]*yimg[^"]+)"', html)
            if not matches:
                matches = re.findall(r'<img[^>]+src="([^">]+)"', html)
            return matches[0] if matches else None
    except Exception as e:
        return f"Error: {e}"

for q in ["LG OLED 65C4", "Balay 3HB4841X0", "Balay 3EB865FR", "LG GBB72"]:
    print(q, "->", find_yahoo_image(q))
