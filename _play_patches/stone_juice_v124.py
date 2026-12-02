# 소원 돌탑 v124 (12-02 대표 '재미 요소, 이펙트 효과가 더 있어야'):
#  1) 소원 등불: 10단마다 소원을 빌면 탑 꼭대기에서 등불 6개가 하늘로 둥실 올라감(빌 때마다 쌓여서 하늘에 남음, 최대 24개)
#  2) 소원 빛기둥: 10단 순간 황금 빛기둥 + 금가루가 탑을 타고 올라감
#  3) 꾹 연속: 2연속부터 꾹 할 때마다 금빛 반짝 링이 커지고, 5연속부터 화면 가장자리 금빛
#  4) 최고 기록 1단 전: '최고까지 1단!' + 심장 쿵 + 살짝 슬로
#  5) 떨어지는 돌 뒤 속도선
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'JUICE_V124' in s: print('skip'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
# 1·2 소원 순간
rep("JE.sfx.coin(); } /*WISH_V2*/", """JE.sfx.coin(); wishFx(); } /*WISH_V2*/""")
rep("function fxStamp(", """function wishFx() { /*JUICE_V124*/
  const top = sy(towerTopY()), x = L.cx + topX();
  fxStamp('fx_beam', x, top - L.FW * 0.55, L.FW * 1.9, 1.4, { rise: true }); fxFlash(0.35, '255,226,140');
  for (let i = 0; i < 26; i++) addPart({ k: 'star', a: Math.random() * 6, x: x + (Math.random() - 0.5) * L.FW * 0.9, y: top + Math.random() * L.H * 0.45, vx: (Math.random() - 0.5) * 30, vy: -(160 + Math.random() * 220), r: 4 + Math.random() * 5, col: Math.random() < 0.5 ? '#ffd66b' : '#fff3b8', t: 0, life: 1.2 + Math.random() * 0.6 });
  const L2 = G.lanterns || (G.lanterns = []);
  for (let i = 0; i < 6; i++) L2.push({ x: x + (Math.random() - 0.5) * L.FW, y: top, vy: 26 + Math.random() * 22, ph: Math.random() * 6, s: 0.75 + Math.random() * 0.5, born: G.t + i * 0.18 });
  while (L2.length > 24) L2.shift();
  JE.audio.tone(784, 0.3, 'sine', 0.08, 1); JE.audio.tone(1175, 0.4, 'sine', 0.06, 1, 0.12); JE.audio.tone(1568, 0.5, 'triangle', 0.05, 1, 0.24);
}
function drawLanterns(c) {
  for (const q of (G.lanterns || [])) { if (G.t < q.born) continue;
    const a = Math.min(1, (G.t - q.born) * 2), x = q.x + Math.sin(G.t * 0.9 + q.ph) * 10, y = q.y, w = 14 * q.s, h = 18 * q.s;
    c.save(); c.globalAlpha = 0.9 * a; const g = c.createRadialGradient(x, y, 2, x, y, 34 * q.s); g.addColorStop(0, 'rgba(255,190,90,.55)'); g.addColorStop(1, 'rgba(255,190,90,0)'); c.fillStyle = g; c.beginPath(); c.arc(x, y, 34 * q.s, 0, Math.PI * 2); c.fill();
    c.fillStyle = '#ffb347'; JE.roundRect(c, x - w / 2, y - h / 2, w, h, 5 * q.s); c.fill(); c.fillStyle = '#fff1c2'; JE.roundRect(c, x - w * 0.25, y - h * 0.3, w * 0.5, h * 0.6, 3 * q.s); c.fill();
    c.fillStyle = '#c0582b'; c.fillRect(x - w * 0.55, y - h / 2 - 2, w * 1.1, 3); c.fillRect(x - w * 0.55, y + h / 2 - 1, w * 1.1, 3); c.restore(); }
}
function fxStamp(""")
# 등불 움직임 (화면 좌표로 천천히 위로, 화면 위에 닿으면 아래에서 다시 → 하늘에 계속 떠 있음)
rep("  JE.spring(G.sway, 0, dt, 38, 3.2);", """  JE.spring(G.sway, 0, dt, 38, 3.2);
  for (const q of (G.lanterns || [])) { if (G.t < q.born) continue; q.y -= q.vy * dt; if (q.y < L.top + 70) { q.y = L.H * (0.55 + Math.random() * 0.2); q.x = L.W * (0.1 + Math.random() * 0.8); q.vy = 14 + Math.random() * 12; } }""")
rep("  const zk = 1 + FX.zoom; c.save();", "  drawLanterns(c);\n  if (G.goldEdge > 0) { c.save(); c.globalAlpha = G.goldEdge; c.lineWidth = 16; c.strokeStyle = '#ffd66b'; c.shadowColor = '#ffcf4a'; c.shadowBlur = 30; c.strokeRect(0, 0, L.W, L.H); c.restore(); G.goldEdge = Math.max(0, G.goldEdge - 0.02); }\n  const zk = 1 + FX.zoom; c.save();")
# 3 꾹 연속
rep("    fxStamp('fx_stars', p.x, py - L.FH * 0.2, L.FW * 1.25, 0.55); /*FXSTAMP_V4: 방울·별 입자 대신*/\n",
    "    fxStamp('fx_stars', p.x, py - L.FH * 0.2, L.FW * (1.25 + Math.min(G.streak, 6) * 0.12), 0.55 + Math.min(G.streak, 6) * 0.05); /*FXSTAMP_V4*/\n    if (G.streak >= 2) { fxRing(p.x, py, '#ffd66b', L.FW * (0.9 + G.streak * 0.12), 8, 0.5); for (let i = 0; i < 6 + G.streak * 2; i++) addPart({ k: 'star', a: Math.random() * 6, x: p.x, y: py, vx: (Math.random() - 0.5) * 420, vy: -(120 + Math.random() * 260), r: 4 + Math.random() * 4, col: '#ffe27a', t: 0, life: 0.7 }); }\n    if (G.streak >= 5) G.goldEdge = 0.55;\n")
# 4 최고 기록 1단 전
rep("  if (G.bestH > 0 && G.floors.length === G.bestH + 1 && !G.passedBest) {", """  if (G.bestH > 2 && G.floors.length === G.bestH - 1 && !G.nearBest) { G.nearBest = true; fxPop('최고 기록까지 1단!', L.cx, L.H * 0.36, { big: 1, group: 'near', size: 34, c1: '#fff', c2: '#ff7a3d', life: 1.2 }); fxSlow(0.35, 0.45); JE.haptic('heavy'); try { JE.audio.tone(60, 0.18, 'sine', 0.35, 0.6); JE.audio.tone(60, 0.18, 'sine', 0.35, 0.6, 0.28); } catch (e) {} }
  if (G.bestH > 0 && G.floors.length === G.bestH + 1 && !G.passedBest) {""")
rep("Object.assign(G, { state: 'play', topple: null,", "Object.assign(G, { state: 'play', lanterns: [], goldEdge: 0, nearBest: false, topple: null,")
# 5 속도선
rep("  if (G.falling) drawFloor(c,", "  if (G.falling) { const fx0 = L.cx + G.falling.x, fy0 = sy(G.falling.y); c.save(); c.strokeStyle = 'rgba(255,255,255,.7)'; c.lineWidth = 2; c.lineCap = 'round'; for (let i = -2; i <= 2; i++) { const xx = fx0 + i * L.FW * 0.18, ln = 18 + Math.min(40, G.falling.vy / 40); c.beginPath(); c.moveTo(xx, fy0 - L.FW * 0.3 - ln); c.lineTo(xx, fy0 - L.FW * 0.3); c.stroke(); } c.restore(); }\n  if (G.falling) drawFloor(c,")
p.write_text(s, encoding='utf-8'); print('ok', p)
