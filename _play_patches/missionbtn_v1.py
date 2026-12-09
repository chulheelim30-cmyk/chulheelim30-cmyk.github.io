import json
def edit(g, pairs):
    P=f'play/{g}/index.html'; s=open(P,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(g,a[:60],s.count(a)); s=s.replace(a,b)
    open(P,'w',encoding='utf-8').write(s)
MSN='<button data-pk="msn">미션 깨기 <b>Lv.${M.lvLoad().lv}</b></button>'
OPEN_OLD="  M.openLevels = function (home) {"
OPEN_NEW="  M.openLevels = function (home, back) {"
CLOSE_OLD="{ label: `Lv.${cur} 시작`, onClick: () => go(cur) }, { label: '닫기', cls: 'ghost' }]);"
CLOSE_NEW="{ label: `Lv.${cur} 시작`, onClick: () => go(cur) }, { label: '닫기', cls: 'ghost', onClick: () => { if (back) back(); } }]);"
MSBTN="{ label: `미션 깨기 <small style=\"opacity:.8\">· Lv.${JE.kit.meta.lvLoad().lv}</small>`, onClick: () => JE.kit.meta.openLevels(null, home) },\n    "
edit('hapchyeoten',[(MSN,''),(OPEN_OLD,OPEN_NEW),(CLOSE_OLD,CLOSE_NEW),
 ("    { label: '게임 시작', onClick: () => start('main') },","    "+MSBTN+"{ label: '게임 시작', cls: 'alt', onClick: () => start('main') },"),
 ("    { label: '오늘의 판', cls: 'alt', onClick: () => start('daily') },","    { label: '오늘의 판', cls: 'alt', onClick: () => start('daily') },")])
edit('stonetower',[(MSN,''),(OPEN_OLD,OPEN_NEW),(CLOSE_OLD,CLOSE_NEW),
 ("    { label: '쌓기 시작', onClick: () => start('main') },","    "+MSBTN+"{ label: '쌓기 시작', cls: 'alt', onClick: () => start('main') },")])
# 블락풍: 큰 버튼
edit('blockpung',[
 ("`<button data-pk=\"msn\">미션 깨기 <b>Lv.${msLoad().lv}</b></button>`)}","'')}"),
 ("<button class=\"bh-go2\" data-act=\"rank\">🏆 랭킹 보기</button>","<button class=\"bh-go bh-ms\" data-act=\"ms\">🎯 미션 깨기 <small>· Lv.${msLoad().lv}</small></button><button class=\"bh-go2\" data-act=\"rank\">🏆 랭킹 보기</button>"),
 ("else if (a === 'rank') openRanking();","else if (a === 'ms') { close(); msMap(); } else if (a === 'rank') openRanking();"),
 ("#bp-home .bh-chip img{","#bp-home .bh-ms{background:linear-gradient(180deg,#b98cff,#8a5bff)!important;box-shadow:0 6px 0 #5f3bc4,0 10px 22px rgba(138,91,255,.35)!important;color:#fff!important}\n#bp-home .bh-ms small{font-size:15px;opacity:.85}\n#bp-home .bh-chip img{"),
])
d=json.load(open('play/version.json'));d['v']+=1;json.dump(d,open('play/version.json','w'));print(d)
