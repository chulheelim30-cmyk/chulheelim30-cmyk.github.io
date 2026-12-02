# 소원 돌탑 v120 (12-02 대표 '첫 번째 돌 그림도 섞어줘, 그래야 재밌지'): 뾰족·울퉁불퉁한 실제 돌 8개를 색별로 섞음
#  카드마다 그 색의 돌 중 하나를 미리 뽑아 두고(카드 그림 = 떨어질 돌), 모양 비율대로 폭·높이가 정해짐. 판정(넓이 기준 무게중심)은 그대로
# 사용: python3 stone_variants_v120.py <index.html> <그림 폴더(_art_new/stone3)>
import sys, pathlib, base64
from PIL import Image
p = pathlib.Path(sys.argv[1]); art = pathlib.Path(sys.argv[2]); s = p.read_text(encoding='utf-8')
if 'VARIANTS_V120' in s: print('skip'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
POOL = {'red': ['pyramid', 'boulder'], 'blue': ['peak'], 'orange': ['spire'], 'green': ['mossyrock'], 'yellow': ['smooth']}  # 12-02 19:07 대표: 여러 개로 갈라진 돌(청석 조각 더미·자갈 더미)은 뺌
WF = {'pyramid': 0.78, 'boulder': 1.0, 'peak': 0.8, 'shards': 0.95, 'spire': 0.46, 'mossyrock': 0.9, 'smooth': 0.92, 'cluster': 0.85}
adds, dims = [], []
for names in POOL.values():
    for n in names:
        f = art / (n + '.png'); w, h = Image.open(f).size
        wf = WF[n]; hf = min(0.78, wf * h / w); wf = hf * w / h if hf < wf * h / w else wf
        adds.append("JE.art.add('x_%s','data:image/png;base64,%s');" % (n, base64.b64encode(f.read_bytes()).decode()))
        dims.append("x_%s:[%.3f,%.3f]" % (n, wf, hf))
i = s.find("JE.art.add('slab_"); assert i > 0
s = s[:i] + '\n'.join(adds) + '\n' + s[i:]
pool_js = '{' + ','.join("%s:[%s,%s]" % (k, "'slab_%s'" % k, ','.join("'x_%s'" % n for n in v)) for k, v in POOL.items()) + ",rainbow:['slab_rainbow']}"
rep("const dimsOf = fl => { const sh = (fl && SHAPE[fl.type]) || [1, 0.36]; return [L.FW * sh[0], L.FW * sh[1]]; };",
    "const XD = {%s}; /*VARIANTS_V120*/\nconst POOL = %s;\nconst artOf = fl => (fl && fl.art) || 'slab_' + (fl && fl.type);\nconst pickArt = t => { const a = POOL[t] || ['slab_' + t]; return a[Math.floor(G.rng() * a.length)]; };\nconst dimsOf = fl => { const sh = (fl && fl.art && XD[fl.art]) || (fl && SHAPE[fl.type]) || [1, 0.36]; return [L.FW * sh[0], L.FW * sh[1]]; };" % (','.join(dims), pool_js))
rep("  G.cards = [{ type: a, pop: 1 }, { type: b, pop: 1 }];", "  G.cards = [{ type: a, pop: 1, art: pickArt(a) }, { type: b, pop: 1, art: pickArt(b) }];")
rep("  G.falling = { x: m.x, y: m.yWorld, vy: 0, type, gold: m.gold };", "  G.falling = { x: m.x, y: m.yWorld, vy: 0, type, gold: m.gold, art: G.cards[G.pick].art };")
rep("  const floor = { x, type: f.type, lit,", "  const floor = { x, type: f.type, art: f.art, lit,")
s = s.replace("JE.art.has('slab_' + fl.type)", "JE.art.has(artOf(fl))")
s = s.replace("JE.art.draw(c, 'slab_' + fl.type, 0, ext / 2,", "JE.art.draw(c, artOf(fl), 0, ext / 2,")
rep("drawFloor(c, { type: mtype, lit: 3, sq: G.mover.sq, idx: n },", "drawFloor(c, { type: mtype, art: G.cards[G.pick].art, lit: 3, sq: G.mover.sq, idx: n },")
rep("if (G.falling) drawFloor(c, { type: G.falling.type, lit: 3, idx: n,", "if (G.falling) drawFloor(c, { type: G.falling.type, art: G.falling.art, lit: 3, idx: n,")
rep("JE.art.draw(c, 'slab_' + cd.type, 0, 0, iw * 1.05, ih * 1.05, { fit: 'stretch' })", "JE.art.draw(c, cd.art || 'slab_' + cd.type, 0, 0, iw * 1.05, ih * 1.05, { fit: 'contain' })")
p.write_text(s, encoding='utf-8'); print('ok', p)
