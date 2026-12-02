# 디저트풍 v112 배경 (12-02 대표가 챗GPT로 받은 파스텔 카페 그림, 756x1344). 분홍 땡땡이 공장 벽(B.bg) 대신 카페 그림을 화면에 꽉 채움
# 사용: python3 dessert_bg_v112.py <index.html> <bg_cafe.jpg>
import sys, pathlib, base64
p = pathlib.Path(sys.argv[1]); s = p.read_text(encoding='utf-8')
if 'CAFEBG_V112' in s: print('skip'); sys.exit()
b = base64.b64encode(pathlib.Path(sys.argv[2]).read_bytes()).decode()
a = "function render(c) {\n  const { W, H } = L;\n  B.bg(c, 0);\n"; assert s.count(a) == 1
s = s.replace(a, "function render(c) {\n  const { W, H } = L;\n  if (JE.art && JE.art.has('bg_cafe')) { const k = Math.max(W / 756, H / 1344); JE.art.draw(c, 'bg_cafe', W / 2, k * 1344 / 2, 756 * k, 1344 * k); } else B.bg(c, 0); /*CAFEBG_V112*/\n")
i = s.find("JE.art.add('icon_ad'"); assert i > 0
s = s[:i] + "JE.art.add('bg_cafe','data:image/jpeg;base64," + b + "');\n" + s[i:]
p.write_text(s, encoding='utf-8'); print('ok', p)
