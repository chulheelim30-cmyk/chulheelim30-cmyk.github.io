# 이미 들어간 LABEL_UI 스크립트를 label/label_ui.js 최신본으로 바꿔 끼움. 사용: python3 label_ui_refresh.py <index.html>...
import sys, pathlib
js = (pathlib.Path(__file__).parent / 'label' / 'label_ui.js').read_text(encoding='utf-8')
for f in sys.argv[1:]:
    p = pathlib.Path(f); s = p.read_text(encoding='utf-8')
    i = s.find('/* LABEL_UI_V113'); assert i > 0, f
    j = s.find('\n</script>', i); assert j > 0
    s = s[:i] + js + s[j:]
    p.write_text(s, encoding='utf-8'); print('ok', p)
