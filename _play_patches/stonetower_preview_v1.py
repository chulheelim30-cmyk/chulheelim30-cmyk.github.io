"""소원 돌탑(가제) 시험판 v1 (12-02 대표: 젤리풍 → 소원 돌탑). 젤리풍을 복사해 젤리 판을 돌로, 배경을 산 정상으로.
사용: python3 stonetower_preview_v1.py <웹 저장소> <그림 폴더(s1~s7.png, bg.jpg)>   → play/stonetower/index.html
      앱: python3 stonetower_preview_v1.py - <그림 폴더> <원본 index.html> <결과 폴더>
- 그림: 제미나이 돌 7장(얼굴 없음, 납작) → 판 키 slab_* 자리. 얼굴은 코드(jellyFace)가 그림 → 돌이 좁아져도 얼굴은 안 찌그러짐
- 젤리 이음매(흘러내린 방울)는 돌에 안 맞아 끔
- 게임 ID는 jellystack 그대로(이름 정해지면 분리)"""
import sys, re, base64, pathlib, shutil
root = pathlib.Path(sys.argv[1]); art = pathlib.Path(sys.argv[2])
src = root / 'play' / 'jellystack' / 'index.html'; dst = root / 'play' / 'stonetower'
if len(sys.argv) > 4: src = pathlib.Path(sys.argv[3]); dst = pathlib.Path(sys.argv[4])
dst.mkdir(exist_ok=True)
s = src.read_text(encoding='utf-8')

# 1) 돌 그림 (판 종류 → 돌 번호)
MAP = {'yellow': 1, 'green': 2, 'red': 3, 'orange': 4, 'blue': 5, 'purple': 6, 'rainbow': 7}
for key, n in MAP.items():
    b = base64.b64encode((art / f's{n}.png').read_bytes()).decode()
    s, k = re.subn(r"(JE\.art\.add\('slab_%s',')data:image/\w+;base64,[A-Za-z0-9+/=]+'" % key, lambda m: m.group(1) + 'data:image/png;base64,' + b + "'", s, count=1)
    assert k == 1, key
# 산 배경 그림 추가 (깃발 그림 바로 앞)
bg = base64.b64encode((art / 'bg.jpg').read_bytes()).decode()
i = s.find("JE.art.add('flag'"); assert i > 0
s = s[:i] + "JE.art.add('bg_mtn','data:image/jpeg;base64," + bg + "');\n" + s[i:]

# 2) 이름·색
NEW = """const JELLY = { // 12-02 소원 돌탑: 키 이름은 코드 호환용, 실제는 돌
  red:    { name: '붉은 돌', color: '#c8735a' },
  orange: { name: '모래 돌', color: '#d8b98c' },
  yellow: { name: '화강암', color: '#b9b3a6' },
  green:  { name: '이끼 돌', color: '#86a85e' },
  blue:   { name: '청석', color: '#7a8ca0' },
  purple: { name: '분홍 수정', color: '#eaa9b6' },
};"""
s, k = re.subn(r"const JELLY = \{\n  red:.*?\n\};", lambda m: NEW, s, count=1, flags=re.S); assert k == 1
s = s.replace("JELLY.rainbow = { name: '무지개', color: '#ff9ad5', rainbow: true };", "JELLY.rainbow = { name: '황금 소원돌', color: '#f0c24a', rainbow: true };", 1)

# 3) 그리기: 돌 그림 뒤에 코드 얼굴, 젤리 이음매 끔, 산 배경
a = "    if (stacked) { // 이음매"; assert s.count(a) == 1; s = s.replace(a, "    if (false && stacked) { // 이음매(돌탑은 끔)")
a = "    else JE.art.draw(c, 'slab_' + fl.type, 0, ext / 2, w * 1.04, h * 1.04 + ext, { fit: 'stretch' });\n"
assert s.count(a) == 1
s = s.replace(a, a + "    jellyFace(c, w, h, mood, fl.idx); /*STONEFACE_V1*/\n")
a = "function render(c) {\n  JE.bg(c);\n  drawSkyline(c);"; assert s.count(a) == 1
s = s.replace(a, "function render(c) {\n  if (JE.art && JE.art.has('bg_mtn')) { const k = Math.max(L.W / 756, L.H / 1344); JE.art.draw(c, 'bg_mtn', L.W / 2, L.H / 2, 756 * k, 1344 * k); } else { JE.bg(c); drawSkyline(c); } /*MTNBG_V1*/")

# 3-1) 돌은 납작하게: 층 높이 FW×0.78(젤리) → FW×0.36(돌 그림 비율에 맞춤)
a = "FH = Math.round(FW * 0.78);"; assert s.count(a) == 1; s = s.replace(a, "FH = Math.round(FW * 0.36); /*FLATSTONE_V1*/")

# 4) 문구
REP = [("'젤리풍'", "'소원 돌탑'"), ("<title>젤리풍", "<title>소원 돌탑"),
       ("'젤리 피버!'", "'소원 피버!'"), (">젤리 피버</b>", ">소원 피버</b>"),
       ("'젤리탑이 똑바로!'", "'돌탑이 똑바로!'"), ("<h2>젤리탑이 무너졌어요!</h2>", "<h2>돌탑이 무너졌어요!</h2>"),
       ("젤리탑을 똑바로 세워 드려요.", "돌탑을 똑바로 세워 드려요."), ("'오늘의 젤리탑 결과'", "'오늘의 돌탑 결과'"),
       ("'황금 젤리! 꾹 맞추면 +100'", "'황금 소원돌! 꾹 맞추면 +100'"), ("'무지개!'", "'황금 소원돌!'"),
       ("톡! 눌러서 말랑 젤리를 쌓아요.", "톡! 눌러서 소원 돌을 쌓아요.")]
for x, y in REP:
    assert s.count(x) >= 1, x
    s = s.replace(x, y)
# 5) v2 소원 빌기 (12-02 대표 '몇 단마다 소원빌기, 간단하고 단순하게'): 10단마다 '소원 빌기! ★' + 소원 한 줄(고르기 없음), 결과에 소원 ★ 개수
a = "  if (st.worst > 1) { collapse(st.at); return; }\n"; assert s.count(a) == 1
s = s.replace(a, a + "  if (G.floors.length % 10 === 0) { const n = G.floors.length / 10; fxPop(`소원 빌기! ${'★'.repeat(Math.min(n, 5))}`, L.cx, L.H * 0.58, { big: 1, group: 'wish' + G.t, size: 40, c1: '#fff6c8', c2: '#f0a500', life: 1.5 }); fxPop(WISHES[(n - 1) % WISHES.length], L.cx, L.H * 0.58 + 46, { big: 1, group: 'wish' + G.t, size: 26, life: 1.5 }); JE.sfx.coin(); } /*WISH_V2*/\n")
a = "const FEVER_AT = 5, FEVER_SEC = 8;"; assert s.count(a) == 1
s = s.replace(a, a + "\nif (JE.sketch) { JE.sketch.peek = function () {}; JE.sketch.dash = function () {}; } // CALM_V3: 게임 중 고양이 말풍선(피버다냥 등) 끔\nconst WISHES = ['건강하게 해 주세요', '시험 붙게 해 주세요', '부자 되게 해 주세요', '행복하게 해 주세요', '사랑이 이뤄지게 해 주세요', '가족 모두 평안하게', '여행 가게 해 주세요', '하는 일 잘되게 해 주세요']; // WISH_V2")
a = "stats: [['높이', `${G.floors.length}단`],"; assert s.count(a) == 1
s = s.replace(a, "stats: [['높이', `${G.floors.length}단`], ['소원', `★ ${Math.floor(G.floors.length / 10)}`],")
# 6) v3 깔끔하게 (12-02 16:25 대표 '정신없어서 글씨가 하나도 안 보인다'): 작은 떠다니는 글자(+점수·같은 색 등) 없앰, 큰 글자는 한 번에 하나씩(원래 순서대로), 배경을 옅게 덮어 글자 대비 올림
a = "function fxPop(text, x, y, o = {}) {\n"; assert s.count(a) == 1
s = s.replace(a, a + "  if (!o.big) return; /*CALM_V3: 작은 글자는 안 띄움*/\n")
a = "JE.art.draw(c, 'bg_mtn', L.W / 2, L.H / 2, 756 * k, 1344 * k); }"; assert s.count(a) == 1
s = s.replace(a, "JE.art.draw(c, 'bg_mtn', L.W / 2, L.H / 2, 756 * k, 1344 * k); c.fillStyle = 'rgba(255,251,242,.42)'; c.fillRect(0, 0, L.W, L.H); }")
# 7) v4 그림 효과 (12-02 대표: 챗GPT 손그림 효과 4장) — 먼지(착지)·별 고리(꾹)·빛기둥(황금 소원돌)·돌 부스러기(무너짐). 기존 방울·별 입자는 줄임
FXA = ''.join("JE.art.add('%s','data:image/png;base64,%s');\n" % (k, base64.b64encode((art / (k + '.png')).read_bytes()).decode()) for k in ('fx_dust', 'fx_stars', 'fx_beam', 'fx_chips'))
i = s.find("JE.art.add('bg_mtn'"); assert i > 0; s = s[:i] + FXA + s[i:]
a = "FX.pops = FX.pops.filter(q => q.t < q.life);"; assert s.count(a) == 1
s = s.replace(a, a + " if (FX.st) { for (const q of FX.st) q.t += dt; FX.st = FX.st.filter(q => q.t < q.life); } /*FXSTAMP_V4*/")
a = "function fxRenderWorld(c) {\n"; assert s.count(a) == 1
s = s.replace(a, a + "  if (FX.st) for (const q of FX.st) { const k = q.t / q.life, sc = 0.75 + 0.35 * Math.min(1, k * 4), al = k < 0.55 ? 1 : (1 - k) / 0.45; c.save(); c.globalAlpha = Math.max(0, al); JE.art.draw(c, q.key, q.x, q.y + (q.fall ? k * 70 : 0) - (q.rise ? k * 24 : 0), q.w * sc, q.w * sc); c.restore(); } /*FXSTAMP_V4*/\n")
a = "const WISHES = ["; assert s.count(a) == 1
s = s.replace(a, "function fxStamp(key, x, y, w, life, o = {}) { if (!(JE.art && JE.art.has(key))) return; (FX.st || (FX.st = [])).push({ key, x, y, w, life, t: 0, fall: !!o.fall, rise: !!o.rise }); } // FXSTAMP_V4\n" + a)
a = "    fxDrops(p.x, py, jc, 16, 480); fxStars(p.x, py, 6 + Math.min(G.streak, 6));\n"; assert s.count(a) == 1
s = s.replace(a, "    fxStamp('fx_stars', p.x, py - L.FH * 0.2, L.FW * 1.25, 0.55); /*FXSTAMP_V4: 방울·별 입자 대신*/\n")
a = "  const p = { x: L.cx + x, y: sy(towerTopY()) }, jc = JELLY[f.type].color, py = p.y + L.FH * 0.5;\n"; assert s.count(a) == 1
s = s.replace(a, a + "  fxStamp('fx_dust', p.x, py + L.FH * 0.35, L.FW * 0.95, 0.4); if (f.gold || f.type === 'rainbow') fxStamp('fx_beam', p.x, py - L.FW * 0.35, L.FW * 1.1, 0.9, { rise: true }); /*FXSTAMP_V4*/\n")
a = "  fxPop('와르르!'"; assert s.count(a) == 1
s = s.replace(a, "  fxStamp('fx_chips', L.cx, sy(towerTopY()) + L.FH, L.FW * 1.3, 1.0, { fall: true }); /*FXSTAMP_V4*/\n" + a)
# v4-1 노란 동그라미(코드 고리)는 그림 효과와 겹쳐 정신없어서 뺌
for a in ["    fxRing(p.x, py, '#fff6b0', L.FW * 0.9, 12); fxRing(p.x, py, jc, L.FW * 1.3, 6, 0.6);\n", "fxRing(L.cx, sy(towerTopY() * 0.5), '#fff6b0', L.W * 0.7, 16, 0.7);"]:
    assert s.count(a) == 1, a; s = s.replace(a, '')
(dst / 'index.html').write_text(s, encoding='utf-8')
if len(sys.argv) <= 4:
    from PIL import Image
    im = Image.open(art / 'bg.jpg').convert('RGB'); w, h = im.size; im.crop((0, h - w, w, h)).resize((192, 192)).save(dst / 'icon.png')
print('ok', dst / 'index.html', len(s))
