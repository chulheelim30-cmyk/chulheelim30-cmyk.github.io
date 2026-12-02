# 1차 3종 UI 정리 v113: label/label_ui.js 를 게임 스크립트 바로 앞에 넣고, 홈 창 아이콘(LABEL_ICON)으로 게임 아이콘을 씀
# 사용: python3 label_ui_v113.py <index.html> <아이콘 png(선택)>
import sys, pathlib, base64
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'LABEL_UI_V113' in s: print('skip', p); sys.exit()
js = (pathlib.Path(__file__).parent / 'label' / 'label_ui.js').read_text(encoding='utf-8')
icon = ''
if len(sys.argv) > 2:
    from PIL import Image; import io
    im = Image.open(sys.argv[2]).convert('RGB').resize((168, 168), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'JPEG', quality=88)
    icon = "window.LABEL_ICON='data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode() + "';\n"
i = s.find("JE.init({ gameId:"); assert i > 0
j = s.rfind('<script>', 0, i); assert j > 0
s = s[:j] + '<script>\n' + icon + js + '\n</script>\n' + s[j:]
p.write_text(s, encoding='utf-8'); print('ok', p)
