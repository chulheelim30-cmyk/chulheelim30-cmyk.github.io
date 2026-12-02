# v115 (12-02 대표 '3연쇄는 촌티, 3콤보로, 영어로'): 연쇄·콤보 팝 글자를 영어로
#  디저트풍: 한 번 떨어뜨려 이어 터지는 연쇄 → '3 COMBO!' / 떨어뜨릴 때마다 이어지는 콤보(칩·팝) → 'STREAK' (두 개가 같은 말이면 헷갈려서)
#  열풍: '4 콤보!' → '4 COMBO!', 위쪽 '콤보 x' → 'COMBO x'
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'ENGCOMBO_V115' in s: print('skip'); sys.exit()
def rep(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a); s = s.replace(a, b)
if "const CHAIN_WORD" in s:
    rep("const CHAIN_WORD = ['', '', '연쇄!', '연쇄 팡팡!', '연쇄 대박!', '연쇄 디저트 타임!!'];", "const CHAIN_WORD = ['', '', ' COMBO!', ' COMBO!', ' COMBO GREAT!', ' COMBO AMAZING!!']; /*ENGCOMBO_V115*/")
    rep("K.pop(`콤보 ${G.combo}`,", "K.pop(`STREAK ${G.combo}`,")
    rep("K.pop('콤보 끊김',", "K.pop('STREAK END',")
    rep("K.pop('디저트 타임!',", "K.pop('DESSERT TIME!',")
    rep("const label = G.fever ? `디저트 타임 ${G.fever}` : G.combo ? `콤보 ${G.combo}` : '콤보';", "const label = G.fever ? `DESSERT TIME ${G.fever}` : G.combo ? `STREAK ${G.combo}` : 'STREAK';")
else:
    rep("['', '', '', '4 콤보!', '5 콤보 짱!', '6 콤보 대박!'][Math.min(G.combo, 5)] || `${G.combo + 1} 콤보!!`", "['', '', '', '4 COMBO!', '5 COMBO GREAT!', '6 COMBO AMAZING!'][Math.min(G.combo, 5)] || `${G.combo + 1} COMBO!!` /*ENGCOMBO_V115*/")
    rep("c.fillText(`콤보 x${Math.min(4, 1 + G.combo * 0.5)}`", "c.fillText(`COMBO x${Math.min(4, 1 + G.combo * 0.5)}`")
p.write_text(s, encoding='utf-8'); print('ok', p)
