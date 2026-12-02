# 열풍 v129 (12-02 대표 '세로로 터지는 아이템도 추가'): 세로 번개 칸
#  - 터뜨리면 그 칸이 있는 세로 한 줄(열) 전체가 싹 (판에 1개까지, 새로 떨어지는 칸에 가끔)
#  - 기존 가로 번개와 같은 방식. 파란 동그라미 배지에 위아래 화살표
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'YEOL_VBOLT_V129' in s: print('skip'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep("  let bolts = 0, clocks = 0; /*YEOL_ITEMS_V117*/\n", "  let bolts = 0, clocks = 0, vbolts = 0; /*YEOL_ITEMS_V117*/\n")
rep("for (let xx = 0; xx < COLS; xx++) if (G.grid[xx][yy]) kill.add(key(xx, yy)); } }\n",
    "for (let xx = 0; xx < COLS; xx++) if (G.grid[xx][yy]) kill.add(key(xx, yy)); } }\n  for (const k of [...kill]) { const c = G.grid[Math.floor(k / 100)][k % 100]; if (c && c.item === 'vbolt') { vbolts++; const xx = Math.floor(k / 100); for (let yy = 0; yy < ROWS; yy++) if (G.grid[xx][yy]) kill.add(key(xx, yy)); } } /*YEOL_VBOLT_V129 세로 한 줄*/\n")
rep("  if (bolts) { if (JE.kit)", "  if (vbolts) { if (JE.kit) JE.kit.pop('번개! 세로 한 줄 싹', JE.W / 2, L.by - 6, { size: 30, c1: '#e6f7ff', c2: '#2f9bff', life: 0.9, peek: false }); JE.shake.add(8); JE.haptic('heavy'); }\n  if (bolts) { if (JE.kit)")
rep("    else if (r < 0.17 && !has('bolt')) { const c = pickC(); c.item = 'bolt'; c.pop = 1; }\n",
    "    else if (r < 0.17 && !has('bolt')) { const c = pickC(); c.item = 'bolt'; c.pop = 1; }\n    else if (r < 0.25 && !has('vbolt')) { const c = pickC(); c.item = 'vbolt'; c.pop = 1; }\n")
rep("c.fillStyle = cell.item === 'clock' ? '#36d6a0' : '#ffc21a';", "c.fillStyle = cell.item === 'clock' ? '#36d6a0' : cell.item === 'vbolt' ? '#4aa8ff' : '#ffc21a';")
rep("      else { c.beginPath(); c.moveTo(br * 0.15, -br * 0.7);",
    "      else if (cell.item === 'vbolt') { c.beginPath(); c.moveTo(0, -br * 0.72); c.lineTo(-br * 0.42, -br * 0.2); c.lineTo(br * 0.42, -br * 0.2); c.closePath(); c.fill(); c.beginPath(); c.moveTo(0, br * 0.72); c.lineTo(-br * 0.42, br * 0.2); c.lineTo(br * 0.42, br * 0.2); c.closePath(); c.fill(); c.beginPath(); c.moveTo(0, -br * 0.2); c.lineTo(0, br * 0.2); c.stroke(); }\n      else { c.beginPath(); c.moveTo(br * 0.15, -br * 0.7);")
p.write_text(s, encoding='utf-8')
