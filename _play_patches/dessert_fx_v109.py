# 디저트풍 v109 그림 효과 (12-02 대표: 챗GPT 손그림 효과) — 합체=생크림, 연쇄 2+=스프링클, 디저트 타임=슈가 파우더, 새 디저트=후광
# 원칙: 0.4~0.9초만, 디저트보다 약간 크게, 한 번에 하나씩. 사용: python3 dessert_fx_v109.py <index.html> <fx 폴더>
import sys, pathlib, base64
p = pathlib.Path(sys.argv[1]); fx = pathlib.Path(sys.argv[2]); s = p.read_text(encoding='utf-8')
if 'FXSTAMP_V109' in s: print('skip', p); sys.exit()
A = ''.join("JE.art.add('%s','data:image/png;base64,%s');\n" % (k, base64.b64encode((fx / (k + '.png')).read_bytes()).decode()) for k in ('fx_cream', 'fx_sprinkle', 'fx_sugar', 'fx_halo'))
def rep(a, b):
    global s; assert s.count(a) == 1, a; s = s.replace(a, b)
a = "  JE.fx.render = function (c) {\n    fxR(c);\n"
rep(a, a + "    if (JE.fx.st && JE.fx.st.length) { c.save(); c.setTransform(JE.dpr, 0, 0, JE.dpr, 0, 0); for (const q of JE.fx.st) { const k = q.t / q.life, sc = 0.7 + 0.4 * Math.min(1, k * 4), al = k < 0.5 ? 1 : (1 - k) / 0.5; c.globalAlpha = Math.max(0, al) * 0.95; JE.art.draw(c, q.key, q.x, q.y - (q.rise ? k * 20 : 0), q.w * sc, q.w * sc); } c.restore(); } /*FXSTAMP_V109*/\n")
a = "    FX.pops = FX.pops.filter(p => (p.t += dt) < p.life);\n"
rep(a, a + "    if (JE.fx.st) JE.fx.st = JE.fx.st.filter(q => (q.t += dt) < q.life); /*FXSTAMP_V109*/\n")
a = "function startFever() {\n"
rep(a, "function fxStamp(key, x, y, w, life, o = {}) { if (!(JE.art && JE.art.has(key))) return; const X = JE.fx; X.st = (X.st || []).filter(q => q.t < q.life * 0.5); X.st.push({ key, x, y, w, life, t: 0, rise: !!o.rise }); } // FXSTAMP_V109 한 번에 하나만 크게\n" + a + "  fxStamp('fx_sugar', L.W / 2, L.by + L.bh * 0.45, L.W * 0.8, 0.9); /*FXSTAMP_V109*/\n")
rep("    chainFx(chain, cxp(c), cyp(r), nl);\n", "    chainFx(chain, cxp(c), cyp(r), nl);\n    if (chain >= 2) fxStamp('fx_sprinkle', cxp(c), cyp(r), L.cs * 2.6, 0.55); else fxStamp('fx_cream', cxp(c), cyp(r), L.cs * 1.9, 0.4); /*FXSTAMP_V109*/\n")
a = "if (!G.seen[nl]) { G.seen[nl] = 1; "
rep(a, a + "fxStamp('fx_halo', cxp(c), cyp(r) - L.cs * 0.35, L.cs * 2.4, 0.9, { rise: true }); /*FXSTAMP_V109*/ ")
i = s.find("JE.art.add('icon_ad'"); assert i > 0; s = s[:i] + A + s[i:]
p.write_text(s, encoding='utf-8'); print('ok', p, len(s))
