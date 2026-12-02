# 소원 돌탑 v118 (12-02 대표: '눈코입 안 달려도 되고 실제 돌 느낌', '실패했을 때 킹받는 장면, 탑이 쓰러진다던지')
#  - 돌 얼굴(눈·코·입·땀방울) 없앰
#  - 무너질 때: 돌이 따로 날아가던 것 → 위쪽 탑이 한 덩어리로 기우뚱 천천히 넘어가다가 바닥에 '쿵' 하고 흩어짐
#  - 쿵 한 뒤 킹받는 한마디(랜덤) + 맨 위 돌 하나는 혼자 멀쩡히 서 있음
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'TOPPLE_V118' in s: print('skip'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
rep("    jellyFace(c, w, h, mood, fl.idx); /*STONEFACE_V1*/\n", "")
rep("  fxStamp('fx_chips', L.cx, sy(towerTopY()) + L.FH, L.FW * 1.3, 1.0, { fall: true }); /*FXSTAMP_V4*/\n", "")
rep("    if (mood === 'worried') { c.fillStyle = 'rgba(120,200,255,.9)';", "    if (false && mood === 'worried') { c.fillStyle = 'rgba(120,200,255,.9)';")
# 무너짐: 한 덩어리로 넘어감
rep("""  fxPop('와르르!', L.cx, L.H * 0.32, { big: 1, group: 'crash', size: 60, c1: '#ffd1da', c2: '#ff3d6a', wobble: true, life: 1.4 });
  const lean = Math.sign(G.floors[G.floors.length - 1].x - (at > 0 ? G.floors[at - 1].x : 0)) || 1;
  const fall = G.floors.splice(Math.max(0, at));
  fall.forEach((fl, k) => fxDrops(L.cx + fl.x, sy((at + k) * L.FH + L.FH / 2), JELLY[fl.type].color, 10, 520));
  fall.forEach((fl, k) => G.debris.push({ ...fl, wy: (at + k) * L.FH, vx: lean * (60 + k * 25 + Math.random() * 40), vy: 40 + Math.random() * 60, rot: 0, vr: lean * (0.8 + Math.random() * 1.2) }));
""", """  const lean = Math.sign(G.floors[G.floors.length - 1].x - (at > 0 ? G.floors[at - 1].x : 0)) || 1;
  at = Math.max(0, Math.min(at, G.floors.length - 3)); // 적어도 위 3개는 같이 넘어가게 (탑이 쓰러지는 느낌)
  const fall = G.floors.splice(at);
  const baseX = at > 0 ? G.floors[at - 1].x : 0, half = (at > 0 ? L.FW : L.BW) / 2;
  G.topple = { lean, ang: 0, angV: 0.35, px: baseX + lean * half, pwy: at * L.FH, at, stones: fall.map((fl, k) => ({ ...fl, wy: (at + k) * L.FH })) }; /*TOPPLE_V118*/
  G.overTimer = -9; // 넘어가는 동안은 결과로 안 넘어감
""")
# 업데이트: 넘어가는 각도 → 쿵 → 흩어짐 + 킹받는 한마디
rep("  if (G.state === 'collapse') {\n", """  if (G.state === 'collapse' && G.topple) { const T = G.topple; T.angV += 2.6 * dt; T.ang += T.angV * dt;
    if (T.ang > 1.25) { // 쿵
      const n = T.stones.length, ca = Math.cos(T.ang * T.lean), sa = Math.sin(T.ang * T.lean);
      T.stones.forEach((fl, k) => { const rx = fl.x - T.px, ry = fl.wy + L.FH / 2 - T.pwy, x = T.px + rx * ca + ry * sa, wy = T.pwy - rx * sa + ry * ca;
        if (k === n - 1 && n > 1) G.debris.push({ ...fl, x: T.px + T.lean * (L.FW * 0.9 + n * L.FH * 0.9), wy: 0, vx: 0, vy: 0, rot: 0, vr: 0, still: 1 }); // 맨 위 돌은 혼자 멀쩡히 착지
        else G.debris.push({ ...fl, x, wy: Math.max(0, wy - L.FH / 2), vx: T.lean * (80 + Math.random() * 120), vy: -(120 + Math.random() * 160), rot: T.ang * T.lean, vr: T.lean * (Math.random() * 3) }); });
      G.topple = null; G.overTimer = 0; JE.shake.add(26); JE.haptic('heavy'); SND.crash();
      fxStamp('fx_chips', L.cx + T.px, sy(0) - 10, L.FW * 1.6, 1.0, { fall: true });
      const KING = ['탑: 나 먼저 누울게', '아… 딱 하나만 더였는데', '방금 거 실화?', '돌이 삐졌어요', '바람 탓 아님', '소원은 다음 기회에~', '중력: ㅋ'];
      fxPop('와르르!', L.cx, L.H * 0.3, { big: 1, group: 'crash', size: 60, c1: '#ffd1da', c2: '#ff3d6a', wobble: true, life: 1.6 });
      fxPop(KING[Math.floor(Math.random() * KING.length)], L.cx, L.H * 0.3 + 58, { big: 1, group: 'crash', size: 28, c1: '#ffffff', c2: '#6b5a4e', wobble: true, life: 1.8 });
    }
  }
  if (G.state === 'collapse') {
""")
rep("    G.debris.forEach(d => { d.vy -= 1400 * dt * -1; d.wy -= d.vy * dt; d.x += d.vx * dt; d.rot += d.vr * dt; });",
    "    G.debris.forEach(d => { if (d.still) return; d.vy += 1400 * dt; d.wy -= d.vy * dt; d.x += d.vx * dt; d.rot += d.vr * dt; if (d.wy < 0) { d.wy = 0; d.vy *= -0.25; d.vx *= 0.6; d.vr *= 0.5; } });")
rep("    if (G.overTimer > 1.3) afterCollapse();", "    if (G.overTimer > 2.2) afterCollapse();")
# 그리기: 넘어가는 탑
rep("  G.debris.forEach(d => drawFloor(c, d, L.cx + d.x, sy(d.wy), { rot: d.rot }));",
    """  G.debris.forEach(d => drawFloor(c, d, L.cx + d.x, sy(d.wy), { rot: d.rot || 0.0001 }));
  if (G.topple) { const T = G.topple; c.save(); c.translate(L.cx + T.px, sy(T.pwy)); c.rotate(T.ang * T.lean);
    T.stones.forEach(fl => drawFloor(c, fl, fl.x - T.px, -(fl.wy - T.pwy), { rot: 0.0001 })); c.restore(); }""")
rep("Object.assign(G, { state: 'play', floors: [], debris: [],", "Object.assign(G, { state: 'play', topple: null, floors: [], debris: [],")
p.write_text(s, encoding='utf-8'); print('ok', p)
