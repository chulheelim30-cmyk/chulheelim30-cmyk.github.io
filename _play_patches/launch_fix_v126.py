# 1차 3종 출시 점검 v126 (12-02): 남아 있던 옛 이름 정리
#  - 소원 돌탑 게임 ID jellystack → stonetower (랭킹·최고점이 젤리풍과 섞이던 것, 서버 pung_games 에 stonetower 행 추가함)
#  - 랭킹 창 '풍년게임즈 랭킹' → '랭킹', 열풍 미션·결과의 '젤리' → '칸', LABEL_NAME 넣기
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'LAUNCHFIX_V126' in s: print('skip'); sys.exit()
NAME = {'dessertpung': '디저트풍', 'stonetower': '소원 돌탑', 'hapchyeoten': '열풍'}
if "gameId: 'jellystack'" in s and '소원 돌탑' in s:
    s = s.replace("JE.init({ gameId: 'jellystack',", "JE.init({ gameId: 'stonetower',", 1)
    s = s.replace("{ id: 'jellystack', name: '소원 돌탑', d: '톡! 말랑 젤리 탑 쌓기', c: [3, 0, 4], url: '../jellystack/' }", "{ id: 'stonetower', name: '소원 돌탑', d: '돌을 쌓고 소원 빌기', c: [3, 0, 4], url: '../stonetower/' }", 1)
gid = next(g for g in NAME if f"gameId: '{g}'" in s)
s = s.replace('>풍년게임즈 랭킹</span>', '>랭킹</span>')
if gid == 'hapchyeoten':
    for a, b in [("오늘 젤리 {n}개 터뜨리기", "오늘 칸 {n}개 터뜨리기"), ("['터뜨린 젤리',", "['터뜨린 칸',"), ("이웃한 젤리를 손가락으로 이어서", "이웃한 칸을 손가락으로 이어서")]:
        assert s.count(a) >= 1, a; s = s.replace(a, b)
if "window.LABEL_NAME" not in s:
    s = s.replace("window.LABEL_ACCENT=", "window.LABEL_NAME='%s';window.LABEL_ACCENT=" % NAME[gid], 1)
s = s.replace("JE.init({ gameId:", "/*LAUNCHFIX_V126*/JE.init({ gameId:", 1)
p.write_text(s, encoding='utf-8'); print('ok', p, gid)
