# WEBGATE 넣기 (12-02): play/*/index.html 과 play/index.html 의 버전 확인(<!--/PV-->) 바로 뒤에 webgate.js 를 인라인. 다시 돌리면 새 내용으로 교체
import sys, re, pathlib
root = pathlib.Path(sys.argv[1]); js = (pathlib.Path(__file__).parent / 'webgate.js').read_text(encoding='utf-8').strip()
tag = '<script>' + js + '</script><!--/WEBGATE-->'
pat = re.compile(r'<script>/\*WEBGATE.*?</script><!--/WEBGATE-->', re.S)
for f in sorted((root / 'play').glob('*/index.html')) + [root / 'play' / 'index.html']:
    s = f.read_text(encoding='utf-8')
    if pat.search(s): s = pat.sub(lambda m: tag, s, count=1)
    else:
        i = s.find('<!--/PV-->')
        if i < 0: print('skip', f.relative_to(root)); continue
        i += len('<!--/PV-->'); s = s[:i] + tag + s[i:]
    f.write_text(s, encoding='utf-8'); print('ok', f.relative_to(root))
