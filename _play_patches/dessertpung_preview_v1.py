"""디저트풍(가제) 시험판 v1 (12-02). 떡풍을 복사해 합체 12단계를 '유행 디저트 연대기'로 바꾼 미리보기 페이지를 만든다.
사용: python3 dessertpung_preview_v1.py <웹 저장소 경로> <그림 폴더(d1.png~d12.png)>
- 결과: play/dessertpung/index.html (+ icon.png). 떡풍(play/ddeokpung)은 건드리지 않음
- 그림: 제미나이 4x3 시트(12-02 대표)에서 잘라 배경 지운 150px PNG. 키는 tteok_1~12 그대로(코드 수정 최소)
- 아직 안 바꾼 것: 떡메·떡방아 타임·찰떡·굳은 떡 이름과 그림(대표 결정 후)"""
import sys, re, base64, pathlib, shutil
root = pathlib.Path(sys.argv[1]); art = pathlib.Path(sys.argv[2])
src = root / 'play' / 'ddeokpung' / 'index.html'
dst_dir = root / 'play' / 'dessertpung'; dst_dir.mkdir(exist_ok=True)
s = src.read_text(encoding='utf-8')

# 1) 그림 12장 교체
for i in range(1, 13):
    b = base64.b64encode((art / f'd{i}.png').read_bytes()).decode()
    s, n = re.subn(r"(JE\.art\.add\('tteok_%d',')data:image/\w+;base64,[A-Za-z0-9+/=]+'" % i, lambda m: m.group(1) + 'data:image/png;base64,' + b + "'", s, count=1)
    assert n == 1, i

# 2) 12단계 이름·색 (색은 그림이 없을 때 대체 그림·글자색에 씀)
TT_NEW = """const TT = [null,
  // 12-02 대표: 시대별 유행 디저트 연대기(브랜드 이름 금지, 일반 이름만)
  { n: '대왕 카스테라', c: '#ffd23f' }, { n: '뚱카롱', c: '#ff7aa8' }, { n: '흑당 버블티', c: '#c89a6a' }, { n: '민트초코', c: '#5fd6c0' },
  { n: '달고나', c: '#ff9a3c' }, { n: '크로플', c: '#d9a066' }, { n: '탕후루', c: '#ff4d5e' }, { n: '요거트 아이스크림', c: '#9d8cff' },
  { n: '두바이 초콜릿', c: '#6b4226' }, { n: '두쫀쿠', c: '#8fd14f' }, { n: '과일 찹쌀떡', c: '#fff4f6' }, { n: '다음 유행?', c: 'rainbow' }];"""
s, n = re.subn(r"const TT = \[null,.*?\{ n: '떡케이크', c: '#f3c6dc' \}\];", lambda m: TT_NEW, s, count=1, flags=re.S); assert n == 1

# 3) 화면 문구 (떡메·떡방아·찰떡·굳은 떡은 그대로)
REP = [
    ("title: '떡풍',", "title: '디저트풍',"),
    ('새 떡! ${TT[nl].n}', '새 디저트! ${TT[nl].n}'),
    ("'떡케이크 완성! +5000'", "'다음 유행 공개! +5000'"),
    ("['최고 떡', TT[G.maxLv].n]", "['최고 디저트', TT[G.maxLv].n]"),
    ("한 판에 {n}단계 떡 만들기", "한 판에 {n}단계 디저트 만들기"),
    ("'떡판이 꽉 찼어요!'", "'쟁반이 꽉 찼어요!'"),
    ('<title>떡풍', '<title>디저트풍'),
    ('<b style="color:#7ee0ff">떡케이크</b>까지!', '<b style="color:#7ee0ff">다음 유행</b>까지!'),
]
for a, b in REP:
    c = s.count(a); assert c >= 1, a
    s = s.replace(a, b)
s = re.sub(r"desc: '떡을 끌어서", "desc: '디저트를 끌어서", s, count=1)
s = s.replace("같은 떡이 닿으면", "같은 디저트가 닿으면", 1)
s = s.replace('<meta name="robots"', '<meta name="robots"', 1)
(dst_dir / 'index.html').write_text(s, encoding='utf-8')
shutil.copy(art / 'd10.png', dst_dir / 'icon.png')
print('ok', dst_dir / 'index.html', len(s))
