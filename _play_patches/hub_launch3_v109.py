# 게임 목록 한 링크 (12-02 대표): 1차 3종은 열어 두고, 나머지 7종은 '출시 예정'으로 흐리게. 고양이 그림 빼고 글자는 또렷한 고딕으로
import sys, pathlib, re
p = pathlib.Path(sys.argv[1]) / 'play' / 'index.html'; s = p.read_text(encoding='utf-8')
OPEN = [('dessertpung', '디저트풍', '떨어뜨려 유행 디저트 합체'), ('stonetower', '소원 돌탑', '돌을 똑바로 쌓고 소원 빌기'), ('hapchyeoten', '열풍', '이어서 합이 10이면 톡')]
SOON = [('blockpung', '블록 끼워 줄 지우기'), ('dotpung', '쏘아서 도트 그림 지우기'), ('bangulpung', '같은 색 방울 터뜨리기'), ('taengtaengpung', '공을 쏴서 블록 깨기'), ('jumppung', '톡 한 칸, 꾹 두 칸 점프'), ('miklpung', '밀어서 줄 채우기'), ('omokpung', '컴퓨터와 오목 한 판')]
V = re.search(r'var V=(\d+)', s).group(1)
cards = ''.join(f'<a class="card" href="{g}/?v={V}"><img src="{g}/icon.png?v={V}" alt=""><span><b>{n}</b><small>{d}</small></span><i>플레이</i></a>' for g, n, d in OPEN)
soon = ''.join(f'<div class="card soon" aria-label="출시 예정"><img src="{g}/icon.png?v={V}" alt=""><span><b>새 게임</b><small>{d}</small></span><em>출시 예정</em></div>' for g, d in SOON)
body = (f'<h1>새 퍼즐 게임 <span>먼저 해 보기</span></h1><p class="sub">지금 3종을 먼저 열었어요. 눌러서 바로 플레이 (소리 켜면 더 재밌어요)</p>'
        f'<h2>지금 플레이</h2>{cards}<h2>출시 예정 <small>7종</small></h2><div class="soonwrap">{soon}</div>')
a = s.index('<img class="cat"') if '<img class="cat"' in s else s.index('<h1>'); b = s.index('<div class="note">')
s = s[:a] + body + s[b:]
s = re.sub(r'<title>.*?</title>', '<title>새 퍼즐 게임 · 먼저 해 보기</title>', s)
s = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\1새 퍼즐 게임 3종 먼저 해 보기', s)
s = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\1설치·로그인 없이 휴대폰에서 바로! 7종 더 출시 예정', s)
s = s.replace('<meta property="og:image" content="https://chulheelim30-cmyk.github.io/play/jellystack/icon.png">', '<meta property="og:image" content="https://chulheelim30-cmyk.github.io/play/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">').replace('<link rel="icon" href="jellystack/icon.png">', '<link rel="icon" href="hub-icon-192.png"><link rel="apple-touch-icon" href="hub-icon.png"><link rel="manifest" href="manifest.json"><meta name="theme-color" content="#FFF3E6">')  # v122 허브 아이콘·미리보기
CSS = """/*HUB3_V109*/
body{font-family:'Pretendard','Apple SD Gothic Neo','Noto Sans KR',system-ui,sans-serif;background:#fffaf2}
body:before{display:none}
main{padding-left:18px}
h1{font-size:30px;font-weight:800;letter-spacing:-.5px}
h1 span{display:block;font-size:24px;color:#ff7a59;background:none}
.sub{font-size:16px;line-height:1.45;margin:6px 0 18px}
h2{font-size:18px;font-weight:800;margin:20px 0 10px}h2 small{font-size:14px;color:#8a8a96;font-weight:600}
.card,.card:nth-child(even),.soon:nth-child(even){border:2px solid #3a3a46;border-radius:16px;transform:none}
.card b{font-size:20px;font-weight:800}.card small{font-size:14.5px;margin-top:3px}
.card i{font-size:14px;font-weight:800;color:#fff;background:#ff7a59;border-radius:20px;padding:6px 12px}
.soon,.soon:nth-child(even){position:relative;box-shadow:none;border-color:#c9c9d2;background:#f6f6f8;pointer-events:none}
.soon img,.soon b{filter:blur(5px);opacity:.75}.soon small{color:#8a8a96}
.soon em{font-style:normal;font-size:13px;font-weight:800;color:#6a6a78;border:1.5px solid #b9b9c4;border-radius:20px;padding:5px 10px;white-space:nowrap}
.note{font-size:15px;border-width:1.5px}.note b{font-size:16px}
</style>"""
if 'HUB3_V109' not in s: s = s.replace('</style>', CSS, 1)
p.write_text(s, encoding='utf-8'); print('ok', p)
