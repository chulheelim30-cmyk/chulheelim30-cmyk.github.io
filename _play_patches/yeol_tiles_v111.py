# 열풍 v111 칸 그림 교체 (12-02 대표가 챗GPT로 받은 손그림 칸). 짝꿍 색 5개 칸에만 씀 (폭탄 칸은 기존 표시 유지: 색이 짝 정보라서)
# 사용: python3 yeol_tiles_v111.py <index.html> <칸 그림 폴더: t_pink,t_orange,t_yellow,t_blue,t_purple.png>
import sys, pathlib, base64
p = pathlib.Path(sys.argv[1]); d = pathlib.Path(sys.argv[2]); s = p.read_text(encoding='utf-8')
if 'YEOL_TILES_V111' in s: print('skip'); sys.exit()
M = {'tile_a': 't_pink', 'tile_b': 't_orange', 'tile_c': 't_yellow', 'tile_e': 't_blue', 'tile_k': 't_purple'}
A = '/*YEOL_TILES_V111*/' + ''.join("JE.art.add('%s','data:image/png;base64,%s');" % (k, base64.b64encode((d / (v + '.png')).read_bytes()).decode()) for k, v in M.items()) + '\n'
a = "const COLS = 7, ROWS = 10;\n"; assert s.count(a) == 1; s = s.replace(a, A + a)
p.write_text(s, encoding='utf-8'); print('ok', p)
