# -*- coding: utf-8 -*-
import base64, os
here = os.path.dirname(os.path.abspath(__file__))
audio = os.path.join(os.path.dirname(here), '大飞鱼盯盘-音频')
html_path = os.path.join(here, '大飞鱼盯盘-v5.html')
with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()
pairs = [
    ('__MP3_CALM__', '局外BGM-悠闲轻快.mp3'),
    ('__MP3_TENSE__', '局内BGM-紧张刺激.mp3'),
    ('__MP3_FAIL__', '失败音效-悲伤3秒.mp3'),
]
for tok, name in pairs:
    with open(os.path.join(audio, name), 'rb') as f:
        b64 = base64.b64encode(f.read()).decode('ascii')
    assert tok in html, tok
    html = html.replace(tok, b64)
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)
print('injected, size:', os.path.getsize(html_path))
