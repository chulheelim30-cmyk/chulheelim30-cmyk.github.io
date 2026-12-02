# 열풍 아이콘 (12-02, 고양이 없이): 같은 색 짝꿍 두 칸(3·7) + 노란 '10' 도장. 사용: python3 yeol_icon_v1.py <출력.png> [크기]
import sys
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 512
F = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
c = Image.new('RGB', (1024, 1024), (255, 248, 228)); d = ImageDraw.Draw(c)
for y in range(0, 1024, 64): d.line((0, y, 1024, y), fill=(226, 234, 246), width=4)
ink = (58, 58, 70)
def tile(x, y, s, col, num, rot=0):
    t = Image.new('RGBA', (s + 40, s + 40), (0, 0, 0, 0)); g = ImageDraw.Draw(t)
    g.rounded_rectangle((26, 30, s + 26, s + 30), s * 0.26, fill=(0, 0, 0, 60))
    g.rounded_rectangle((20, 20, s + 20, s + 20), s * 0.26, fill=col, outline=ink, width=14)
    w = (min(255, col[0] + 120), min(255, col[1] + 120), min(255, col[2] + 120))
    g.rounded_rectangle((20 + s * .16, 20 + s * .16, 20 + s * .84, 20 + s * .84), s * 0.18, fill=w)
    f = ImageFont.truetype(F, int(s * 0.56)); g.text((20 + s / 2, 20 + s / 2), num, font=f, fill=ink, anchor='mm')
    t = t.rotate(rot, resample=Image.BICUBIC, expand=True); c.paste(t, (x - t.width // 2, y - t.height // 2), t)
tile(330, 400, 380, (255, 196, 61), '3', 6); tile(690, 470, 380, (255, 196, 61), '7', -5)
s = Image.new('RGBA', (520, 520), (0, 0, 0, 0)); g = ImageDraw.Draw(s)
g.ellipse((20, 20, 500, 500), fill=(255, 210, 63), outline=ink, width=18)
g.ellipse((80, 80, 440, 440), outline=(255, 255, 255), width=10)
g.text((260, 250), '10', font=ImageFont.truetype(F, 230), fill=ink, anchor='mm')
s = s.rotate(8, resample=Image.BICUBIC); c.paste(s, (512 - 260 + 20, 760 - 260), s)
c.resize((N, N), Image.LANCZOS).save(out); print('ok', out)
