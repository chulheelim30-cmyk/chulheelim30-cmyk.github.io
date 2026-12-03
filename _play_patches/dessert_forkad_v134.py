"""v134 디저트풍: 포크 0개일 때 '광고 보고 포크 받기' (12/03 대표 "진행해줘")
- 포크 버튼을 0개일 때 누르면 창: 광고 보고 포크 1개 / 닫기
- 한 판에 2번까지(광고 남발·난이도 붕괴 방지). 창이 떠 있는 동안 떨어뜨리기 막음
- 버튼 글자: 0개이고 남은 횟수 있으면 '광고 보고 포크'"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'play/dessertpung/index.html')
t = p.read_text(encoding='utf-8')
if 'FORKAD_V134' in t: print('이미 적용'); sys.exit()
R = [
 ("else JE.ui.toast('콤보 5를 잇거나 더 높은 디저트를 만들면 포크가 생겨요'); return; }",
  "else forkAd(); return; } /*FORKAD_V134*/"),
 ("passedBest: false, forkNext: FORK_FIRST });",
  "passedBest: false, forkNext: FORK_FIRST, forkAds: 0 });"),
 ("`포크 ${G.mallet}개`",
  "(G.mallet > 0 || (G.forkAds | 0) >= FORK_AD_MAX ? `포크 ${G.mallet}개` : '광고 보고 포크')"),
 ("/* ---------------- 입력 ---------------- */",
  "/* ---------------- 입력 ---------------- */\n"
  "const FORK_AD_MAX = 2; /*FORKAD_V134*/\n"
  "function forkAd() {\n"
  "  if ((G.forkAds | 0) >= FORK_AD_MAX) { JE.ui.toast('콤보 5를 잇거나 더 높은 디저트를 만들면 포크가 생겨요'); return; }\n"
  "  if (G.busy) return; G.busy = true;\n"
  "  const done = () => { G.busy = false; };\n"
  "  JE.ui.modal(`<h2>포크가 없어요</h2><p>광고를 보면 포크 1개를 받아요.<br>이번 판 ${FORK_AD_MAX - (G.forkAds | 0)}번 남음</p>`, [\n"
  "    { label: '광고 보고 포크 받기', cls: 'ad', onClick: async () => { if (await JE.ads.rewarded('fork')) { G.forkAds = (G.forkAds | 0) + 1; G.mallet = Math.min(FORK_MAX, G.mallet + 1); G.forkPulse = G.t + 3; K.pop('포크 +1', L.W / 2, L.toolY - 40, { size: 24, c1: '#d7f6ff', c2: '#3ec5ff' }); JE.sfx.coin(); } done(); } },\n"
  "    { label: '닫기', cls: 'ghost', onClick: done },\n"
  "  ]);\n"
  "}\n"),
]
for a, b in R:
    n = t.count(a)
    if n != 1: print('찾기 실패', n, a[:60]); sys.exit(1)
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8'); print('ok', p)
