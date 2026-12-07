#!/usr/bin/env python3
"""블락풍 v1 발전: 특수 젤리(폭탄·줄 지우개·무지개) + 콤보 연출 키우기 + 올 클리어 큰 장면
- 특수 젤리: 블록 한 칸이 특수 젤리. 그 칸이 줄과 함께 지워질 때 터짐(연쇄 가능)
  폭탄=3x3, 줄 지우개=지워진 줄의 직각 줄, 무지개=판에서 가장 많은 색 전부
  선물: 2줄 이상 한 번에 지우거나 콤보 4·7·10..에 도달하면 다음 세트에 1개, 그 외 평소 14%
- 콤보: 3+ 판 테두리 오라, 단계 이름(쫀득→말랑→탱글→풍년 대폭발), 반짝 파문
- 올 클리어: 화면 어둡게 + 큰 글자 + 파문 3겹 + 풍년이
"""
import pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent / 'play/blockpung/index.html'; s = P.read_text(encoding='utf-8')
if 'SPECIAL_V1' in s: print('already'); sys.exit(0)
def rep(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)

# 1) 특수 젤리 그림 + drawCube 연결
rep("function drawCube(c, x, y, s, col, o = {}) {", r"""/* SPECIAL_V1 특수 젤리 */
const SPN = { bomb: '폭탄 젤리', line: '줄 지우개', rainbow: '무지개 젤리' }, SPC = { bomb: 1, line: 2, rainbow: 3 }, SPK = [null, 'bomb', 'line', 'rainbow'];
function spGlyph(c, s, sp) {
  const t = (typeof G !== 'undefined' ? G.t : 0), pu = 0.5 + 0.5 * Math.sin(t * 5), R = s * 0.27;
  c.save(); c.lineJoin = 'round'; c.lineCap = 'round';
  c.shadowColor = sp === 'bomb' ? 'rgba(255,170,60,.95)' : sp === 'line' ? 'rgba(120,220,255,.95)' : 'rgba(255,255,255,.95)'; c.shadowBlur = s * (0.22 + 0.18 * pu);
  c.strokeStyle = `rgba(255,255,255,${0.55 + 0.4 * pu})`; c.lineWidth = Math.max(2, s * 0.06); c.beginPath(); c.arc(0, 0, s * 0.44, 0, Math.PI * 2); c.stroke();
  c.shadowBlur = 0;
  if (sp === 'bomb') {
    c.fillStyle = '#2b2233'; c.beginPath(); c.arc(0, s * 0.04, R, 0, Math.PI * 2); c.fill(); c.lineWidth = Math.max(1.5, s * 0.045); c.strokeStyle = BC.ink; c.stroke();
    c.fillStyle = 'rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(-R * 0.4, -R * 0.35, R * 0.3, R * 0.18, -0.6, 0, Math.PI * 2); c.fill();
    c.strokeStyle = '#8a5a2b'; c.lineWidth = Math.max(2, s * 0.05); c.beginPath(); c.moveTo(R * 0.4, -R * 0.7); c.quadraticCurveTo(R * 0.9, -R * 1.2, R * 0.55, -R * 1.5); c.stroke();
    c.fillStyle = pu > 0.5 ? '#ffd23f' : '#ff7a2d'; c.save(); c.translate(R * 0.55, -R * 1.5); c.rotate(t * 6); star5(c, s * (0.1 + 0.05 * pu)); c.fill(); c.restore();
  } else if (sp === 'line') {
    c.fillStyle = '#fffdf6'; c.beginPath(); c.arc(0, 0, R * 1.05, 0, Math.PI * 2); c.fill(); c.lineWidth = Math.max(1.5, s * 0.045); c.strokeStyle = BC.ink; c.stroke();
    c.strokeStyle = '#1f86c4'; c.fillStyle = '#1f86c4'; c.lineWidth = Math.max(2, s * 0.06);
    const a = R * 0.78, h = R * 0.3;
    c.beginPath(); c.moveTo(-a, 0); c.lineTo(a, 0); c.moveTo(0, -a); c.lineTo(0, a); c.stroke();
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { c.beginPath(); c.moveTo(dx * a, dy * a); c.lineTo(dx * (a - h) - dy * h, dy * (a - h) + dx * h); c.lineTo(dx * (a - h) + dy * h, dy * (a - h) - dx * h); c.closePath(); c.fill(); }
  } else {
    const g = c.createLinearGradient(-R, -R, R, R); COLORS.forEach((col, i) => g.addColorStop(i / 5, col));
    c.fillStyle = g; c.beginPath(); c.arc(0, 0, R * 1.05, 0, Math.PI * 2); c.fill(); c.lineWidth = Math.max(1.5, s * 0.045); c.strokeStyle = BC.ink; c.stroke();
    c.fillStyle = 'rgba(255,255,255,.9)'; c.save(); c.rotate(t * 2); star5(c, R * 0.6); c.fill(); c.restore();
  }
  c.restore();
}
function drawCube(c, x, y, s, col, o = {}) {""")
rep("""    if (o.gray) { c.globalAlpha = (o.alpha == null ? 1 : o.alpha) * o.gray * 0.8; c.fillStyle = '#d8d0c0'; rr(c, -s / 2, -s / 2, s, s, s * 0.24); c.fill(); }
    c.restore(); return;""", """    if (o.gray) { c.globalAlpha = (o.alpha == null ? 1 : o.alpha) * o.gray * 0.8; c.fillStyle = '#d8d0c0'; rr(c, -s / 2, -s / 2, s, s, s * 0.24); c.fill(); }
    if (o.sp) spGlyph(c, s, o.sp);
    c.restore(); return;""")
rep("""  if (o.gray) { c.globalAlpha = (o.alpha == null ? 1 : o.alpha) * o.gray; c.fillStyle = '#26332f'; rr(c, -s / 2, -s / 2, s, s, s * 0.29); c.fill(); }
  c.restore();
}""", """  if (o.gray) { c.globalAlpha = (o.alpha == null ? 1 : o.alpha) * o.gray; c.fillStyle = '#26332f'; rr(c, -s / 2, -s / 2, s, s, s * 0.29); c.fill(); }
  if (o.sp) spGlyph(c, s, o.sp);
  c.restore();
}""")

# 2) 놓기: 칸에 sp 저장, 터짐 확장
rep("G.board[gr + r][gc + c] = { col: pc.col, face: k === pc.face, sq: { v: 0.6, vel: 0 }, gray: 0 };",
    "G.board[gr + r][gc + c] = { col: pc.col, face: k === pc.face && !pc.sp, sp: k === pc.face && pc.sp || null, sq: { v: 0.6, vel: 0 }, gray: 0 };")
rep("""    const pts = clearScore(lines.length, nSame, G.combo);""", """    const lineKeys = new Set(kill.keys()), extra = spExpand(kill, rows, cols, cx, cy); // SPECIAL_V1
    const pts = clearScore(lines.length, nSame, G.combo) + extra * 15;""")
rep("""      FX.dying.push({ x, y, col: cell.col, face: cell.face, t: 0, delay: dist * 0.03, burst: false });
      G.board[r][c] = null;""", """      FX.dying.push({ x, y, col: cell.col, face: cell.face, sp: cell.sp, t: 0, delay: dist * 0.03, burst: false });
      G.board[r][c] = null;""")
rep("""    // 11-26 역전: 판이 거의 찬 위기""", """    if (extra) fxPop(`+${extra * 15}`, L.W / 2, py + 60, { size: 26, c1: '#fff', c2: '#7ee0ff', delay: 0.25, life: 0.9, burst: null });
    comboFx(lines.length, G.combo, cx, cy); // SPECIAL_V1
    if (lines.length >= 2 || (G.combo >= 4 && (G.combo - 4) % 3 === 0)) G.spPending = true;
    // 11-26 역전: 판이 거의 찬 위기""")
# 올 클리어 큰 장면
rep("""      fxPop('+1000', L.W / 2, L.by + L.bs * 0.32 + 56, { size: 34, c1: '#fff', c2: '#ffd23f', life: 1.6, delay: 0.35 });""",
    """      fxPop('+1000', L.W / 2, L.by + L.bs * 0.32 + 56, { size: 34, c1: '#fff', c2: '#ffd23f', life: 1.6, delay: 0.35 });
      FX.big = { t: 0, text: '올 클리어!' }; for (let q = 0; q < 3; q++) fxRing(L.W / 2, L.by + L.bs / 2, COLORS[q * 2], L.bs * 0.5, 14, 0.9 + q * 0.2); fxStars(L.W / 2, L.by + L.bs / 2, 40, '#fff6b0');
      if (JE.sketch) FX.pungi = { t: 0, say: '대풍년!!', mood: 'love' }; // SPECIAL_V1""")

# 3) 터짐 확장 + 콤보 연출 함수 (place 앞)
rep("function place(i, gr, gc) {", r"""/* SPECIAL_V1: 지워지는 칸(kill) 중 특수 젤리를 찾아 연쇄로 더 지움. 반환: 추가로 지운 칸 수 */
function spExpand(kill, rows, cols, cx, cy) {
  let extra = 0; const q = [], seen = new Set();
  const add = (r, c, fromX, fromY, tag) => {
    if (r < 0 || c < 0 || r >= N || c >= N) return; const key = r * N + c; if (kill.has(key)) return;
    const cell = G.board[r][c]; if (!cell) return;
    kill.set(key, [r, c]); extra++; q.push([r, c]);
    cell._d = Math.hypot(cellX(c) - fromX, cellY(r) - fromY) / L.p + 0.25;
  };
  for (const [key, [r, c]] of kill) { const cell = G.board[r][c]; if (cell && cell.sp) q.push([r, c]); }
  let guard = 0;
  while (q.length && guard++ < 40) {
    const [r, c] = q.shift(); if (seen.has(r * N + c)) continue; seen.add(r * N + c);
    const cell = G.board[r][c]; if (!cell || !cell.sp) continue;
    const x = cellX(c), y = cellY(r), sz = cs(), mx = x + sz / 2, my = y + sz / 2, before = extra;
    const base = (cell._d || 0) * 0.03;
    if (cell.sp === 'bomb') {
      for (let dr = -1; dr <= 1; dr++) for (let dc = -1; dc <= 1; dc++) add(r + dr, c + dc, x, y);
      fxRing(mx, my, '#ff9a4d', L.p * 1.4, 14, 0.5); fxRing(mx, my, '#ffd23f', L.p * 0.9, 8, 0.4); fxStars(mx, my, 14, '#ffd23f'); fxDrops(mx, my, '#ff9a4d', 14, 520); fxFlash(0.3, '255,170,60'); JE.shake.add(10);
    } else if (cell.sp === 'line') {
      const rowHit = rows.includes(r), colHit = cols.includes(c);
      if (!rowHit) { for (let k = 0; k < N; k++) add(r, k, x, y); G.glowLines.push({ k: 'r', i: r, t: 0 }); }
      if (!colHit) { for (let k = 0; k < N; k++) add(k, c, x, y); G.glowLines.push({ k: 'c', i: c, t: 0 }); }
      fxRing(mx, my, '#7ee0ff', L.p * 1.1, 10, 0.45); fxStars(mx, my, 10, '#bff0ff'); fxFlash(0.22, '126,224,255'); JE.shake.add(8);
    } else if (cell.sp === 'rainbow') {
      const cnt = {}; for (let rr2 = 0; rr2 < N; rr2++) for (let cc = 0; cc < N; cc++) { const o = G.board[rr2][cc]; if (o && !kill.has(rr2 * N + cc)) cnt[o.col] = (cnt[o.col] || 0) + 1; }
      let best = null, bn = 0; for (const k in cnt) if (cnt[k] > bn) { bn = cnt[k]; best = k; }
      if (best) for (let rr2 = 0; rr2 < N; rr2++) for (let cc = 0; cc < N; cc++) { const o = G.board[rr2][cc]; if (o && o.col === best) { add(rr2, cc, x, y); fxStars(cellX(cc) + sz / 2, cellY(rr2) + sz / 2, 2, '#fff'); } }
      fxRing(mx, my, '#ff9ad5', L.p * 1.6, 12, 0.6); fxFlash(0.35, best ? RGB(best) : '255,255,255'); fxStars(mx, my, 16, '#fff6b0'); JE.shake.add(8);
    }
    fxPop(SPN[cell.sp] + '!', mx, my - L.p * 0.9, { size: 24, rainbow: cell.sp === 'rainbow', c1: '#fff', c2: '#ffd23f', life: 0.9, delay: 0.05 + base, burst: null });
    if (extra > before) SND.sweep && setTimeout(() => SND.same(), 40);
  }
  for (const [, [r, c]] of kill) { const cell = G.board[r][c]; if (cell) delete cell._d; }
  return extra;
}
/* SPECIAL_V1: 콤보 단계 연출 */
const COMBO_NAMES = [[10, '풍년 대폭발!', '#ff4d6d'], [7, '탱글탱글!', '#ff9a4d'], [5, '말랑말랑!', '#ffc93a'], [3, '쫀득쫀득!', '#3ec5ff']];
function comboFx(nLines, combo, cx, cy) {
  const tier = COMBO_NAMES.find(t => combo >= t[0]); if (!tier) return;
  const mx = L.bx + L.bs / 2, my = L.by + L.bs / 2;
  fxRing(mx, my, tier[2], L.bs * 0.4, 10 + Math.min(combo, 10), 0.6);
  if (combo >= 5) { fxStars(mx, my, 10 + combo * 2, '#fff6b0'); fxConfetti(Math.min(70, combo * 6)); }
  if (combo >= 7) JE.shake.add(8);
  if (combo === tier[0] || combo >= 10) fxPop(tier[1], L.W / 2, L.by + L.bs * 0.5, { size: 40 + Math.min(combo, 12), c1: '#fff', c2: tier[2], life: 1.1, delay: 0.12, wobble: true, rot: -0.04 });
  G.comboAura = 1;
}
function place(i, gr, gc) {""")

# 4) 새 세트에 특수 젤리 선물
rep("""  G.tray = set.map((s, i) => ({ sh: s, col: cols[i], face: Math.floor(Math.random() * s.cells.length) }));""",
    """  G.tray = set.map((s, i) => ({ sh: s, col: cols[i], face: Math.floor(Math.random() * s.cells.length) }));
  // SPECIAL_V1 특수 젤리 선물 (올 클리어 계획 세트에는 안 줌)
  if (!G.acPlan && ((G.placed || 0) >= 6) && (G.spPending || Math.random() < 0.14)) {
    G.spPending = false; const pc = G.tray[Math.floor(Math.random() * 3)], rr0 = Math.random();
    pc.sp = rr0 < 0.4 ? 'bomb' : rr0 < 0.8 ? 'line' : 'rainbow';
    if (!JE.store.get('spSeen', 0)) { JE.store.set('spSeen', 1); setTimeout(() => JE.ui.toast('특수 젤리가 나왔어요! 그 칸이 줄과 함께 지워지면 펑!'), 700); }
  }""")
# revive: 특수 없음 (이미 sp 없음)

# 5) 저장/불러오기
rep("G.board.map(r => r.map(x => x ? [COLORS.indexOf(x.col), x.face ? 1 : 0] : 0)), t: G.tray.map(x => x ? [SHAPES.indexOf(x.sh), COLORS.indexOf(x.col), x.face, x.rot ? 1 : 0, x.rot && x.sh0 ? SHAPES.indexOf(x.sh0) : -1] : 0)",
    "G.board.map(r => r.map(x => x ? [COLORS.indexOf(x.col), x.face ? 1 : 0, SPC[x.sp] || 0] : 0)), t: G.tray.map(x => x ? [SHAPES.indexOf(x.sh), COLORS.indexOf(x.col), x.face, x.rot ? 1 : 0, x.rot && x.sh0 ? SHAPES.indexOf(x.sh0) : -1, SPC[x.sp] || 0] : 0)")
rep("G.board = sv.b.map(r => r.map(x => x ? { col: COLORS[x[0]], face: !!x[1], sq: { v: 1, vel: 0 }, gray: 0 } : null));",
    "G.board = sv.b.map(r => r.map(x => x ? { col: COLORS[x[0]], face: !!x[1], sp: SPK[x[2] || 0], sq: { v: 1, vel: 0 }, gray: 0 } : null));")
rep("x[3] && x[4] >= 0 ? SHAPES[x[4]] : null } : null);", "x[3] && x[4] >= 0 ? SHAPES[x[4]] : null, sp: SPK[x[5] || 0] } : null);")
rep("Object.assign(G, { board: emptyBoard(),", "Object.assign(G, { spPending: false, comboAura: 0, board: emptyBoard(),")
rep("FX.parts = []; FX.pops = []; FX.rings = []; FX.dying = []; FX.flash = 0;", "FX.parts = []; FX.pops = []; FX.rings = []; FX.dying = []; FX.flash = 0; FX.big = null;")

# 6) 렌더
rep("const v = x.sq.v; drawCube(c, cellX(col), cellY(r), s, x.col, { face: x.face, sx: 2 - v, sy: v, gray: x.gray });",
    "const v = x.sq.v; drawCube(c, cellX(col), cellY(r), s, x.col, { face: x.face, sp: x.sp, sx: 2 - v, sy: v, gray: x.gray });")
rep("if (t < 0) { drawCube(c, dd.x, dd.y, s, dd.col, { face: dd.face }); continue; }", "if (t < 0) { drawCube(c, dd.x, dd.y, s, dd.col, { face: dd.face, sp: dd.sp }); continue; }")
rep("drawCube(c, dd.x, dd.y, s, dd.col, { face: dd.face, scale: Math.max(0, sc), alpha: 1 - k * 0.5, rot: k * 0.4 });",
    "drawCube(c, dd.x, dd.y, s, dd.col, { face: dd.face, sp: dd.sp, scale: Math.max(0, sc), alpha: 1 - k * 0.5, rot: k * 0.4 });")
rep("pc.sh.cells.forEach(([r, col], k) => drawCube(c, ox + col * tp + tp * 0.04, oy + r * tp + bob, tp * 0.92, pc.col, { face: k === pc.face, scale:",
    "pc.sh.cells.forEach(([r, col], k) => drawCube(c, ox + col * tp + tp * 0.04, oy + r * tp + bob, tp * 0.92, pc.col, { face: k === pc.face && !pc.sp, sp: k === pc.face && pc.sp, scale:")
rep("drawCube(c, o.x + col * o.p, o.y + r * o.p, ps, pc.col, { face: k === pc.face, alpha: d.snap ? 1 : 0.92 })",
    "drawCube(c, o.x + col * o.p, o.y + r * o.p, ps, pc.col, { face: k === pc.face && !pc.sp, sp: k === pc.face && pc.sp, alpha: d.snap ? 1 : 0.92 })")
# 콤보 오라: 칸 그리기 직전
rep("  for (let r = 0; r < N; r++) for (let col = 0; col < N; col++) {\n    const x = G.board[r][col]; if (!x) continue;",
    """  if (G.combo >= 3 && G.state === 'play') { // SPECIAL_V1 콤보 오라: 판 테두리
    const tier = COMBO_NAMES.find(t => G.combo >= t[0]) || COMBO_NAMES[3], pu = 0.5 + 0.5 * Math.sin(G.t * 6);
    c.save(); c.shadowColor = tier[2]; c.shadowBlur = 14 + pu * 16 + Math.min(G.combo, 10) * 2; c.strokeStyle = tier[2]; c.globalAlpha = 0.55 + pu * 0.3; c.lineWidth = 3 + Math.min(G.combo, 10) * 0.4;
    rr(c, L.bx - 4, L.by - 4, L.bs + 8, L.bs + 8, 14); c.stroke(); c.restore();
  }
  for (let r = 0; r < N; r++) for (let col = 0; col < N; col++) {
    const x = G.board[r][col]; if (!x) continue;""")
# 올 클리어 큰 장면 렌더 (마지막 번쩍임 직전) + 업데이트
rep("  if (FX.flash > 0) { c.fillStyle = `rgba(${FX.flashCol},${FX.flash * 0.45})`; c.fillRect(0, 0, W, H); }", """  if (FX.big) { // SPECIAL_V1 올 클리어 큰 장면
    const q = FX.big.t, k = q / 2.2, a = k < 0.12 ? k / 0.12 : k > 0.8 ? (1 - k) / 0.2 : 1, sc = q < 0.4 ? JE.ease.outBack(q / 0.4) : 1 + Math.sin(q * 5) * 0.03;
    c.save(); c.fillStyle = `rgba(30,18,40,${0.45 * a})`; c.fillRect(0, 0, W, H);
    c.globalAlpha = a; c.translate(W / 2, L.by + L.bs * 0.42); c.scale(sc, sc); c.rotate(-0.05);
    const fs = Math.min(W * 0.17, 80); c.font = `900 ${fs}px ${JE.FONT}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = fs * 0.22; c.strokeStyle = BC.ink; c.strokeText(FX.big.text, 0, 0);
    const w = c.measureText(FX.big.text).width, g = c.createLinearGradient(-w / 2, 0, w / 2, 0); COLORS.forEach((col, i) => g.addColorStop(i / 5, col)); c.fillStyle = g; c.fillText(FX.big.text, 0, 0);
    c.restore();
  }
  if (FX.flash > 0) { c.fillStyle = `rgba(${FX.flashCol},${FX.flash * 0.45})`; c.fillRect(0, 0, W, H); }""")
rep("  if (FX.pungi) { FX.pungi.t += dt; if (FX.pungi.t > 2) FX.pungi = null; }", "  if (FX.pungi) { FX.pungi.t += dt; if (FX.pungi.t > 2) FX.pungi = null; }\n  if (FX.big) { FX.big.t += dt; if (FX.big.t > 2.2) FX.big = null; }")
rep("""      fxPop('올 클리어!', L.W / 2, L.by + L.bs * 0.32, { size: 52, rainbow: true, life: 1.8, delay: 0.2 });
""", '')  # 큰 장면과 겹치는 옛 글자 제거
P.write_text(s, encoding='utf-8'); print('OK')
