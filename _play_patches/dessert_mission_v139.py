"""v139 디저트풍 '미션 깨기' 모드 (12/03 대표: 미션 깨기 + 최고 점수 두 모드, 디저트풍부터)
- 홈: [미션 깨기 · Lv.N] (주) / [최고 점수 도전] / 랭킹
- 레벨은 공식으로 자동 생성(손으로 안 만듦). 3가지 목표가 번갈아: 디저트 만들기 / 합체 N번 / 점수 N점
  기준값은 자동 플레이 3판 측정(12/03): 4단계≈10번, 5≈20, 6≈30~40, 7≈40~80, 8≈60~140, 9≈100~180번 / 합체≈떨어뜨리기×0.75
- 떨어뜨리기 횟수 제한. 남은 횟수로 별 1~3개. 진행·별은 기기에 저장(JE.store 'msn')
- 광고: 레벨 2개 깰 때마다 '다음 레벨' 전(2분 간격 규칙 공통) 전면 / 실패하면 '광고 보고 +5번'(레벨 도전마다 1번) /
        쟁반 꽉 차면 '광고 보고 이어하기'(기존 revive)
- 미션 모드 점수는 최고 기록·랭킹·오늘의 미션에 안 들어감
- 스위치: MISSION_ON=false 로 바꾸면 미션 버튼이 사라지고 예전 홈으로"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'play/dessertpung/index.html')
t = p.read_text(encoding='utf-8')
if 'MISSION_V139' in t: print('이미 적용'); sys.exit()

BLOCK = r'''
/* ---------------- 미션 깨기 모드 (MISSION_V139) ---------------- */
var MISSION_ON = true;
var MS = { on: false, lv: 1, goal: null, limit: 0, bonus: 0, adUsed: false, clears: 0, done: false };
var MS_BASE = { 4: 12, 5: 22, 6: 36, 7: 60, 8: 105, 9: 160, 10: 230 };
function msLoad() { const d = JE.store.get('msn', null); return d && d.lv ? d : { lv: 1, stars: {} }; }
function msSave(d) { JE.store.set('msn', d); }
function msGoal(n) {
  const k = (n - 1) % 3, i = Math.floor((n - 1) / 3);
  if (k === 0) { const T = Math.min(10, 4 + Math.floor(i / 2)); const slack = i % 2 === 0 ? 1.5 : 1.25; return { type: 'tier', T, limit: Math.ceil(MS_BASE[T] * slack) }; }
  if (k === 1) { const M = 8 + i * 4; return { type: 'merge', M, limit: Math.ceil(M / 0.75 * (1.45 - Math.min(0.35, i * 0.03))) }; }
  const D = 15 + i * 5; return { type: 'score', S: Math.round(8 * D * D / 100) * 100, limit: Math.ceil(D * (1.4 - Math.min(0.3, i * 0.03))) };
}
function msText(g, short) {
  if (g.type === 'tier') return short ? `${TT[g.T].n} 만들기` : `<b>${TT[g.T].n}</b> 만들기`;
  if (g.type === 'merge') return short ? `합체 ${g.M}번` : `합체 <b>${g.M}번</b> 하기`;
  return short ? `${g.S.toLocaleString()}점` : `<b>${g.S.toLocaleString()}점</b> 내기`;
}
function msProg(g) {
  if (g.type === 'tier') return [Math.min(G.maxLv, g.T), g.T];
  if (g.type === 'merge') return [Math.min(G.merges, g.M), g.M];
  return [Math.min(Math.round(G.score), g.S), g.S];
}
function msMet(g) { const [a, b] = msProg(g); return a >= b; }
function msLeft() { return MS.limit + MS.bonus - (G.drops | 0); }
function msStars() { const r = msLeft() / MS.limit; return r >= 0.35 ? 3 : r >= 0.15 ? 2 : 1; }
function msCss() { if (document.getElementById('ms-css')) return; const s = document.createElement('style'); s.id = 'ms-css'; s.textContent = '.je-card .ms-st{font-size:48px!important;line-height:1.1;color:#F5B400!important;letter-spacing:6px;margin:6px 0 2px}.je-card .ms-st span{color:#E9DFD2!important}'; document.head.appendChild(s); }
function msHomeButtons(F) {
  if (!MISSION_ON) return [];
  const d = msLoad();
  return [{ label: `미션 깨기 <small style="opacity:.85">· Lv.${d.lv}</small>`, onClick: () => msMap() }];
}
function msMap() {
  const d = msLoad(), cur = d.lv, from = Math.max(1, cur - 5), to = from + 11;
  let cells = '';
  for (let n = from; n <= to; n++) {
    const s = d.stars[n] | 0, lock = n > cur, now = n === cur;
    cells += `<div class="ms-c${lock ? ' lk' : ''}${now ? ' now' : ''}" data-lv="${lock ? '' : n}"><b>${lock ? '🔒' : n}</b><i>${s ? '★'.repeat(s) + '☆'.repeat(3 - s) : (now ? '도전!' : '')}</i></div>`;
  }
  const g = msGoal(cur);
  const css = `<style>.ms-g{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:10px 0 6px}.ms-c{background:#F6EEE3;border-radius:14px;padding:8px 0 6px;cursor:pointer}.ms-c b{display:block;font-size:18px;font-weight:900;color:#4A3B33}.ms-c i{display:block;font-style:normal;font-size:11px;color:#E0A100;min-height:14px;letter-spacing:-1px}.ms-c.now{background:#F27A9B}.ms-c.now b,.ms-c.now i{color:#fff}.ms-c.lk{opacity:.45;cursor:default}.ms-goal{background:#FFF6EA;border-radius:14px;padding:10px;margin-top:6px;font-size:15px;color:#4A3B33}</style>`;
  const m = JE.ui.modal(`${css}<h2>미션 깨기</h2><div class="ms-g">${cells}</div><div class="ms-goal">Lv.${cur} · ${msText(g)}<br><small>떨어뜨리기 ${g.limit}번 안에</small></div>`, [
    { label: `Lv.${cur} 시작`, onClick: () => msStart(cur) },
    { label: '처음으로', cls: 'ghost', onClick: () => F.home() },
  ]);
  m.el.querySelectorAll('.ms-c[data-lv]').forEach(el => { const n = +el.dataset.lv; if (n && n !== cur) el.onclick = () => { m.close(); msStart(n); }; });
}
function msStart(n) {
  MS.on = true; MS.lv = n; MS.goal = msGoal(n); MS.limit = MS.goal.limit; MS.bonus = 0; MS.adUsed = false; MS.done = false;
  F.start();
  K.pop(`Lv.${n}`, L.W / 2, L.by + L.bh * 0.32, { size: 40, life: 1.6 });
  K.pop(`${msText(MS.goal, true)} · ${MS.limit}번 안에`, L.W / 2, L.by + L.bh * 0.32 + 44, { size: 22, life: 1.8, c1: '#fff', c2: '#F27A9B' });
}
function msBadges() {
  const [a, b] = msProg(MS.goal), left = msLeft();
  const pr = MS.goal.type === 'tier' ? (G.maxLv >= MS.goal.T ? '완료!' : `지금 ${TT[G.maxLv].n}`) : `${a.toLocaleString()}/${b.toLocaleString()}`;
  return [{ t: `Lv.${MS.lv} ${msText(MS.goal, true)} · ${pr}`, fg: BC.pink }, { t: `남은 ${Math.max(0, left)}번`, fg: left <= 5 ? '#ff5d7a' : BC.soda }];
}
function msAfter() { // 떨어뜨리기·포크가 끝날 때마다
  if (!MS.on || MS.done || !F.playing()) return false;
  if (msMet(MS.goal)) { msClear(); return true; }
  if (msLeft() <= 0) { msFail('떨어뜨리기를 다 썼어요'); return true; }
  return false;
}
function msClear() {
  MS.done = true; F.state = 'clear'; MS.clears++;
  const stars = msStars(), d = msLoad(), n = MS.lv;
  d.stars[n] = Math.max(d.stars[n] | 0, stars); if (n >= d.lv) d.lv = n + 1; msSave(d);
  msCss(); JE.sfx.fanfare(); JE.haptic('success'); K.confetti(90);
  const due = MS.clears % 2 === 0 && (Date.now() - K.ad.lastInter) / 1000 >= K.AD.MIN_GAP;
  setTimeout(() => {
    JE.ui.modal(`<h2>Lv.${n} 클리어!</h2><div class="ms-st">${'★'.repeat(stars)}<span>${'★'.repeat(3 - stars)}</span></div><p>남은 떨어뜨리기 ${Math.max(0, msLeft())}번 · ${Math.round(G.score).toLocaleString()}점</p>`, [
      { label: due ? '다음 레벨 <small style="opacity:.7">(광고 후 시작)</small>' : '다음 레벨', onClick: async () => { if (due) await K.showInter(); msStart(n + 1); } },
      { label: stars < 3 ? '다시 하기 (별 더 받기)' : '다시 하기', cls: 'ghost', onClick: () => msStart(n) },
      { label: '레벨 지도', cls: 'ghost', onClick: () => { MS.on = false; msMap(); } },
    ]);
  }, 900);
}
function msFail(title) {
  MS.done = true; F.state = 'fail'; JE.haptic('error'); JE.sfx.over && JE.sfx.over();
  const [a, b] = msProg(MS.goal), full = title.indexOf('꽉') >= 0;
  const left = MS.goal.type === 'tier' ? `목표: ${TT[MS.goal.T].n} (지금 ${TT[G.maxLv].n})` : `${a.toLocaleString()} / ${b.toLocaleString()}`;
  setTimeout(() => {
    const btns = [];
    if (full) btns.push({ label: '광고 보고 이어하기', cls: 'ad', onClick: async () => { if (await JE.ads.rewarded('continue')) { MS.done = false; F.state = 'play'; JE.sfx.coin(); revive(); } else msFail(title); } });
    else if (!MS.adUsed) btns.push({ label: '광고 보고 +5번', cls: 'ad', onClick: async () => { if (await JE.ads.rewarded('moves')) { MS.adUsed = true; MS.bonus += 5; MS.done = false; F.state = 'play'; JE.sfx.coin(); K.pop('+5번!', L.W / 2, L.by + L.bh * 0.4, { size: 34 }); } else msFail(title); } });
    btns.push({ label: '다시 하기', onClick: () => msStart(MS.lv) });
    btns.push({ label: '레벨 지도', cls: 'ghost', onClick: () => { MS.on = false; msMap(); } });
    JE.ui.modal(`<h2>${title}</h2><p>Lv.${MS.lv} · ${msText(MS.goal)}<br>${left}</p>`, btns);
  }, 700);
}
(function () { // 미션 중 '그만하기'는 기록 없이 지도로
  const over0 = F.over;
  F.over = function () { if (MS.on) { MS.on = false; F.state = 'home'; msMap(); return; } return over0.apply(this, arguments); };
  const home0 = F.home;
  F.home = function () { MS.on = false; return home0.apply(this, arguments); };
})();
'''

R = [
 # 엔진: 홈 버튼 앞쪽에 미션 버튼, 시작 버튼 이름 바꾸기
 ("const btns = [{ label: '시작하기', onClick: () => F.start() }];",
  "const btns = [...(o.homeTop ? o.homeTop(F) : []), { label: o.startLabel ? o.startLabel() : '시작하기', cls: o.homeTop && o.homeTop(F).length ? 'alt' : '', onClick: () => F.start() }]; /*MISSION_V139*/"),
 ("  onStart: () => reset(),\n",
  "  onStart: () => reset(),\n  homeTop: F => msHomeButtons(F), startLabel: () => (MISSION_ON ? '최고 점수 도전' : '시작하기'),\n"),
 # 떨어뜨리기·포크 끝난 뒤 미션 판정 (꽉 참 판정보다 먼저)
 ("  G.busy = false;\n  if (F.playing() && G.g[0].every(x => x)) F.fail('쟁반이 꽉 찼어요!', 0.8);\n}\n",
  "  G.busy = false;\n  if (msAfter()) return;\n  if (F.playing() && G.g[0].every(x => x)) { if (MS.on) msFail('쟁반이 꽉 찼어요!'); else F.fail('쟁반이 꽉 찼어요!', 0.8); }\n}\n"),
 # HUD
 ("K.badges(c, [{ t: `최고 ${TT[G.maxLv].n}`, fg: colOf(G.maxLv) === 'rainbow' ? BC.pink : colOf(G.maxLv) }, { t: `합체 ${G.merges}`, fg: BC.soda }], K.rowY() + 24);",
  "K.badges(c, MS.on ? msBadges() : [{ t: `최고 ${TT[G.maxLv].n}`, fg: colOf(G.maxLv) === 'rainbow' ? BC.pink : colOf(G.maxLv) }, { t: `합체 ${G.merges}`, fg: BC.soda }], K.rowY() + 24);"),
 # 블록 넣기 (입력 앞)
 ("/* ---------------- 입력 ---------------- */\nconst FORK_AD_MAX", BLOCK + "\n/* ---------------- 입력 ---------------- */\nconst FORK_AD_MAX"),
]
for a, b in R:
    n = t.count(a)
    if n != (2 if a.startswith('  G.busy = false;') else 1): print('찾기 실패', n, repr(a[:80])); sys.exit(1)
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8'); print('ok', p)
