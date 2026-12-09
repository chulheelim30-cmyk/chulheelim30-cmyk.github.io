#!/usr/bin/env python3
"""블락풍 재미 v2: 블록 '연출가'(deal director) + 지울 수 있는 블록 반짝 표시
- 판이 어느 정도 차면(22칸+) 70% 확률로 후보 세트 여러 개를 시뮬레이션해서 '연속 줄 지우기·판 비우기'가 가장 잘 되는 세트를 줌 (항상 3개 다 놓을 수 있는 세트만)
- 올 클리어 탐색 범위 30칸→38칸 이하, 탐색 시간 늘림. 거의 올 클리어(남은 6칸 이하)도 '아슬아슬' 알림
- 놓으면 바로 줄이 지워지는 블록에는 반짝 별 표시(다음 수가 보이게)
"""
import pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent / 'play/blockpung/index.html'; s = P.read_text(encoding='utf-8')
if 'DIRECTOR_V2' in s: print('already'); sys.exit(0)
def rep(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)

rep("function newTray() {", r"""/* DIRECTOR_V2 블록 연출가: 후보 세트를 가상으로 놓아 보고 연속 지우기가 많고 판이 가장 비는 세트를 고름 */
function evalSet(b0, cand) {
  let best = null;
  const cnt = nb => { let f = 0; for (const r of nb) for (const x of r) if (x) f++; return f; };
  for (const ord of PERMS3) {
    let beam = [{ nb: b0, clr: 0, lines: 0 }];
    for (const i of ord) { const sh = cand[i], next = [];
      for (const e of beam) for (let r = 0; r <= N - sh.h; r++) for (let c = 0; c <= N - sh.wd; c++) { if (!fits(e.nb, sh, r, c)) continue;
        const a = boardAfter(e.nb, sh, r, c), f = cnt(a.nb);
        next.push({ nb: a.nb, clr: e.clr + (a.lines ? 1 : 0), lines: e.lines + a.lines, f, v: (e.clr + (a.lines ? 1 : 0)) * 90 + (e.lines + a.lines) * 40 - f * 4 }); }
      if (!next.length) { beam = null; break; }
      next.sort((x, y) => y.v - x.v); beam = next.slice(0, 4);
    }
    if (!beam) continue;
    const e = beam[0]; if (!best || e.v > best.v) best = e;
  }
  return best;
}
function directSet(b, dif, early, prev, fill) {
  const b0 = b.map(r => r.map(x => !!x)), t0 = performance.now(); let top = null;
  for (let t = 0; t < 40 && performance.now() - t0 < 110; t++) {
    const ban = new Set(), cand = [];
    if (t % 2 === 0) { const g = SHAPES.filter(x => clearsLine(b0, x)); if (g.length) { const x = g[Math.floor(Math.random() * g.length)]; cand.push(x); ban.add(x.id); } }
    while (cand.length < 3) { const x = pickShape(dif, ban, early); cand.push(x); ban.add(x.id); }
    if (cand.filter(x => prev.includes(x.id)).length >= 2) continue;
    if (!setSolvable(b0, cand)) continue;
    const e = evalSet(b0, cand); if (!e) continue;
    const v = e.v + Math.random() * 25;
    if (!top || v > top.v) top = { v, set: cand, clr: e.clr, f: e.f };
  }
  return top;
}
function newTray() {""")
rep("  if (fill > 0 && fill <= 30) { ac = findAllClear(b);", "  if (fill > 0 && fill <= 38) { ac = findAllClear(b);")
rep("for (let t = 0; t < 200 && performance.now() - t0 < 180; t++) {", "for (let t = 0; t < 260 && performance.now() - t0 < 220; t++) {")
rep("  for (let tries = 0; tries < 40 && !set; tries++) {\n    const ban = new Set(), cand = [];",
    """  if (!set && fill >= 22 && Math.random() < 0.7) { const d = directSet(b, dif, early, prev, fill); if (d) { set = d.set; G.dirClr = d.clr; if (d.f <= 6 && d.f > 0 && G.state === 'play') G.nearAC = true; } } // DIRECTOR_V2
  for (let tries = 0; tries < 40 && !set; tries++) {
    const ban = new Set(), cand = [];""")
# 반짝 표시: 트레이 그리기에서 지울 수 있는 블록에 별
rep("      if (rotOk) { c.font = `700 18px ${JE.FONT}`;", """      if (ok0 && pc.hitK !== G.placed + ':' + G.score) { pc.hitK = G.placed + ':' + G.score; pc.hit = clearsLine(G.board, pc.sh); } // DIRECTOR_V2 놓으면 줄이 지워지는 블록
      if (ok0 && pc.hit) { const tw = 0.6 + 0.4 * Math.sin(G.t * 7 + i * 2); c.save(); c.translate(sr.x + sr.w - 14, sr.y + 16); c.rotate(G.t * 1.2); c.fillStyle = `rgba(255,214,60,${0.6 + tw * 0.4})`; c.strokeStyle = BC.ink; c.lineWidth = 2; star5(c, 8 + tw * 3); c.stroke(); c.fill(); c.restore(); }
      if (rotOk) { c.font = `700 18px ${JE.FONT}`;""")
# 올 클리어 탐색: 큰 블록도 후보에 넣고, 줄을 지우는 블록을 더 자주 후보로
rep("const pool = SHAPES.filter(x => x.cells.length <= 6), hit = pool.filter(x => clearsLine(b0, x)), pick = a => a[Math.floor(Math.random() * a.length)];", "const pool = SHAPES.filter(x => x.cells.length <= 9), hit = pool.filter(x => clearsLine(b0, x)), pick = a => a[Math.floor(Math.random() * a.length)];")
rep("const cand = t % 2 && hit.length ? [pick(hit), pick(pool), pick(pool)] : [pick(pool), pick(pool), pick(pool)];", "const cand = t % 3 && hit.length ? [pick(hit), t % 3 === 2 ? pick(hit) : pick(pool), pick(pool)] : [pick(pool), pick(pool), pick(pool)];")
# 거의 올 클리어 알림 (새 세트가 나올 때)
rep("  G.trayPop = [0, 0, 0];\n  G.tray.forEach((_, i) => { G.trayPop[i] = -i * 0.06; });", "  G.trayPop = [0, 0, 0];\n  G.tray.forEach((_, i) => { G.trayPop[i] = -i * 0.06; });\n  if (G.nearAC && !G.acPlan && G.state === 'play') { G.nearAC = false; fxPop('거의 다 비웠어요!', L.W / 2, L.by - 14, { size: 22, c1: '#fff', c2: '#7ee0ff', life: 1.4, burst: null }); } else G.nearAC = false; // DIRECTOR_V2")
P.write_text(s, encoding='utf-8'); print('OK')
