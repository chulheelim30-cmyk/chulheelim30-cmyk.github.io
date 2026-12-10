import sys,re
P='RANKLV_V1'
def apply(g):
    f=f'play/{g}/index.html'; s=open(f,encoding='utf-8').read()
    if P in s: print('skip',g); return
    adv = g=='pungnyeon'
    def rep(a,b,cnt=1):
        nonlocal s
        assert s.count(a)==cnt,(g,a[:60],s.count(a)); s=s.replace(a,b)
    # 1 kind 변수
    rep("scope = 'friend' /*RANKSCOPE_V152*/,","scope = 'friend' /*RANKSCOPE_V152*/, kind = 'score' /*"+P+"*/,")
    # 2 첫 탭 줄(친구/전체) 교체
    m=re.search(r'<div class="pr-tabs"><button data-scope="friend".*?🌏 전체</button></div>',s,re.S); assert m,g
    kindrow='' if adv else '<div class="pr-tabs"><button data-kind="score" class="${kind === \'score\' ? \'on\' : \'\'}">🏔 점수</button><button data-kind="lv" class="${kind === \'lv\' ? \'on\' : \'\'}">🗺 미션 레벨</button></div>'
    s=s[:m.start()]+kindrow+s[m.end():]
    # 기간 탭은 점수일 때만
    rep('</div><div class="pr-tabs"><button data-tab="week"','</div>${kind === \'lv\' ? \'\' : `<div class="pr-tabs"><button data-tab="week"') if False else None
    if not adv:
        i=s.index('<div class="pr-tabs"><button data-tab="week"'); j=s.index('</div>',i)+6
        seg=s[i:j]; s=s[:i]+"${kind === 'lv' ? '' : `"+seg+"`}"+s[j:]
    # 3 load rpc
    rep("await rpc('pung_friend_board', { p_game: game, p_period: want,","await rpc('pung_friend_board', { p_game: kind === 'lv' ? game + '_lv' : game, p_period: kind === 'lv' ? 'all' : want,")
    # 4 표시
    rep("<span class=\"s\">${fmt(r.score)}</span>${m && !r.me","<span class=\"s\">${kind === 'lv' ? lvTxt(r.score) : fmt(r.score)}</span>${m && !r.me")
    rep("${fmt(data.me.score)}점","${kind === 'lv' ? lvTxt(data.me.score) : fmt(data.me.score) + '점'}")
    rep("      function boardList() {","      const lvTxt = s => 'Lv.' + Math.floor(s / 1000) + ' ⭐' + (s % 1000);\n      function boardList() {")
    # 5 핸들러·링크
    rep("        card.querySelectorAll('[data-scope]')","        card.querySelectorAll('[data-kind]').forEach(b => b.onclick = () => { tap(); kind = b.dataset.kind; tab = kind === 'lv' ? 'all' : 'week'; load(); });\n        card.querySelectorAll('[data-scope]')")
    rep("        on('pr-close', close);","        on('pr-close', close);\n        on('pr-web', () => { window.open('https://pungnyeon.kr/#rank', '_blank'); });")
    rep('<div class="pr-acts">${m ?','<button class="pr-btn g" id="pr-web">🌏 전체 랭킹은 홈페이지에서 보기</button><div class="pr-acts">${m ?')
    # 6 제출 API
    if not adv:
        rep("    flush,\n","    flush,\n    /** 미션 레벨 기록(RANKLV_V1) */\n    async submitLv(score) { try { score = Math.floor(score); if (!(score > 0) || !me()) return; const gid = (global.JE && JE.gameId) + '_lv'; let run = null; try { const r = await rpc('pung_run', {}); run = (r && r.run) || null; } catch (e) {} if (!me()) return; await send(gid, score, 0, run); } catch (e) {} },\n")
        key='msn' if g=='blockpung' else 'mslv'
        rep(f"JE.store.set('{key}', d);",f"JE.store.set('{key}', d); try {{ if (window.PungRank && PungRank.submitLv) {{ let st = 0; for (const k in d.stars) st += d.stars[k] | 0; PungRank.submitLv((d.lv - 1) * 1000 + Math.min(st, 999)); }} }} catch (e) {{}} /*{P}*/")
    else: s=s.replace("/*RANKSCOPE_V152*/","/*RANKSCOPE_V152*/ /*"+P+"*/",1)
    open(f,'w',encoding='utf-8').write(s); print('ok',g)
for g in sys.argv[1:]: apply(g)
