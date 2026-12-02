# 소원 돌탑 v119 (12-02 대표 개선안 3 '돌 모양 여러 가지', 실제 돌 느낌 그림 8장 중 7장 사용)
#  색(종류)마다 모양·크기가 다름: 화강암=넓은 판석, 모래 돌=길고 얇은 판, 붉은 돌=두꺼운 덩어리, 조약돌=작고 둥근(어려움),
#  청석=검은 강돌, 이끼 돌=이끼 판석, 황금 소원돌=빛나는 돌. 층 높이가 돌마다 달라서 탑 높이는 돌 높이의 합
# 사용: python3 stone_shapes_v119.py <index.html> <그림 폴더(_art_new/stone2)>
import sys, pathlib, base64, re
p = pathlib.Path(sys.argv[1]); art = pathlib.Path(sys.argv[2]); s = p.read_text(encoding='utf-8')
if 'SHAPES_V119' in s: print('skip'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
IMG = {'yellow': 'wide', 'orange': 'long', 'red': 'chunky', 'purple': 'pebble', 'blue': 'oval', 'green': 'mossy', 'rainbow': 'gold'}
for key, fn in IMG.items():
    b = base64.b64encode((art / (fn + '.png')).read_bytes()).decode()
    s, k = re.subn(r"(JE\.art\.add\('slab_%s',')data:image/\w+;base64,[A-Za-z0-9+/=]+'" % key, lambda m: m.group(1) + 'data:image/png;base64,' + b + "'", s, count=1); assert k == 1, key
rep("purple: { name: '분홍 수정', color: '#eaa9b6' },", "purple: { name: '조약돌', color: '#c9c9cf' },")
rep("const towerTopY = () => G.floors.length * L.FH;", """const SHAPE = { yellow: [1.0, 0.30], orange: [1.15, 0.17], red: [0.78, 0.50], purple: [0.62, 0.36], blue: [0.95, 0.39], green: [1.0, 0.33], rainbow: [0.9, 0.41] }; /*SHAPES_V119 [폭, 높이] × 기본 폭*/
const dimsOf = fl => { const sh = (fl && SHAPE[fl.type]) || [1, 0.36]; return [L.FW * sh[0], L.FW * sh[1]]; };
const hOf = fl => dimsOf(fl)[1];
const baseY = (arr, i) => { let y = 0; for (let k = 0; k < i; k++) y += hOf(arr[k]); return y; };
const towerTopY = () => baseY(G.floors, G.floors.length);""")
rep("    const sup = i === 0 ? 0 : floors[i - 1].x, half = (i === 0 ? L.BW : L.FW) / 2;", "    const sup = i === 0 ? 0 : floors[i - 1].x, half = (i === 0 ? L.BW : dimsOf(floors[i - 1])[0]) / 2;")
rep("  const FW = L.FW, FH = L.FH, jc = JELLY[fl.type].color;", "  const [FW, FH] = dimsOf(fl), jc = JELLY[fl.type].color;")
rep("    const by = sy(i * L.FH);", "    const by = sy(yAcc); yAcc += hOf(fl);")
rep("  for (let i = 0; i < n; i++) {\n    const fl = G.floors[i], k = n > 1 ? i / (n - 1) : 0;", "  let yAcc = 0;\n  for (let i = 0; i < n; i++) {\n    const fl = G.floors[i], k = n > 1 ? i / (n - 1) : 0;")
rep("    if (by < -L.FH || by > L.H + L.FH) continue;", "    if (by < -L.FW || by > L.H + L.FW) continue;")
rep("const tx = L.cx + top.x, ty = sy(n * L.FH);", "const tx = L.cx + top.x, ty = sy(towerTopY());")
rep("const fy = sy(bh * L.FH);", "const fy = sy(bh * L.FW * 0.36);")
# 무너질 때 기준 높이
rep("pwy: at * L.FH, at, stones: fall.map((fl, k) => ({ ...fl, wy: (at + k) * L.FH })) };", "pwy: baseY(G.floors, at), at, stones: fall.map((fl, k) => ({ ...fl, wy: baseY(G.floors, at) + baseY(fall, k) })) };")
# 위 splice 전에 baseY 를 써야 하므로: splice 를 뒤로
rep("  const fall = G.floors.splice(at);\n", "  const fall = G.floors.slice(at);\n")
rep("  G.overTimer = -9; // 넘어가는 동안은 결과로 안 넘어감\n", "  G.floors.splice(at);\n  G.overTimer = -9; // 넘어가는 동안은 결과로 안 넘어감\n")
p.write_text(s, encoding='utf-8'); print('ok', p)
