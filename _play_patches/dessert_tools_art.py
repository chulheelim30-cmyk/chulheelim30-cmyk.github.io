"""디저트풍 도구 그림(포크·스프링클·각설탕)만 이미 만들어진 페이지에 넣기 (앱 www 용). 사용: python3 dessert_tools_art.py <index.html> <그림 폴더>"""
import sys, re, base64, pathlib
f = pathlib.Path(sys.argv[1]); art = pathlib.Path(sys.argv[2]); s = f.read_text(encoding='utf-8')
for key, fn in (('tteok_mallet', 'tool_fork.png'), ('tteok_wild', 'tool_sprinkle.png'), ('tteok_stone', 'tool_sugar.png')):
    b = base64.b64encode((art / fn).read_bytes()).decode()
    s, n = re.subn(r"(JE\.art\.add\('%s',')data:image/\w+;base64,[A-Za-z0-9+/=]+'" % key, lambda m: m.group(1) + 'data:image/png;base64,' + b + "'", s, count=1); assert n == 1, key
f.write_text(s, encoding='utf-8'); print('ok', f)
