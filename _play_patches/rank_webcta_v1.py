import sys
P='RANKWEB_V1'
C={'stonetower':('#4a3328','#6b4a38','#ffd98a','#ffd45c','#f0a92a','#b97d12','#4a3328'),
'dessertpung':('#5a3a28','#7a4a3a','#ffc2d4','#ffd45c','#f0a92a','#b97d12','#5a3a28'),
'hapchyeoten':('#3a2a5c','#52407f','#ffd98a','#ffd45c','#f0a92a','#b97d12','#3a2a5c'),
'blockpung':('#2a1f4d','#40307a','#ffd98a','#ffd45c','#f0a92a','#b97d12','#2a1f4d'),
'pungnyeon':('#4a3328','#6b4a38','#ffd98a','#ffd45c','#f0a92a','#b97d12','#4a3328')}
for g,c in C.items():
    f=f'play/{g}/index.html'; s=open(f,encoding='utf-8').read()
    if P in s: print('skip',g); continue
    old='<button class="pr-btn g" id="pr-web">🌏 전체 랭킹은 홈페이지에서 보기</button>'
    assert s.count(old)==1,g
    new=(f'<div id="pr-web" role="button" style="cursor:pointer;margin:10px 0 8px;padding:12px 14px;border-radius:18px;text-align:left;background:linear-gradient(135deg,{c[0]},{c[1]});color:#fff"><div style="font-size:11px;font-weight:900;color:{c[2]}">🌏 전 세계 랭킹</div><div style="font-size:16px;font-weight:900;margin:2px 0">내가 전국 몇 등일까?</div><div style="font-size:12px;opacity:.85">전체 TOP 100과 내 순위를 확인해 보세요</div><div style="margin-top:8px;background:linear-gradient({c[3]},{c[4]});color:{c[6]};text-align:center;border-radius:12px;padding:9px;font-weight:900;box-shadow:0 3px 0 {c[5]}">내 순위 보러 가기 ↗</div></div><!--{P}-->')
    s=s.replace(old,new); open(f,'w',encoding='utf-8').write(s); print('ok',g)
