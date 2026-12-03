"""내부 실험실 (12-03 대표 승인): play/<게임>/ 을 play-lab/<게임>/ 으로 복사.
실험실 사본은 검색 제외(noindex), 이용 통계(PE_TRACK)·웹→앱 차단(WEBGATE) 없음, 화면 위에 '실험실' 띠.
순서: 패치를 play-lab 에 먼저 적용 → 대표 폰 확인 → 같은 패치를 play 에 적용.
사용:
  python3 lab_sync.py <저장소>            # 3종(디저트풍·소원 돌탑·텐풍)을 실서비스 그대로 실험실로 복사(실험실 초기화)
  python3 lab_sync.py <저장소> stonetower  # 한 게임만"""
import sys, re, shutil, pathlib
root = pathlib.Path(sys.argv[1]); games = sys.argv[2:] or ['dessertpung', 'stonetower', 'hapchyeoten']
NAMES = {'dessertpung': '디저트풍', 'stonetower': '소원 돌탑', 'hapchyeoten': '텐풍'}
lab = root / 'play-lab'; lab.mkdir(exist_ok=True)
BADGE = ('<meta name="robots" content="noindex,nofollow">'
         '<style>#lab-badge{position:fixed;top:0;left:50%;transform:translateX(-50%);z-index:99999;background:#2B6CB0;color:#fff;'
         'font:700 11px/1 system-ui,sans-serif;padding:4px 10px;border-radius:0 0 8px 8px;pointer-events:none;opacity:.85}</style>'
         '<script>document.addEventListener("DOMContentLoaded",function(){var b=document.createElement("div");b.id="lab-badge";b.textContent="실험실";document.body.appendChild(b)})</script>')
for g in games:
    src = root / 'play' / g; dst = lab / g; dst.mkdir(exist_ok=True)
    for f in src.iterdir():
        if f.name != 'index.html' and f.is_file(): shutil.copy2(f, dst / f.name)
    s = (src / 'index.html').read_text(encoding='utf-8')
    s = re.sub(r'<script>/\*PE_TRACK.*?</script><!--/PE_TRACK-->', '', s, flags=re.S)
    s = re.sub(r'<script>/\*WEBGATE.*?</script><!--/WEBGATE-->', '', s, flags=re.S)
    s = re.sub(r'<!--PV-->.*?<!--/PV-->', '', s, count=1, flags=re.S)  # 실험실은 버전 확인 새로고침 없음
    i = s.find('<head>'); assert i >= 0, g; i += len('<head>')
    s = s[:i] + BADGE + s[i:]
    (dst / 'index.html').write_text(s, encoding='utf-8'); print('lab', g)
cards = ''.join(f'<a href="{g}/"><img src="{g}/icon.png" alt=""><b>{NAMES.get(g, g)}</b></a>' for g in sorted(p.name for p in lab.iterdir() if p.is_dir()))
(lab / 'index.html').write_text(f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>풍년 실험실</title>
<style>body{{margin:0;font-family:system-ui,"Apple SD Gothic Neo",sans-serif;background:#F3F6FA;color:#1F2933}}main{{max-width:480px;margin:0 auto;padding:28px 18px}}h1{{font-size:22px;margin:0 0 4px}}p{{color:#5F6B7A;font-size:14px;margin:0 0 18px}}
a{{display:flex;align-items:center;gap:14px;background:#fff;border-radius:16px;padding:12px;margin:10px 0;text-decoration:none;color:inherit;box-shadow:0 2px 8px rgba(0,0,0,.06)}}img{{width:52px;height:52px;border-radius:12px}}b{{font-size:17px}}</style></head>
<body><main><h1>풍년 실험실</h1><p>내부 확인용입니다. 실서비스에 올리기 전에 여기서 먼저 봅니다. 통계는 쌓이지 않아요.</p>{cards}</main></body></html>''', encoding='utf-8')
print('index ok')
