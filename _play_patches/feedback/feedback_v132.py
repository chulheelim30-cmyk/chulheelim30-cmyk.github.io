"""v132 의견 보내기: feedback_v132.js 를 게임 스크립트(JE.init) 바로 앞 <script> 로 넣는다. 웹·앱 공통.
사용: python3 feedback_v132.py <index.html> [...]"""
import sys, pathlib
js = (pathlib.Path(__file__).parent / 'feedback_v132.js').read_text(encoding='utf-8')
for a in sys.argv[1:]:
    p = pathlib.Path(a); s = p.read_text(encoding='utf-8')
    if 'FEEDBACK_V132' in s: print('skip', p); continue
    i = s.find("JE.init({ gameId:"); assert i > 0, p
    j = s.rfind('<script>', 0, i); assert j > 0, p
    s = s[:j] + '<script>\n' + js + '</script>\n' + s[j:]
    p.write_text(s, encoding='utf-8'); print('ok', p)
