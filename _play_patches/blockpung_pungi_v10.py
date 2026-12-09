import sys,json
P='play/blockpung/index.html'
s=open(P,encoding='utf-8').read()
if 'PUNGI_V10' in s: sys.exit('done')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
# helper
rep("/*MISSION_V7*/","/*PUNGI_V10*/ const pimg = (n, h) => `<img src=\"img/pungi_${n}.webp\" alt=\"\" style=\"display:block;margin:0 auto 6px;height:${h || 84}px;width:auto;max-width:70%;object-fit:contain\">`;\n/*MISSION_V7*/")
# 홈: 작은 얼굴 -> wave, 큰 풍년이
rep("const face = JE.art ? JE.art.tag('pungi_face', '') : '';","const face = '<img src=\"img/pungi_wave.webp\" alt=\"\">';")
rep('<span>오늘도 쫀득하게 한 판 어때요?</span></div></div>','<span>오늘도 쫀득하게 한 판 어때요?</span></div><img class="bh-hero" src="img/pungi_big.webp" alt=""></div>')
rep("#bp-home .bh-chip img{","#bp-home .bh-hero{display:block;margin:18px auto 0;height:min(26vh,230px);width:auto;max-width:70%;object-fit:contain;filter:drop-shadow(0 8px 14px rgba(0,0,0,.35))}\n@media (max-height:700px){#bp-home .bh-hero{display:none}}\n#bp-home .bh-chip img{")
# 모달
rep("JE.ui.modal(`<h2>판이 꽉 찼어요!</h2>","JE.ui.modal(`${pimg('cry', 84)}<h2>판이 꽉 찼어요!</h2>")
rep("JE.ui.modal(`<h2>Lv.${n} 클리어!</h2>","JE.ui.modal(`${pimg('love', 84)}<h2>Lv.${n} 클리어!</h2>")
rep("JE.ui.modal(`<h2>${title}</h2><p>Lv.${MS.lv}","JE.ui.modal(`${pimg('cry', 84)}<h2>${title}</h2><p>Lv.${MS.lv}")
open(P,'w',encoding='utf-8').write(s)
d=json.load(open('play/version.json')); d['v']+=1; json.dump(d,open('play/version.json','w')); print(d)
