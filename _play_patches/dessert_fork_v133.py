"""v133 디저트풍 포크 더 자주 (12/03 대표: '포크가 너무 안 나오는 듯')
- 시작할 때 포크 1개
- 첫 포크 콤보 5 (전 8), 그 뒤 콤보 8마다 (전 10), 최대 3개 (전 2)
- 한 판에서 새 최고 단계 5·7·9·11 처음 만들면 포크 +1 (콤보 못 이어도 받음)
- 안내 문구를 실제 규칙에 맞춤"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'play/dessertpung/index.html')
t = p.read_text(encoding='utf-8')
if 'FORK_V133' in t: print('이미 적용'); sys.exit()
R = [
 ("const FORK_COMBO = 10, FORK_MAX = 2, FORK_FIRST = 8; // v2: 포크는 콤보 10마다 1개, 최대 2개",
  "const FORK_COMBO = 8, FORK_MAX = 3, FORK_FIRST = 5; // FORK_V133: 시작 1개, 콤보 5 첫 포크 후 8마다, 새 단계 5·7·9·11 보너스, 최대 3개"),
 ("merges: 0, mallet: 0, malletOn: false, busy: false, aim: 2,",
  "merges: 0, mallet: 1, malletOn: false, busy: false, aim: 2,"),
 ("      G.maxLv = nl;\n",
  "      G.maxLv = nl;\n      if (nl >= 5 && nl % 2 === 1 && G.mallet < FORK_MAX) { G.mallet++; G.forkPulse = G.t + 3; K.pop('포크 +1', L.W / 2, L.toolY - 40, { size: 24, c1: '#d7f6ff', c2: '#3ec5ff' }); JE.sfx.coin(); } /*FORK_V133*/\n"),
 ("콤보 6에서 디저트 타임, 콤보 10에서 포크가 생겨요.",
  "콤보 6에서 디저트 타임, 콤보 5와 높은 디저트를 새로 만들 때 포크가 생겨요."),
 ("JE.ui.toast('콤보 10을 만들면 포크가 생겨요')",
  "JE.ui.toast('콤보 5를 잇거나 더 높은 디저트를 만들면 포크가 생겨요')"),
]
for a, b in R:
    n = t.count(a)
    if n != 1: print('찾기 실패', n, a[:50]); sys.exit(1)
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8'); print('ok', p)
