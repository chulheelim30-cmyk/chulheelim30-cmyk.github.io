# 소원 돌탑 12-02: 남은 젤리 요소 정리
#  - 피버 때 움직이는 돌 뒤에 따라붙던 분홍·무지개 둥근 젤리 잔상 → 돌 그림 잔상(금빛)으로
#  - 홈 화면 탑 위의 체리 젤리 → 작은 조약돌 그림으로
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'STONE_NOJELLY_V129' in s: print('skip'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
rep("jellyBody(c, 34, 30, '#ff5d7a', 0.4); c.restore(); // 체리",
    "if (JE.art && JE.art.has('x_smooth')) JE.art.draw(c, 'x_smooth', 0, 0, 36, 22, { fit: 'stretch' }); c.restore(); /*STONE_NOJELLY_V129 체리 대신 작은 돌*/")
rep("jellyBody(c, L.FW * 0.9, L.FH * 0.9, RAINBOW[i % 6], 0, false); c.restore(); });",
    "const ta = G.cards[G.pick] && G.cards[G.pick].art; if (JE.art && JE.art.has(ta || 'slab_' + mtype)) JE.art.draw(c, ta || 'slab_' + mtype, 0, 0, L.FW * 0.9, L.FH * 0.9, { fit: 'stretch' }); c.restore(); });")
p.write_text(s, encoding='utf-8')
