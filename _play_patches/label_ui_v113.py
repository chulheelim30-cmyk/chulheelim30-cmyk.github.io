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
TONE = {'dessertpung': ('#F27A9B', '#FCEFF0'), 'stonetower': ('#C99A3E', '#F6F0E2'), 'hapchyeoten': ('#F59A3C', '#FFF4E2')}  # 게임 색(버튼·테두리), 바탕색
gid = p.parent.name if p.parent.name in TONE else next((g for g in TONE if f"gameId: '{g}'" in s), None)  # 앱 폴더는 www 라서 gameId 로 찾음 (소원 돌탑은 아직 gameId 'jellystack' → 아래)
if gid is None and "gameId: 'jellystack'" in s and '소원 돌탑' in s: gid = 'stonetower'
if gid: icon += "window.LABEL_ACCENT='%s';window.LABEL_PAPER='%s';window.LABEL_NAME='%s';\n" % (TONE[gid] + ({'dessertpung': '디저트풍', 'stonetower': '소원 돌탑', 'hapchyeoten': '열풍'}[gid],))
if gid == 'dessertpung':  # 콤보 알약·포크 버튼도 크림 칩으로 (12-02 대표 '콤보 이런거 뒷배경 캐릭터 톤에 맞게')
    a = "  c.fillStyle = BC.deep; JE.roundRect(c, 0, 3, w, hgt, 14); c.fill();\n  c.fillStyle = G.fever ? '#ffd23f' : G.combo >= 3 ? '#36d6a0' : G.combo ? '#bfeeda' : '#fffdf6'; JE.roundRect(c, 0, 0, w, hgt, 14); c.fill(); // 낙서장 톤(어두운 알약 제거)\n  c.lineWidth = 2.5; c.strokeStyle = BC.deep; c.stroke();\n"
    assert s.count(a) == 1
    s = s.replace(a, "  B.chip(c, 0, 0, w, hgt, 14, G.fever ? '#FFE9A8' : G.combo >= 3 ? '#FFD9E3' : G.combo ? '#FFEFF3' : B.CREAM); /*LABEL_CHIP*/\n")
    a = "    c.fillStyle = BC.deep; JE.roundRect(c, m.x, m.y + 4, m.w, m.h, 16); c.fill();\n    c.fillStyle = on ? '#ff9ad5' : (G.mallet ? '#ffd23f' : 'rgba(255,255,255,.12)'); JE.roundRect(c, m.x, m.y + (on ? 3 : 0), m.w, m.h, 16); c.fill();\n    c.lineWidth = 3; c.strokeStyle = BC.deep; c.stroke();\n"
    assert s.count(a) == 1
    s = s.replace(a, "    B.chip(c, m.x, m.y + (on ? 3 : 0), m.w, m.h, 18, on ? '#FFD9E3' : (G.mallet ? '#FFF1C9' : B.CREAM)); /*LABEL_CHIP*/\n")
    s = s.replace("c.font = B.font(12, 800); c.textAlign = 'right'; c.textBaseline = 'middle'; c.fillStyle = BC.dark;\n    c.fillText('다음'", "c.font = B.font(12, 800); c.textAlign = 'right'; c.textBaseline = 'middle'; c.fillStyle = B.INK;\n    c.fillText('다음'")
i = s.find("JE.init({ gameId:"); assert i > 0
j = s.rfind('<script>', 0, i); assert j > 0
s = s[:j] + '<script>\n' + icon + js + '\n</script>\n' + s[j:]
p.write_text(s, encoding='utf-8'); print('ok', p)
