# 소원 돌탑 v123 (12-02 대표 '잘못 쌓으면 흔들흔들? 아직 2% 아쉬워'): 흔들림을 눈에 띄게
#  - 착지 출렁임 1.5배, 넘어가기 직전(기울기 60%↑)엔 기운 쪽으로 탑이 실제로 기울고 크게 부들부들(최대 ±10px) + 돌마다 살짝 회전
#  - 많이 기울면 '끼익' 삐걱 소리(0.7초마다)
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'WOBBLE_V123' in s: print('skip'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep("  G.warn = clamp((st.worst - 0.6) / 0.4, 0, 1);", """  G.warn = clamp((st.worst - 0.6) / 0.4, 0, 1); /*WOBBLE_V123*/
  if (G.floors.length > 1 && st.at >= 0) { const sup = st.at > 0 ? G.floors[st.at - 1].x : 0, topx = G.floors[G.floors.length - 1].x; G.leanDir = Math.sign(topx - sup) || G.leanDir || 1; }
  if (G.state === 'play' && G.warn > 0.35) { G.creakT = (G.creakT || 0) - dt; if (G.creakT <= 0) { G.creakT = 0.75 - G.warn * 0.3; try { JE.audio.tone(70 + Math.random() * 30, 0.22, 'sawtooth', 0.035 + G.warn * 0.04, 1.6); JE.audio.noise(0.12, 0.05 + G.warn * 0.06, 260); } catch (e) {} } }""")
rep("const bend = G.sway.v * L.FW * 0.12 * k * k + (G.warn > 0 ? Math.sin(t * 9) * G.warn * 3 * k : 0);",
    "const wv = G.warn > 0 ? G.warn * G.warn : 0, bend = G.sway.v * L.FW * 0.18 * k * k + (wv ? (G.leanDir || 1) * wv * L.FW * 0.12 * k * k + Math.sin(t * 13 + i * 0.7) * wv * 10 * k : 0);\n    const tilt = G.sway.v * 0.05 * k + (wv ? (G.leanDir || 1) * wv * 0.07 * k + Math.sin(t * 13 + i) * wv * 0.03 : 0);")
rep("    drawFloor(c, fl, L.cx + fl.x + bend, by);", "    drawFloor(c, fl, L.cx + fl.x + bend, by, Math.abs(tilt) > 0.002 ? { rot: tilt } : {});")
p.write_text(s, encoding='utf-8'); print('ok', p)
