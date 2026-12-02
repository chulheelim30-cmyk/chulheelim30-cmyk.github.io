"""PE_TRACK 넣기 (12-02). 사용: python3 pe_track_inject.py <저장소 또는 앱 www 경로> [--bump]
- 게임 11종: PungRank 스크립트 바로 뒤에 _play_patches/pe_track.js 를 인라인으로 넣음(이미 있으면 새 내용으로 교체)
- play/index.html(게임 목록): </body> 앞에 넣음
- --bump: play/version.json 과 각 페이지의 V= 값을 1 올림(웹 배포용)
빌드로 덮여도 다시 돌리면 됨."""
import sys, re, json, pathlib
root = pathlib.Path(sys.argv[1]); bump = '--bump' in sys.argv
js = (pathlib.Path(__file__).parent / 'pe_track.js').read_text(encoding='utf-8').strip()
tag = '<script>' + js + '</script><!--/PE_TRACK-->'
pat = re.compile(r'<script>/\*PE_TRACK.*?</script><!--/PE_TRACK-->', re.S)
play = root / 'play'
newv = None
if bump:
    vf = play / 'version.json'; v = json.loads(vf.read_text())['v']; newv = v + 1
    vf.write_text(json.dumps({'v': newv}))
for f in sorted(play.glob('*/index.html')) + [play / 'index.html']:
    s = f.read_text(encoding='utf-8')
    if pat.search(s):
        s = pat.sub(lambda m: tag, s, count=1)
    elif f.parent != play:
        i = s.find('global.PungRank = PR;')
        assert i > 0, f
        j = s.find('</script>', i) + len('</script>')
        s = s[:j] + tag + s[j:]
    else:
        j = s.rfind('</body>'); assert j > 0, f
        s = s[:j] + tag + s[j:]
    if newv:
        s, n = re.subn(r'(<script>\(function\(\)\{var V=)\d+', lambda m: m.group(1) + str(newv), s, count=1)
    f.write_text(s, encoding='utf-8')
    print('ok', f.relative_to(root), 'V->' + str(newv) if newv else '')
