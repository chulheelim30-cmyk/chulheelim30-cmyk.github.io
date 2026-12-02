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

# 4) v2 (12-02 12:47 대표: 이름 디저트풍 확정, 도구 이름 바꾸기, '도구 너무 많이 나와' → 콤보 기준 달성 때만)
#    포크(옛 떡메): 시작 0개, 연쇄 3번 보상 없앰 → 콤보 10·20·30…마다 1개(최대 2개 보유). 광고 이어하기 +1은 유지
#    스프링클(옛 찰떡): 디저트 타임(옛 떡방아 타임) 시작 때 1개만(중간 '한 개 더' 없앰)
s, n = re.subn(r"merges: 0, mallet: 1, malletOn: false", "merges: 0, mallet: 0, malletOn: false", s); assert n == 2, n
a = "    if (chain === 3) { G.mallet++; K.pop('떡메 +1', L.W / 2, L.toolY - 40, { size: 22, c1: '#d7f6ff', c2: '#3ec5ff' }); JE.sfx.coin(); }\n"
assert s.count(a) == 1; s = s.replace(a, '')
a = "    if (G.combo >= G.feverAt) startFever();"
assert s.count(a) == 1
s = s.replace(a, "    if (G.combo % FORK_COMBO === 0) { if (G.mallet < FORK_MAX) { G.mallet++; K.pop('포크 +1', L.W / 2, L.toolY - 40, { size: 24, c1: '#d7f6ff', c2: '#3ec5ff' }); JE.sfx.coin(); } } /*FORK_V2*/\n" + a)
a = "const FEVER_DROPS = 8, COMBO_GRACE = 1, FEVER_EVERY = 6;"
assert s.count(a) == 1; s = s.replace(a, a + "\nconst FORK_COMBO = 10, FORK_MAX = 2; // v2: 포크는 콤보 10마다 1개, 최대 2개")
a = "    if (G.fever === FEVER_DROPS / 2) { G.next = WILD; K.pop('찰떡 한 개 더!', L.W / 2, L.dropY - 30, { size: 20, c1: '#fff', c2: '#ff9ad5' }); }\n"
assert s.count(a) == 1; s = s.replace(a, '')
REP2 = [
    ('">떡방아 타임</b>', '">디저트 타임</b>'),
    ("'광고를 보면 위쪽 두 줄의 떡을 비우고<br>떡메 1개를 더 받아요.'", "'광고를 보면 위쪽 두 줄을 비우고<br>포크 1개를 더 받아요.'"),
    ("'오늘 굳은 떡 {n}개 깨기'", "'오늘 각설탕 {n}개 깨기'"),
    ("'떡이 내려앉으며 또 붙게 만들면 연쇄 점수가 커져요.'", "'디저트가 내려앉으며 또 붙게 만들면 연쇄 점수가 커져요.'"),
    ("'떨어뜨릴 때마다 합체를 이어 가면 콤보 6에서 떡방아 타임이 터져요.'", "'떨어뜨릴 때마다 합체를 이어 가면 콤보 6에서 디저트 타임, 콤보 10에서 포크가 생겨요.'"),
    ("'낮은 떡은 구석에 모으고, 높은 떡은 가운데 아래에 두면 편해요.'", "'낮은 디저트는 구석에 모으고, 높은 디저트는 가운데 아래에 두면 편해요.'"),
    ("'연쇄 떡방아!!'", "'연쇄 디저트 타임!!'"),
    ("'떡잔치!'", "'디저트 파티!'"),
    ("'떡방아 타임 끝'", "'디저트 타임 끝'"),
    ("'떡방아 타임!'", "'디저트 타임!'"),
    ("`점수 ×2 · 찰떡 2개`", "`점수 ×2 · 스프링클 1개`"),
    ("'연쇄 3번을 만들면 떡메가 충전돼요'", "'콤보 10을 만들면 포크가 생겨요'"),
    ("fillText('찰떡'", "fillText('스프링클'"),
    ("'부술 떡을 눌러요'", "'콕 찍을 디저트를 눌러요'"),
    ("`떡메 ${G.mallet}개`", "`포크 ${G.mallet}개`"),
    ("`떡방아 ${G.fever}`", "`디저트 타임 ${G.fever}`"),
]
for a, b in REP2:
    c = s.count(a); assert c >= 1, a
    s = s.replace(a, b)
# 도구 그림(포크·스프링클·각설탕): _art_new/dessert/tool_*.png 가 있으면 교체
for key, fn in (('tteok_mallet', 'tool_fork.png'), ('tteok_wild', 'tool_sprinkle.png'), ('tteok_stone', 'tool_sugar.png')):
    p = art / fn
    if p.exists():
        b = base64.b64encode(p.read_bytes()).decode()
        s, n = re.subn(r"(JE\.art\.add\('%s',')data:image/\w+;base64,[A-Za-z0-9+/=]+'" % key, lambda m: m.group(1) + 'data:image/png;base64,' + b + "'", s, count=1)
        assert n == 1, key
s = s.replace("같은 떡이 닿으면", "같은 디저트가 닿으면", 1)
s = s.replace('<meta name="robots"', '<meta name="robots"', 1)
(dst_dir / 'index.html').write_text(s, encoding='utf-8')
shutil.copy(art / 'd10.png', dst_dir / 'icon.png')
print('ok', dst_dir / 'index.html', len(s))
