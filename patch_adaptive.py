# -*- coding: utf-8 -*-
import os
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, '大飞鱼盯盘.html')
h = open(p, encoding='utf-8').read()
css = open(os.path.join(here, 'adaptive_css.txt'), encoding='utf-8').read()

i = h.index('<style>') + len('<style>')
j = h.index('</style>')
h = h[:i] + '\n' + css + h[j:]

a = h.index('function layout(){')
b = h.index('window.addEventListener(\'resize\',layout);')
newfns = '''function layout(){
  const pw=playfield.clientWidth,ph=playfield.clientHeight;
  const u=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--u'))||1;
  let w=pw*0.96;
  let h=w*9/16;
  const maxH=ph-132*u;
  if(h>maxH){h=maxH;w=h*16/9;}
  imgWrap.style.width=w+'px';imgWrap.style.height=h+'px';
  const pr=playfield.getBoundingClientRect();
  const ir=imgWrap.getBoundingClientRect();
  imgRect={left:ir.left-pr.left,top:ir.top-pr.top,width:ir.width,height:ir.height};
  screens.forEach((s,i)=>{
    const r=RECTS[i];
    s.glow.style.left=(imgRect.left+r.x*imgRect.width)+'px';
    s.glow.style.top=(imgRect.top+r.y*imgRect.height)+'px';
    s.glow.style.width=(r.w*imgRect.width)+'px';
    s.glow.style.height=(r.h*imgRect.height)+'px';
    placeBubble(s);
  });
}
function placeBubble(s){
  const slotW=imgRect.width/5;
  const cx=imgRect.left+slotW*(s.idx+0.5);
  const ay=imgRect.top+ANCHOR[s.idx].y*imgRect.height;
  const topY=6;
  const wasShow=s.el.classList.contains('show');
  if(!wasShow)s.el.classList.add('show');
  const bh=s.body.offsetHeight;
  if(!wasShow)s.el.classList.remove('show');
  const tailH=Math.max(10,ay-(topY+bh)-12);
  s.tail.style.height=tailH+'px';
  s.el.style.left=(cx-slotW/2)+'px';
  s.el.style.width=slotW+'px';
  s.el.style.top=topY+'px';
  s.tail.style.transform='translateX(0px)';
}
'''
h = h[:a] + newfns + h[b:]

old = "window.addEventListener('resize',layout);"
new = old + "\nif(window.ResizeObserver){new ResizeObserver(()=>layout()).observe(playfield);}"
assert h.count(old) == 1
h = h.replace(old, new)

open(p, 'w', encoding='utf-8').write(h)
print('adaptive patched, size:', os.path.getsize(p))
