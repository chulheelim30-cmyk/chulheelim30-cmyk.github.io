# 소원 돌탑 v125 (12-02 대표 '돌이 납작해지지 않았으면'): 젤리 시절 말랑 효과(착지 때 눌렸다 펴짐, 숨쉬기, 떨어질 때 늘어남) 끔 → 돌은 단단하게
import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'NOSQUASH_V125' in s: print('skip'); sys.exit()
a = "c.scale(sxv * (1 - breathe), sqv * (1 + breathe));"; assert s.count(a) == 1
s = s.replace(a, "/*NOSQUASH_V125 돌은 안 눌림*/")
p.write_text(s, encoding='utf-8'); print('ok', p)
