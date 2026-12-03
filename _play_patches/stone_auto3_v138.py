"""v138 소원 돌탑 꾹×3 = 돌 3개가 자동으로 툭·툭·툭 (12/03 대표 "효과가 없어서 아쉬워")
- 누르면 움직이던 돌이 탑 꼭대기 위로 미끄러져 와서 떨어짐 → 3번 연속(사이 짧게)
- 3개 모두 꾹 판정(기존 autoPerf), 떨어지는 동안 화면 터치 막음, 일시정지 중엔 기다렸다 이어서"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'play/stonetower/index.html')
t = p.read_text(encoding='utf-8')
if 'AUTO3_V138' in t: print('이미 적용'); sys.exit()
FN = r'''
function autoRun() { /*AUTO3_V138*/
  if ((G.autoDrop | 0) <= 0) return;
  if (G.state === 'pause' || G.state === 'resume' || G.state === 'item-ad') { setTimeout(autoRun, 200); return; }
  if (G.state !== 'play') { G.autoDrop = 0; return; }
  const m = G.mover;
  if (!m || G.falling) { setTimeout(autoRun, 50); return; }
  m.speed = 0; JE.tweens.to(m, { x: topX() }, 0.15, 'outCubic');
  setTimeout(() => {
    if (G.state === 'play' && G.mover === m && !G.falling) {
      const k = 4 - (G.autoDrop | 0);
      drop(); G.autoDrop--;
      fxPop(k < 3 ? '툭!' : '툭!!', L.cx + (k - 2) * 46, L.H * 0.3, { size: 30 + k * 6, c1: '#fff6c8', c2: '#f0a500', life: 0.6 });
      JE.audio.tone(392 * Math.pow(1.26, k - 1), 0.09, 'triangle', 0.14, 1);
    }
    setTimeout(autoRun, 110);
  }, 170);
}
'''
R = [
 ("function drawItems(c) {", FN + "function drawItems(c) {"),
 ("    G.autoPerf = 3; JE.sfx.select(6); JE.haptic('success');",
  "    G.autoPerf = 3; G.autoDrop = 3; JE.sfx.select(6); JE.haptic('success'); setTimeout(autoRun, 350);"),
 ("fxPop('다음 3개는 무조건 꾹!', L.cx, L.H * 0.36,",
  "fxPop('꾹×3!', L.cx, L.H * 0.36,"),
 ("h: pr.h + pad * 2 })) return pause();",
  "h: pr.h + pad * 2 })) return pause();\n    if ((G.autoDrop | 0) > 0) return; /*AUTO3_V138*/"),
 ("autoPerf: 0, itPulse: [0, 0] });", "autoPerf: 0, autoDrop: 0, itPulse: [0, 0] });"),
 ("'다음 돌 3개가 무조건 꾹! 들어가요.'", "'돌 3개가 자동으로 툭·툭·툭, 전부 꾹!'"),
]
for a, b in R:
    n = t.count(a)
    if n != 1: print('찾기 실패', n, a[:60]); sys.exit(1)
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8'); print('ok')
