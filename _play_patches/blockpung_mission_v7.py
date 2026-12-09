import sys,json
P='play/blockpung/index.html'
s=open(P,encoding='utf-8').read()
if 'MISSION_V7' in s: sys.exit('done')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
# 홈: 오늘의 미션 -> 미션 깨기
rep("${JE.kit.meta.homeExtra()}${(window.PungRank && PungRank.homeCTA)","${JE.kit.meta.homeExtra().replace(/<button data-pk=\"mis\">.*?<\\/button>/, `<button data-pk=\"msn\">미션 깨기 <b>Lv.${msLoad().lv}</b></button>`)}${(window.PungRank && PungRank.homeCTA)")
rep("  JE.kit.meta.bind({ el, close });\n  banner(true);","  JE.kit.meta.bind({ el, close });\n  const mb = el.querySelector('[data-pk=msn]'); if (mb) mb.onclick = e => { e.stopPropagation(); JE.sfx.tap && JE.sfx.tap(); close(); msMap(); };\n  banner(true);")
rep("if (a === 'resume') { close(); start(true); } else if (a === 'new') { close(); start(false); }","if (a === 'resume') { close(); MS.on = false; start(true); } else if (a === 'new') { close(); MS.on = false; start(false); }")
# 저장 막기, stuck/gameOver 가로채기
rep("function save() {","function save() { if (MS.on) return;")
rep("function stuck() {","function stuck() {\n  if (MS.on) { G.state = 'over-wait'; G.drag = null; SND.stuck(); msFail('판이 꽉 찼어요!'); return; }")
rep("function gameOver() {\n  G.state = 'over'; clearSave();","function gameOver() {\n  if (MS.on) { MS.on = false; G.state = 'home'; home(); msMap(); return; }\n  G.state = 'over'; clearSave();")
rep("  checkBest();\n  G.fill = G.board.reduce","  if (MS.on && msCheck()) return;\n  checkBest();\n  G.fill = G.board.reduce")
# 배지
rep("    badges.push({ t: '같은 색 줄 x2', fg: '#ff9ad5', sk: '#ff9ad5' });","    if (MS.on) { const [a, b] = msProg(MS.goal); badges.push({ t: `Lv.${MS.lv} ${msText(MS.goal)} ${a}/${b}`, fg: '#ffd534', sk: '#ffd534' }, { t: `남은 ${Math.max(0, msLeft())}번`, fg: msLeft() <= 4 ? '#ff6a86' : '#7ee0ff', sk: '#7ee0ff' }); } else\n    badges.push({ t: '같은 색 줄 x2', fg: '#ff9ad5', sk: '#ff9ad5' });")
code = r'''/* MISSION_V7 미션 깨기: 블록 N개 안에 목표 달성 (디저트풍 방식) */
var MS = { on: false, lv: 1, goal: null, limit: 0, done: false };
function msLoad() { const d = JE.store.get('msn', null); return d && d.lv ? d : { lv: 1, stars: {} }; }
function msGoal(n) {
  const k = (n - 1) % 3, i = Math.floor((n - 1) / 3);
  if (k === 0) { const S = Math.round((300 + 130 * n) / 50) * 50; return { type: 'score', S, limit: 16 + Math.floor(n * 0.9) }; }
  if (k === 1) { const L = 4 + i * 2; return { type: 'lines', L, limit: L * 3 + 7 }; }
  const C = Math.min(8, 3 + Math.floor(i / 2)); return { type: 'combo', C, limit: 16 + C * 3 + i };
}
function msText(g) { return g.type === 'score' ? `${g.S.toLocaleString()}점` : g.type === 'lines' ? `줄 ${g.L}개` : `콤보 x${g.C}`; }
function msProg(g) { return g.type === 'score' ? [Math.min(G.score, g.S), g.S] : g.type === 'lines' ? [Math.min(G.lines, g.L), g.L] : [Math.min(G.maxCombo, g.C), g.C]; }
function msLeft() { return MS.limit - G.placed; }
function msStars() { const r = msLeft() / MS.limit; return r >= 0.3 ? 3 : r >= 0.12 ? 2 : 1; }
function msCheck() {
  if (!MS.on || MS.done) return false;
  const [a, b] = msProg(MS.goal);
  if (a >= b) { msClear(); return true; }
  if (msLeft() <= 0) { G.state = 'over-wait'; msFail('블록을 다 썼어요!'); return true; }
  return false;
}
function msMap() {
  const d = msLoad(), cur = d.lv; let cells = '';
  for (let n = 1; n <= cur + 3; n++) { const st = d.stars[n] | 0, lock = n > cur;
    cells += `<div class="ms-c${lock ? ' lk' : ''}${n === cur ? ' now' : ''}" data-lv="${lock ? '' : n}"><b>${lock ? '🔒' : n}</b><i>${st ? '★'.repeat(st) + '☆'.repeat(3 - st) : (n === cur ? '도전!' : '')}</i></div>`; }
  const g = msGoal(cur);
  const css = `<style>.ms-g{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:10px 0 6px;max-height:44vh;overflow-y:auto}.ms-c{background:rgba(255,255,255,.08);border-radius:14px;padding:8px 0 6px;cursor:pointer}.ms-c.lk{opacity:.4}.ms-c.now{outline:2px solid #ffd534}.ms-c b{display:block;font-size:18px}.ms-c i{display:block;font-style:normal;font-size:11px;color:#ffd534;min-height:14px}.ms-goal{margin-top:6px}.ms-st{font-size:44px;color:#ffd534;letter-spacing:6px}.ms-st span{color:rgba(255,255,255,.25)}</style>`;
  const m = JE.ui.modal(`${css}<h2>미션 깨기</h2><div class="ms-g">${cells}</div><div class="ms-goal">Lv.${cur} · ${msText(g)}<br><small>블록 ${g.limit}개 안에</small></div>`, [
    { label: `Lv.${cur} 시작`, onClick: () => msStart(cur) },
    { label: '처음으로', cls: 'ghost', onClick: () => home() },
  ]);
  m.el.querySelectorAll('.ms-c[data-lv]').forEach(el => { const n = +el.dataset.lv; if (n && n !== cur) el.onclick = () => { m.close(); msStart(n); }; });
  const ne = m.el.querySelector('.ms-c.now'); if (ne && ne.scrollIntoView) setTimeout(() => ne.scrollIntoView({ block: 'center' }), 30);
}
function msStart(n) {
  const h = document.getElementById('bp-home'); if (h) h.remove();
  MS.on = true; MS.lv = n; MS.goal = msGoal(n); MS.limit = MS.goal.limit; MS.done = false;
  start(false); MS.on = true;
  fxPop(`Lv.${n}`, L.W / 2, L.by + L.bs / 2, { size: 40, c1: '#fff', c2: '#ffd534', life: 1.4, rot: 0 });
}
function msClear() {
  MS.done = true; G.state = 'over-wait'; JE.sfx.fanfare && JE.sfx.fanfare(); JE.haptic('success'); fxConfetti(70);
  const st = msStars(), d = msLoad(), n = MS.lv;
  d.stars[n] = Math.max(d.stars[n] | 0, st); if (n >= d.lv) d.lv = n + 1; JE.store.set('msn', d);
  JE.ui.modal(`<h2>Lv.${n} 클리어!</h2><div class="ms-st">${'★'.repeat(st)}<span>${'★'.repeat(3 - st)}</span></div><p>${msText(MS.goal)} 달성 · 블록 ${msLeft()}개 남김</p>`, [
    { label: '다음 레벨', onClick: () => msStart(n + 1) },
    { label: '레벨 지도', cls: 'ghost', onClick: () => { MS.on = false; home(); msMap(); } },
  ]);
}
function msFail(title) {
  MS.done = true; const [a, b] = msProg(MS.goal);
  JE.ui.modal(`<h2>${title}</h2><p>Lv.${MS.lv} · ${msText(MS.goal)}<br>${a.toLocaleString()} / ${b.toLocaleString()}</p>`, [
    { label: '다시 하기', onClick: () => msStart(MS.lv) },
    { label: '레벨 지도', cls: 'ghost', onClick: () => { MS.on = false; home(); msMap(); } },
  ]);
}
'''
rep("function home() { // STITCH_V4","/*MISSION_V7*/\n"+code+"function home() { // STITCH_V4")
open(P,'w',encoding='utf-8').write(s)
d=json.load(open('play/version.json')); d['v']+=1; json.dump(d,open('play/version.json','w')); print(d)
