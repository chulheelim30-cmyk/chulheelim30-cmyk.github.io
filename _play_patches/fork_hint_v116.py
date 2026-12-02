# 디저트풍 v116 (12-02 대표 '게임 막힐 때 포크를 써 보세요가 나오면 좋겠어, 포크가 잘 안 보인다')
#  - 포크가 있을 때 포크 버튼이 게임 색으로 채워지고 살짝 숨 쉬듯 커졌다 작아짐
#  - 포크를 새로 받으면 3초 동안 더 크게 반짝
#  - 판 맨 위 근처까지 찼는데(위험 줄) 포크가 있으면 버튼 위에 말풍선 '막힐 땐 포크를 써 보세요!'
#  - 빈 'STREAK' 칩은 이어지는 중일 때만 보임
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'FORKHINT_V116' in s: print('skip'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
a = "const label = G.fever ? `DESSERT TIME ${G.fever}` : G.combo ? `STREAK ${G.combo}` : 'STREAK';"
if a in s: rep(a, "if (!G.fever && !G.combo) return; // 이어지는 중일 때만\n  const label = G.fever ? `DESSERT TIME ${G.fever}` : `STREAK ${G.combo}`;")
rep("G.mallet++; K.pop('포크 +1',", "G.mallet++; G.forkPulse = G.t + 3; K.pop('포크 +1',")
a = "    B.chip(c, m.x, m.y + (on ? 3 : 0), m.w, m.h, 18, on ? '#FFD9E3' : (G.mallet ? '#FFF1C9' : B.CREAM)); /*LABEL_CHIP*/\n"
rep(a, """    const has = G.mallet > 0 && !on && F.playing(), danger = G.g[1] && G.g[1].some(x => x), hot = has && (danger || (G.forkPulse || 0) > G.t); /*FORKHINT_V116*/
    if (has) { const k = 1 + (hot ? 0.07 : 0.03) * Math.sin(G.t * (hot ? 9 : 4)); c.save(); c.translate(m.x + m.w / 2, m.y + m.h / 2); c.scale(k, k); c.translate(-(m.x + m.w / 2), -(m.y + m.h / 2));
      c.shadowColor = B.rgba(B.accent(), hot ? .8 : .45); c.shadowBlur = hot ? 22 : 12; c.fillStyle = B.accent(); JE.roundRect(c, m.x, m.y, m.w, m.h, 18); c.fill(); c.restore(); }
    else B.chip(c, m.x, m.y + (on ? 3 : 0), m.w, m.h, 18, on ? '#FFD9E3' : B.CREAM);
    if (has && danger) { const bw = 196, bh = 34, bx = m.x + m.w / 2 - bw / 2, by = m.y - bh - 14 - Math.abs(Math.sin(G.t * 3)) * 4;
      B.chip(c, bx, by, bw, bh, 17, '#FFFFFF'); c.fillStyle = '#FFFFFF'; c.beginPath(); c.moveTo(m.x + m.w / 2 - 8, by + bh - 1); c.lineTo(m.x + m.w / 2 + 8, by + bh - 1); c.lineTo(m.x + m.w / 2, by + bh + 8); c.fill();
      c.font = B.font(14, 800); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = B.INK; c.fillText('막힐 땐 포크를 써 보세요!', m.x + m.w / 2, by + bh / 2 + 1); }
""")
rep("c.font = B.font(15, 900); c.textAlign = 'center'; c.fillStyle = G.mallet ? BC.ink : BC.sub;", "c.font = B.font(15, 900); c.textAlign = 'center'; c.fillStyle = (G.mallet > 0 && !on) ? '#FFFFFF' : (on ? B.INK : '#B3A499');")
p.write_text(s, encoding='utf-8'); print('ok', p)
