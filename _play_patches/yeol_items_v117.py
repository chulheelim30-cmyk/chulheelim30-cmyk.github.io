# 열풍 v117 (12-02 대표 '아이템 좋다, 중간중간 몇 개 더'): 말랑폭탄 말고 아이템 2개 추가
#  - 시계 칸: 터뜨리면 시간 +5초 (판에 1개까지, 새로 떨어지는 칸에 가끔)
#  - 번개 칸: 터뜨리면 그 가로줄 전체가 싹 (판에 1개까지)
#  숫자·짝꿍 색은 그대로라 규칙(합 10)은 같음. 오늘의 판은 같은 씨앗(G.rng)으로 나와서 공정함
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'YEOL_ITEMS_V117' in s: print('skip'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep("  const total = kill.size;\n", """  let bolts = 0, clocks = 0; /*YEOL_ITEMS_V117*/
  for (const k of [...kill]) { const c = G.grid[Math.floor(k / 100)][k % 100]; if (c && c.item === 'bolt') { bolts++; const yy = k % 100; for (let xx = 0; xx < COLS; xx++) if (G.grid[xx][yy]) kill.add(key(xx, yy)); } }
  kill.forEach(k => { const c = G.grid[Math.floor(k / 100)][k % 100]; if (c && c.item === 'clock') clocks++; });
  const total = kill.size;
""")
rep("  if (bombHit.length) { JE.sfx.boom();", """  if (clocks) { const ca = Math.min(5 * clocks, MAX_TIME - G.time); G.time += ca; G.timeGained += ca; G.gaugeFlash = 1; if (JE.kit) JE.kit.pop(ca > 0 ? `+${Math.round(ca)}초!` : '시간 가득!', cp.x, cp.y - 46, { size: 30, c1: '#e9fff6', c2: '#20b483', life: 0.9, peek: false }); JE.sfx.coin && JE.sfx.coin(); }
  if (bolts) { if (JE.kit) JE.kit.pop('번개! 한 줄 싹', JE.W / 2, L.by - 6, { size: 30, c1: '#fff8cf', c2: '#f5b400', life: 0.9, peek: false }); JE.shake.add(8); JE.haptic('heavy'); }
  if (bombHit.length) { JE.sfx.boom();""")
rep("  ensureSolvable(fresh);\n  setTimeout(() => JE.sfx.land(), 260);\n", """  ensureSolvable(fresh);
  if (fresh.length && G.state === 'play') { // YEOL_ITEMS_V117 가끔 아이템 칸
    const has = k => G.grid.some(col => col.some(c => c && c.item === k)), r = G.rng(), pickC = () => fresh[Math.floor(G.rng() * fresh.length)];
    if (r < 0.10 && !has('clock')) { const c = pickC(); c.item = 'clock'; c.pop = 1; }
    else if (r < 0.17 && !has('bolt')) { const c = pickC(); c.item = 'bolt'; c.pop = 1; }
  }
  setTimeout(() => JE.sfx.land(), 260);
""")
rep("  }\n  c.restore();\n\n  // 선택 줄", """    if (cell.item) { // YEOL_ITEMS_V117 아이템 표시: 오른쪽 위 작은 배지
      const bx = p.x + size * 0.34 * scale, by = p.y + cell.oy - size * 0.34 * scale, br = size * 0.25;
      c.save(); c.translate(bx, by); c.rotate(Math.sin(t * 6) * 0.12);
      c.fillStyle = cell.item === 'clock' ? '#36d6a0' : '#ffc21a'; c.strokeStyle = '#4A3A33'; c.lineWidth = 2;
      c.beginPath(); c.arc(0, 0, br, 0, Math.PI * 2); c.fill(); c.stroke();
      c.strokeStyle = '#fff'; c.fillStyle = '#fff'; c.lineWidth = 2; c.lineCap = 'round';
      if (cell.item === 'clock') { c.beginPath(); c.arc(0, 0, br * 0.62, 0, Math.PI * 2); c.stroke(); c.beginPath(); c.moveTo(0, 0); c.lineTo(0, -br * 0.42); c.moveTo(0, 0); c.lineTo(br * 0.32, br * 0.12); c.stroke(); }
      else { c.beginPath(); c.moveTo(br * 0.15, -br * 0.7); c.lineTo(-br * 0.4, br * 0.1); c.lineTo(-br * 0.02, br * 0.1); c.lineTo(-br * 0.18, br * 0.72); c.lineTo(br * 0.42, -br * 0.12); c.lineTo(br * 0.04, -br * 0.12); c.closePath(); c.fill(); }
      c.restore();
    }
  }
  c.restore();

  // 선택 줄""")
rep("5개 이상 이으면 <b style=\"color:#ff6b8b\">말랑폭탄</b>이 생겨요.", "5개 이상 이으면 <b style=\"color:#ff6b8b\">말랑폭탄</b>!<br><b style=\"color:#20b483\">시계 칸</b> +5초, <b style=\"color:#e0a000\">번개 칸</b>은 한 줄 싹.")
p.write_text(s, encoding='utf-8'); print('ok', p)
