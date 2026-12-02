# 디저트풍 아이콘에서 고양이 빼기 (12-02): 마카롱·두쫀쿠·탕후루 3개를 분홍 바탕에. 사용: python3 dessert_icon_nocat.py <그림 폴더> <출력.png> [크기]
import sys
from PIL import Image, ImageDraw
art, out = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 512
c = Image.new('RGBA', (1024, 1024), (255, 228, 236, 255))
d = ImageDraw.Draw(c); d.ellipse((140, 150, 884, 894), fill=(255, 243, 247, 255))
def put(f, w, x, y):
    im = Image.open(f'{art}/{f}.png').convert('RGBA'); im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()); k = w / max(im.size); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS); c.alpha_composite(im, (x - im.width // 2, y - im.height // 2))
put('d7', 520, 250, 470); put('d10', 560, 700, 430); put('d2', 560, 500, 690)
c.convert('RGB').resize((N, N), Image.LANCZOS).save(out); print('ok', out)
