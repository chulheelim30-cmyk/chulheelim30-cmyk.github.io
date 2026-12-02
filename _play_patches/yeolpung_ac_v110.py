# 열풍 v110 (12-02 대표 'A+C'): 게임 규칙·시간·점수는 그대로, 화면만
#  A 짝꿍 색: 합이 10인 짝(1·9, 2·8, 3·7, 4·6)은 같은 색, 5는 5끼리. 칸 안쪽도 옅게 물들여 짝이 한눈에.
#    누르고 있는 동안 '바로 옆에서 10을 채워 주는 칸'이 살짝 빛남
#  C 터질 때 연출: 이은 순서대로 톡톡 커지며 사라짐 + 가운데 '10' 도장 한 번 + 시간 게이지로 빛 알갱이.
#    겹치던 노란 동그라미·'+1.4초' 글자·작은 콤보 글자는 뺌 (화면 정신없음 방지, 12-02 대표 의견)
# 사용: python3 yeolpung_ac_v110.py <index.html>
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'YEOL_AC_V110' in s: print('skip', p); sys.exit()
def rep(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
# A) 짝꿍 색
rep("const TILE_ART = ['', 'tile_a', 'tile_b', 'tile_c', 'tile_d', 'tile_h', 'tile_e', 'tile_f', 'tile_g', 'tile_k']; // 11-23 Gemini 손그림 테두리 (숫자는 코드가 씀)\n",
    "const TILE_ART0 = ['', 'tile_a', 'tile_b', 'tile_c', 'tile_d', 'tile_h', 'tile_e', 'tile_f', 'tile_g', 'tile_k']; // 11-23 Gemini 손그림 테두리 (숫자는 코드가 씀)\n"
    "// YEOL_AC_V110 짝꿍 색: 1·9 분홍, 2·8 주황, 3·7 노랑, 4·6 파랑, 5 보라 (원래 1·2·3·6·9번 색과 테두리 그림을 짝에 나눠 씀)\n"
    "const PAIR_OF = [0, 1, 2, 3, 6, 9, 6, 3, 2, 1];\n"
    "const COLORS0 = COLORS.slice(); for (let v = 1; v <= 9; v++) COLORS[v] = COLORS0[PAIR_OF[v]];\n"
    "const TILE_ART = TILE_ART0.map((a, v) => v ? TILE_ART0[PAIR_OF[v]] : a);\n"
    "const POPS = []; // C) 터질 때 연출 조각들\n")
# 칸 안쪽 옅은 물들이기 + 10 채워 주는 이웃 빛 (그리기 직후)
rep("    JE.jelly(c, p.x, p.y + cell.oy, size * scale, size * scale, COLORS[cell.v], { sx, sy, label: cell.v, glow: sel && sum === 10 ? 1 : (inHint(x, y) ? 0.5 : 0), art: TILE_ART[cell.v] });\n",
    "    const near = d && !sel && sum < 10 && cell.v === 10 - sum && adj(d.path[d.path.length - 1], { x, y }); // YEOL_AC_V110\n"
    "    if (near) scale *= 1.04 + Math.sin(t * 10) * 0.03;\n"
    "    JE.jelly(c, p.x, p.y + cell.oy, size * scale, size * scale, COLORS[cell.v], { sx, sy, label: cell.v, glow: sel && sum === 10 ? 1 : (near ? 0.8 : inHint(x, y) ? 0.5 : 0), art: TILE_ART[cell.v] });\n"
    "    c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = near ? 0.6 : 0.32; c.fillStyle = COLORS[cell.v]; JE.roundRect(c, p.x - size * scale * 0.38, p.y + cell.oy - size * scale * 0.38, size * scale * 0.76, size * scale * 0.76, size * 0.2); c.fill(); c.restore(); // 흰 안쪽만 물듦, 숫자는 그대로 진하게\n")
# C) 터질 때: 칸 유령이 순서대로 커지며 사라짐 + 10 도장 + 게이지로 빛 알갱이
rep("  kill.forEach(k => {\n    const x = Math.floor(k / 100), y = k % 100, c = G.grid[x][y], p = cellCenter(x, y);\n    JE.fx.burst(p.x, p.y, COLORS[c.v], c.bomb ? 22 : 10, c.bomb ? 380 : 240);\n",
    "  const order = path.map(q => q.x * 100 + q.y); kill.forEach(k => { if (!order.includes(k)) order.push(k); }); // YEOL_AC_V110 이은 순서대로\n"
    "  kill.forEach(k => {\n    const x = Math.floor(k / 100), y = k % 100, c = G.grid[x][y], p = cellCenter(x, y), i = order.indexOf(k);\n"
    "    POPS.push({ k: 'ghost', x: p.x, y: p.y + c.oy, v: c.v, t: -i * 0.045, life: 0.26 });\n"
    "    setTimeout(() => JE.fx.burst(p.x, p.y, COLORS[c.v], c.bomb ? 18 : 6, c.bomb ? 340 : 200), i * 45);\n")
rep("  JE.fx.ring(cp.x, cp.y, '#ffd23f', L.cell * (1 + Math.min(n, 6) * 0.25));\n  JE.fx.text(cp.x, cp.y, '+' + gained, '#ffd23f', 30);\n",
    "  const lastT = Math.min(n, 8) * 0.045; // YEOL_AC_V110 10 도장(마지막 칸이 터질 때 한 번) + 점수는 도장 아래 작게\n"
    "  POPS.push({ k: 'ten', x: cp.x, y: cp.y, t: -lastT, life: 0.6, pts: gained, big: n >= BOMB_MIN || G.combo >= 2 });\n"
    "  { const gp = gaugePos(), gx = gp.x + gp.w * clamp(G.time / MAX_TIME, 0, 1); for (let i = 0; i < Math.min(8, 3 + n); i++) POPS.push({ k: 'spark', x0: cp.x + (i % 3 - 1) * 10, y0: cp.y, x1: gx - 4, y1: gp.y + 6, t: -lastT - i * 0.03, life: 0.45 }); }\n")
rep("    JE.fx.text(clamp(gx, 60, JE.W - 60), gp.y + 30, add > 0.05 ? `+${add.toFixed(1)}초` : '시간 가득!', '#36d6a0', 20); }\n",
    "    if (add <= 0.05) JE.fx.text(clamp(gx, 60, JE.W - 60), gp.y + 30, '시간 가득!', '#36d6a0', 18); } // YEOL_AC_V110 '+1.4초' 글자 대신 빛 알갱이\n")
rep("  if (G.combo > 0) JE.fx.text(cp.x, cp.y - 34, `${G.combo + 1} 콤보! x${mult}`, '#7ee0ff', 22);\n",
    "  // YEOL_AC_V110 작은 콤보 글자는 뺌 (4콤보부터 큰 글자 한 번, 위쪽 '콤보 x' 표시는 그대로)\n")
rep("  if ((G.combo >= 3 || n >= 6) && JE.sketch && JE.sketch.peek) JE.sketch.peek(G.combo >= 5 ? 'love' : 'cheer');\n", "  // YEOL_AC_V110 고양이 말풍선 끔\n")
# 업데이트·그리기
rep("  G.gaugeFlash = Math.max(0, G.gaugeFlash - dt * 2.5);\n",
    "  G.gaugeFlash = Math.max(0, G.gaugeFlash - dt * 2.5);\n  for (const q of POPS) q.t += dt; for (let i = POPS.length - 1; i >= 0; i--) if (POPS[i].t >= POPS[i].life) POPS.splice(i, 1); // YEOL_AC_V110\n")
DRAW = r"""
  // YEOL_AC_V110 터질 때 연출
  for (const q of POPS) {
    if (q.k === 'ghost') { // 칸이 톡: 살짝 커졌다가 사라짐 (차례 전엔 제자리에 그대로)
      const k = Math.max(0, q.t / q.life), s0 = L.cell * 0.84 * (q.t < 0 ? 1 : 1 + 0.4 * Math.sin(Math.min(1, k * 1.6) * Math.PI / 2)), h = s0 / 2;
      c.save(); c.globalAlpha = q.t < 0 ? 1 : 1 - k * k; c.translate(q.x, q.y);
      c.fillStyle = COLORS[q.v]; c.strokeStyle = JE.brand.C.deep; c.lineWidth = 3; JE.roundRect(c, -h, -h, s0, s0, s0 * 0.28); c.fill(); c.stroke();
      c.fillStyle = 'rgba(255,255,255,.85)'; JE.roundRect(c, -h * 0.72, -h * 0.72, s0 * 0.72, s0 * 0.72, s0 * 0.2); c.fill();
      c.fillStyle = JE.brand.C.ink; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `900 ${Math.round(s0 * 0.5)}px ${JE.FONT}`; c.fillText(q.v, 0, 2);
      c.restore(); continue; }
    if (q.t < 0) continue;
    const k = q.t / q.life;
    if (q.k === 'spark') { const e = k * k * (3 - 2 * k), x = q.x0 + (q.x1 - q.x0) * e, y = q.y0 + (q.y1 - q.y0) * e - Math.sin(k * Math.PI) * 40; c.save(); c.globalAlpha = 0.9; c.fillStyle = '#36d6a0'; c.shadowColor = '#36d6a0'; c.shadowBlur = 10; c.beginPath(); c.arc(x, y, 5 * (1 - k * 0.5), 0, Math.PI * 2); c.fill(); c.restore(); }
    else if (q.k === 'ten') {
      const r = L.cell * (q.big ? 0.95 : 0.78) * (k < 0.25 ? 0.6 + k / 0.25 * 0.55 : 1.15 - (k - 0.25) * 0.2), al = k < 0.6 ? 1 : (1 - k) / 0.4;
      c.save(); c.globalAlpha = al; c.translate(q.x, q.y - k * 18); c.rotate(-0.12);
      c.fillStyle = '#ffd23f'; c.strokeStyle = JE.brand.C.deep; c.lineWidth = 4; c.beginPath(); c.arc(0, 0, r, 0, Math.PI * 2); c.fill(); c.stroke();
      c.strokeStyle = 'rgba(255,255,255,.8)'; c.lineWidth = 2.5; c.setLineDash([5, 5]); c.beginPath(); c.arc(0, 0, r * 0.8, 0, Math.PI * 2); c.stroke(); c.setLineDash([]);
      c.fillStyle = JE.brand.C.ink; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `900 ${Math.round(r * 0.95)}px ${JE.FONT}`; c.fillText('10', 0, 2);
      c.rotate(0.12); c.font = `900 18px ${JE.FONT}`; c.lineWidth = 4; c.strokeStyle = JE.brand.C.deep; c.strokeText('+' + q.pts, 0, r + 16); c.fillStyle = '#fff'; c.fillText('+' + q.pts, 0, r + 16);
      c.restore();
    }
  }
"""
rep("  // HUD = 풍년 공통: 상단 띠(BEST · 점수 · 일시정지) + 시간 게이지, 하단 트레이\n", DRAW + "  // HUD = 풍년 공통: 상단 띠(BEST · 점수 · 일시정지) + 시간 게이지, 하단 트레이\n")
rep("  c.fillText('젤리를 이어 그어서 합이 10이면 톡! (대각선도 OK)', JE.W / 2, ty + 20);\n", "  c.fillText('같은 색 둘이면 10! 이어 그어서 톡 (5는 5끼리)', JE.W / 2, ty + 20); // YEOL_AC_V110\n")
rep("합이 <b style=\"color:#ffd23f\">10</b>이면 톡! 터뜨리면 <b style=\"color:#36d6a0\">시간 +</b><br>",
    "합이 <b style=\"color:#ffd23f\">10</b>이면 톡! <b>같은 색 둘 = 10</b><br>터뜨리면 <b style=\"color:#36d6a0\">시간 +</b>, ")
p.write_text(s, encoding='utf-8'); print('ok', p)
