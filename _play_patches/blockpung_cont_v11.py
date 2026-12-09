import json
D=open('play/dessertpung/index.html',encoding='utf-8').read().split('\n')
gob='\n'.join(D[457:463]); cd='\n'.join(D[475:480])
assert 'gobig-css' in gob and 'CD5_V151' in cd
P='play/blockpung/index.html'; s=open(P,encoding='utf-8').read()
assert 'CD5_V151' not in s
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
rep("    modal(html, buttons = [], opts = {}) {\n      this._init();\n","    modal(html, buttons = [], opts = {}) {\n      this._init();\n"+gob+"\n")
rep("      if (buttons.length) card.appendChild(row);\n      ov.appendChild(card);","      if (buttons.length) card.appendChild(row);\n"+cd+"\n      ov.appendChild(card);")
# 일반 꽉 참: 5초 카운트다운
rep("      { label: '결과 보기', cls: 'ghost', onClick: () => gameOver() },\n    ]);\n  } else gameOver();","      { label: '결과 보기', cls: 'ghost', onClick: () => gameOver() },\n    ], { countdown: { sec: 5, idx: -1 } });\n  } else gameOver();")
# 미션 깨기 실패: 광고·친구 초대 이어하기 + 5초
old=s[s.index("function msFail(title) {"):s.index("\n}\n",s.index("function msFail(title) {"))+3]
new='''function msFail(title) {
  MS.done = true; const [a, b] = msProg(MS.goal), full = title.indexOf('꽉') >= 0;
  const go = () => { MS.done = false; JE.sfx.coin(); if (full) revive(); else { MS.limit += 5; G.state = 'play'; JE.ui.toast('블록 5개를 더 받았어요!'); } };
  const btns = [{ label: full ? '광고 보고 이어하기' : '광고 보고 블록 +5', cls: 'ad', onClick: async () => { if (await JE.ads.rewarded('continue')) go(); else msFailBack(); } }];
  if (window.PungRank && PungRank.friendContBtns) PungRank.friendContBtns(go).forEach(x => btns.push(x));
  btns.push({ label: '다시 하기', onClick: () => msStart(MS.lv) }, { label: '레벨 지도', cls: 'ghost', onClick: () => { MS.on = false; home(); msMap(); } });
  JE.ui.modal(`${pimg('cry', 84)}<h2>${title}</h2><p>Lv.${MS.lv} · ${msText(MS.goal)}<br>${a.toLocaleString()} / ${b.toLocaleString()}</p>`, btns, { countdown: { sec: 5, idx: -1 } });
}
function msFailBack() { MS.on = false; home(); msMap(); }
'''
s=s.replace(old,new)
open(P,'w',encoding='utf-8').write(s)
d=json.load(open('play/version.json'));d['v']+=1;json.dump(d,open('play/version.json','w'));print(d)
