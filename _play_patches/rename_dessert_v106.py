"""떡풍 → 디저트풍 이름·ID 연결 (12-02, DESSERT_V106). 다른 게임의 '다른 게임' 목록·랭킹 이름·도장판·게임 목록 페이지.
사용: python3 rename_dessert_v106.py <웹 저장소 또는 pung-apps 경로>  (play/ddeokpung 페이지 자체는 건드리지 않음)"""
import sys, pathlib, re
root = pathlib.Path(sys.argv[1])
R = [("{ id: 'ddeokpung', name: '떡풍', d: '떨어뜨려 떡 합체', c: [2, 1, 0], url: '../ddeokpung/' }",
      "{ id: 'dessertpung', name: '디저트풍', d: '떨어뜨려 유행 디저트 합체', c: [2, 1, 0], url: '../dessertpung/' }"),
     ("{ id: 'ddeokpung', name: '떡풍', d: '떨어뜨려 떡 합체',", "{ id: 'dessertpung', name: '디저트풍', d: '떨어뜨려 유행 디저트 합체',"),
     ('"ios": "ddeokpung.best"', '"ios": "dessertpung.best"'),
     ("ddeokpung: '떡풍'", "dessertpung: '디저트풍'"),
     ("ddeokpung: 'eat'", "dessertpung: 'eat'"),
     ("    ddeokpung:      {", "    dessertpung:    {"),
     ('<package android:name="kr.pungnyeon.ddeokpung" />', '<package android:name="kr.pungnyeon.dessertpung" />')]
files = [p for p in list(root.glob('play/*/index.html')) + list(root.glob('*/www/index.html')) + list(root.glob('*/native/game-rank/android/src/main/AndroidManifest.xml'))
         if 'ddeokpung' not in p.parts]
for f in files:
    s = f.read_text(encoding='utf-8'); o = s
    for a, b in R: s = s.replace(a, b)
    if s != o: f.write_text(s, encoding='utf-8'); print('ok', f.relative_to(root))
lst = root / 'play' / 'index.html'
if lst.exists():
    s = lst.read_text(encoding='utf-8')
    s2 = s.replace('<a class="card" href="ddeokpung/?v=69"><img src="ddeokpung/icon.png?v=69" alt=""><span><b>떡풍</b><small>떨어뜨려 떡 합체</small>',
                   '<a class="card" href="dessertpung/?v=69"><img src="dessertpung/icon.png?v=69" alt=""><span><b>디저트풍</b><small>떨어뜨려 유행 디저트 합체</small>')
    if s2 != s: lst.write_text(s2, encoding='utf-8'); print('ok play/index.html')
