# -*- coding: utf-8 -*-
import base64, os
here = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(here, '大飞鱼盯盘.html')
mp3_path = os.path.join(os.path.dirname(here), '大飞鱼盯盘-音频', '大肥鱼梦话-嘿嘿大白饭.mp3')
with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()
with open(mp3_path, 'rb') as f:
    b64 = base64.b64encode(f.read()).decode('ascii')
assert '__MP3_DREAM__' in html
html = html.replace('__MP3_DREAM__', b64)
a = "  if(lives<=0){\n    playFail();"
b = "  if(lives<=0){\n    stopDream();\n    playFail();"
if html.count(a) == 1:
    html = html.replace(a, b)
else:
    assert html.count(b) == 1, 'loseLife pattern missing'
c = "  state='pause';pauseBgm();saveGame();"
d = "  state='pause';pauseBgm();stopDream();saveGame();"
assert html.count(c) == 1
html = html.replace(c, d)
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)
print('patched, size:', os.path.getsize(html_path))
