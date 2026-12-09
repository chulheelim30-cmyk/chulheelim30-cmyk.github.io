import re,sys
P='play/blockpung/index.html'
s=open(P,encoding='utf-8').read()
if 'INVITE_V5' in s: sys.exit('done')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:50],s.count(a)); s=s.replace(a,b)
# 판 축소
rep("const bs = Math.floor(Math.min(W - 28 - s.left - s.right, avail / 1.42, 470));","const bs = Math.floor(Math.min((W - 28 - s.left - s.right) * 0.8, avail / 1.42 * 0.85, 380)); /*INVITE_V5 판 축소*/")
rep("const by = top + hudH + badgeH + extra * 0.35;","const by = top + hudH + badgeH + extra * 0.3;")
# 초대 이어하기
rep("""      { label: '결과 보기', cls: 'ghost', onClick: () => gameOver() },
    ]);
  } else gameOver();""","""      ...(window.PungRank && PungRank.friendContBtns ? PungRank.friendContBtns(() => { JE.sfx.coin(); revive(); }) : []),
      { label: '결과 보기', cls: 'ghost', onClick: () => gameOver() },
    ]);
  } else gameOver();""")
# 카운터
rep("const lineKeys = new Set(kill.keys()), extra = spExpand(kill, rows, cols, cx, cy); // SPECIAL_V1","const lineKeys = new Set(kill.keys()), extra = spExpand(kill, rows, cols, cx, cy); // SPECIAL_V1\n    G.spPops = (G.spPops | 0) + [...kill.values()].filter(([r, c]) => G.board[r][c] && G.board[r][c].sp).length;")
rep("lines: 0, sameLines: 0, placed: 0, drag: null, continued: 0, glowLines: [], passedBest","lines: 0, sameLines: 0, spPops: 0, allClear: 0, placed: 0, drag: null, continued: 0, glowLines: [], passedBest")
rep("  { k: 'combo', t: '한 판에 콤보 x{n}', goals: [3, 5, 8] },\n","  { k: 'combo', t: '한 판에 콤보 x{n}', goals: [3, 5, 8] },\n  { k: 'sp', t: '한 판에 특수 젤리 {n}개 터뜨리기', goals: [2, 5, 10] },\n  { k: 'placed', t: '한 판에 블록 {n}개 놓기', goals: [40, 80, 150] },\n  { k: 'ac', t: '오늘 올 클리어 {n}번', goals: [1, 2, 3], mode: 'day' },\n")
rep("JE.kit.meta.endRun({ lines: G.lines, same: G.sameLines, combo: G.maxCombo }","JE.kit.meta.endRun({ lines: G.lines, same: G.sameLines, combo: G.maxCombo, sp: G.spPops | 0, placed: G.placed, ac: G.allClear | 0 }")
open(P,'w',encoding='utf-8').write(s)
v=open('play/version.json').read(); import json; d=json.loads(v); d['v']+=1; open('play/version.json','w').write(json.dumps(d)); print(d)
