import sys,json
GAMES=sys.argv[1:]
OLD='<button data-pk="mis">오늘의 미션 <b>${M.doneCount()}/3</b></button><button data-pk="games">다른 게임 <b>${M.stampCount()}/10</b></button></div>'
LV=r'''/*LEVELS_V1 미션 깨기: 한 판에 목표 달성(게임별 미션 목록으로 레벨 생성)*/
  M.lvLoad = () => { const d = JE.store.get('mslv', null); return d && d.lv ? d : { lv: 1, stars: {} }; };
  M.lvGoal = function (n) {
    if (!M.cfg) M.setup({});
    const pool = M.cfg.pool.filter(p => p.k !== 'plays'), L = pool.length, p = pool[(n - 1) % L], r = Math.floor((n - 1) / L);
    const base = p.mode === 'day' ? p.goals[0] * 0.4 : p.goals[0];
    let g = base * (1 + 0.45 * r + 0.1 * (n - 1) / L);
    g = g >= 200 ? Math.round(g / 50) * 50 : g >= 20 ? Math.round(g / 5) * 5 : Math.max(1, Math.ceil(g));
    return { k: p.k, n: g, t: p.t.replace('오늘 ', '한 판에 ').replace('{n}', g.toLocaleString()) };
  };
  M.openLevels = function (home) {
    M.css(); const d = M.lvLoad(), cur = d.lv; let cells = '';
    for (let n = 1; n <= cur + 3; n++) { const st = d.stars[n] | 0, lock = n > cur;
      cells += `<div class="lv-c${lock ? ' lk' : ''}${n === cur ? ' now' : ''}" data-lv="${lock ? '' : n}"><b>${lock ? '🔒' : n}</b><i>${st ? '★'.repeat(st) + '☆'.repeat(3 - st) : (n === cur ? '도전!' : '')}</i></div>`; }
    const g = M.lvGoal(cur);
    const css = `<style>.lv-g{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:10px 0 6px;max-height:42vh;overflow-y:auto;-webkit-overflow-scrolling:touch}.lv-c{background:rgba(127,127,127,.16);border-radius:14px;padding:8px 0 6px;cursor:pointer}.lv-c.lk{opacity:.4}.lv-c.now{outline:2px solid #F5B400}.lv-c b{display:block;font-size:18px}.lv-c i{display:block;font-style:normal;font-size:11px;color:#E0A100;min-height:14px}.lv-goal{margin-top:6px}</style>`;
    const go = n => { M.run = { lv: n, goal: M.lvGoal(n) }; try { home && home.close && home.close(); } catch (e) {} if (K._F) K._F.start(); setTimeout(() => JE.ui.toast('Lv.' + n + ' · ' + M.run.goal.t, 3200), 400); };
    const m = JE.ui.modal(`${css}<h2>미션 깨기</h2><div class="lv-g">${cells}</div><div class="lv-goal">Lv.${cur} · <b>${g.t}</b></div>`, [
      { label: `Lv.${cur} 시작`, onClick: () => go(cur) }, { label: '닫기', cls: 'ghost' }]);
    m.el.querySelectorAll('.lv-c[data-lv]').forEach(el => { const n = +el.dataset.lv; if (n && n !== cur) el.onclick = () => { m.close(); go(n); }; });
    const ne = m.el.querySelector('.lv-c.now'); if (ne && ne.scrollIntoView) setTimeout(() => ne.scrollIntoView({ block: 'center' }), 30);
  };
'''
for g in GAMES:
    P=f'play/{g}/index.html'; s=open(P,encoding='utf-8').read()
    if 'LEVELS_V1' in s: print(g,'skip'); continue
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(g,a[:50],s.count(a)); s=s.replace(a,b)
    own = 'MISSION_V139' in s
    newbtn = '' if own else '<button data-pk="msn">미션 깨기 <b>Lv.${M.lvLoad().lv}</b></button>'
    rep(OLD, newbtn+'<button data-pk="games">다른 게임</button></div>')
    # M.run 초기화(홈이 보일 때)
    rep("  M.homeExtra = function () {\n    M.css(); M.load();","  M.homeExtra = function () {\n    M.css(); M.load(); M.run = null;")
    rep("      if (b.dataset.pk === 'mis') {\n        M.openMissions();","      if (b.dataset.pk === 'msn') { M.openLevels(modal); return; }\n      if (b.dataset.pk === 'mis') {\n        M.openMissions();")
    rep("    const F = { state: 'home', continued: 0, o };","    const F = { state: 'home', continued: 0, o }; K._F = F;")
    # 정의 삽입
    rep("  M.homeExtra = function () {",LV+"  M.homeExtra = function () {")
    # endRun 판정
    rep("    const newly = [];\n    for (const m of M.d.list) {","    const newly = [];\n    M.lvRes = null;\n    if (M.run) { const R = M.run, v = Number(st[R.goal.k]) || 0, ok = v >= R.goal.n, stars = !ok ? 0 : v >= R.goal.n * 2 ? 3 : v >= R.goal.n * 1.4 ? 2 : 1; M.run = null; M.lvRes = { lv: R.lv, ok, stars, v, goal: R.goal };\n      if (ok) { const d = M.lvLoad(); d.stars[R.lv] = Math.max(d.stars[R.lv] | 0, stars); if (R.lv >= d.lv) d.lv = R.lv + 1; JE.store.set('mslv', d); } }\n    for (const m of M.d.list) {")
    # 결과: 일일 목록 대신 레벨 결과
    rep("    return `<ul class=\"pk-mis\">${M.d.list.map(m => misLI(m, { isNew: isNew(m) })).join('')}</ul>\n","    const lr = M.lvRes, lvLine = lr ? (lr.ok ? `<p class=\"pg-tip\"><b>Lv.${lr.lv} 클리어!</b> ${'★'.repeat(lr.stars)}${'☆'.repeat(3 - lr.stars)}<br>${lr.goal.t}</p>` : `<p class=\"pg-tip\"><b>Lv.${lr.lv} 아쉬워요!</b><br>${lr.goal.t} (이번 ${Math.round(lr.v).toLocaleString()})</p>`) : '';\n    return `${lvLine}\n")
    open(P,'w',encoding='utf-8').write(s); print(g,'ok')
