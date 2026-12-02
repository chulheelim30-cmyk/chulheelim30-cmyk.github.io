# 소원 돌탑 아이콘 (12-02, 고양이 없이): 산 배경 위에 납작 돌 3개 + 맨 위 황금 소원돌. 사용: python3 stone_icon_v1.py <돌 그림 폴더> <출력.png> [크기]
import sys
from PIL import Image, ImageDraw, ImageFilter
art, out = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 512
bg = Image.open(f'{art}/bg.jpg').convert('RGBA'); w, h = bg.size; m = min(w, h)
c = bg.crop(((w - m) // 2, h - m, (w + m) // 2, h)).resize((1024, 1024))
c.alpha_composite(Image.new('RGBA', c.size, (255, 251, 242, 90)))
def stone(f, W, cy):
    im = Image.open(f'{art}/{f}.png').convert('RGBA'); im = im.crop(im.getbbox()); im = im.resize((W, int(im.height * W / im.width)))
    im = im.resize((W, int(W * 0.36)))   # 게임과 같은 납작 비율
    c.alpha_composite(im, (512 - W // 2, cy - im.height // 2)); return im.height
y = 860
for f, W in (('s5', 640), ('s1', 560), ('s3', 480)):
    hh = int(W * 0.36); stone(f, W, y - hh // 2); y -= int(hh * 0.86)
glow = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse((300, y - 330, 724, y + 40), fill=(255, 230, 120, 150))
c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(60)))
hh = int(420 * 0.36); stone('s7', 420, y - hh // 2)
c.convert('RGB').resize((N, N), Image.LANCZOS).save(out); print('ok', out)
