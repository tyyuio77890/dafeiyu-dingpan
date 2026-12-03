# -*- coding: utf-8 -*-
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '大飞鱼盯盘.html')
h = open(p, encoding='utf-8').read()
print('crlf', h.count('\r\n'), 'lf', h.count('\n'))
i = h.find('playFail();')
print(repr(h[i - 60:i + 20]))
j = h.find("state='pause'")
print(repr(h[j - 10:j + 70]))
print('dream token', h.count('__MP3_DREAM__'))
