#!/usr/bin/env python3
"""블락풍 UI/UX v4: Google Stitch 시안("Blockpung Mobile UI Redesign", 6화면+컴포넌트 시트)을 게임에 옮김
- 폰트 Jua(제목·숫자) + Noto Sans KR, HUD(트로피 BEST·점수·유리 일시정지), 콤보 알약(금색)·같은 색 줄 알약(보라 테두리)
- 판(어두운 카드·분리된 칸)·평평한 광택 젤리, 트레이는 둥근 카드 + 아래 안내 문구
- 콤보 단계 알약(쫀득쫀득 초록·탱글탱글 주황·풍년 대폭발 금색), 올 클리어 큰 장면(금·보라 고리 + 풍년이 원 + 무지개 글자 + 금색 보너스 알약)
- 홈 전체 화면(젤리 3개 로고·금색 시작 버튼·카드 2개·닉네임 배너), 특수 젤리 안내 창(처음 나올 때)
"""
import pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent / 'play/blockpung/index.html'; s = P.read_text(encoding='utf-8')
if 'STITCH_V4' in s: print('already'); sys.exit(0)
def rep(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)

# ---------- 폰트 + CSS ----------
rep("const DK = true;", r"""const DK = true;
/* STITCH_V4 폰트: Jua(제목·숫자) + Noto Sans KR. 로컬 파일 우선, 없으면 구글 폰트 */
const DKF = '"Jua","Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif';
JE.FONT = DKF;
{ const st = document.createElement('style'); st.id = 'dk-font';
  st.textContent = "@font-face{font-family:'Jua';font-display:swap;src:url(fonts/jua-korean-400.woff2) format('woff2');unicode-range:U+AC00-D7A3,U+1100-11FF,U+3130-318F}@font-face{font-family:'Jua';font-display:swap;src:url(fonts/jua-latin-400.woff2) format('woff2');unicode-range:U+0000-00FF,U+2000-206F,U+20AC,U+2122}";
  document.head.appendChild(st);
  const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'https://fonts.googleapis.com/css2?family=Jua&family=Noto+Sans+KR:wght@400;500;700&display=swap'; document.head.appendChild(l);
  try { document.fonts.load('20px Jua'); } catch (e) {} }""")
rep("body.dk .pg-say,body.dk .pg-tip{color:#d8cdf0!important}\n", r"""body.dk .pg-say,body.dk .pg-tip{color:#d8cdf0!important}
body.dk,body.dk .je-card,body.dk .je-card *,body.dk .pr-card,body.dk .pr-card *,body.dk .je-toast,body.dk #bp-home,body.dk #bp-home *{font-family:'Jua','Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif!important;font-weight:400!important}
body.dk .je-card p,body.dk .pk-note{font-family:'Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif!important}
body.dk .je-btn{border-radius:999px!important;font-size:20px!important}
body.dk .je-card{border-radius:24px!important;background:linear-gradient(#2b2138,#211a2e)!important;border:1px solid rgba(255,255,255,.1)!important}
#bp-home{position:fixed;inset:0;z-index:50;display:flex;flex-direction:column;box-sizing:border-box;padding:calc(var(--sat,0px) + 14px) 16px calc(var(--sab,0px) + 16px);overflow-y:auto;color:#f5ecff;background:radial-gradient(120% 70% at 50% 28%,rgba(120,70,210,.32),rgba(120,70,210,0) 70%),linear-gradient(#22183a,#150e22 60%,#0e0916);-webkit-overflow-scrolling:touch}
body.gz-has-banner #bp-home{padding-bottom:calc(var(--sab,0px) + 74px)}
#bp-home .bh-top{display:flex;justify-content:space-between;align-items:center}
#bp-home .bh-best{display:flex;align-items:center;gap:8px;padding:9px 16px;border-radius:999px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);font-size:16px;color:#ffd23f}
#bp-home .bh-gear{width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.08);color:#fff;font-size:20px;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0}
#bp-home .bh-mid{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:210px;text-align:center}
#bp-home .bh-jel{display:flex;gap:6px;margin-bottom:6px;align-items:flex-end}
#bp-home .bh-jel i{display:block;width:44px;height:44px;border-radius:13px;box-shadow:inset 0 3px 0 rgba(255,255,255,.55),inset 0 -4px 0 rgba(0,0,0,.18),0 8px 18px rgba(0,0,0,.4);position:relative}
#bp-home .bh-jel i::after{content:'';position:absolute;left:7px;top:6px;width:18px;height:8px;border-radius:6px;background:rgba(255,255,255,.6)}
#bp-home .bh-jel i:nth-child(1){background:#ff4d7a;transform:rotate(-9deg)}
#bp-home .bh-jel i:nth-child(2){background:#ffd534;width:52px;height:52px;margin:0 -2px}
#bp-home .bh-jel i:nth-child(3){background:#3fd68a;transform:rotate(8deg)}
#bp-home h1{margin:10px 0 4px;font-size:56px;line-height:1;color:#ffd23f;text-shadow:0 3px 0 rgba(0,0,0,.35),0 0 24px rgba(255,200,60,.35)}
#bp-home .bh-sub{margin:0 0 14px;color:#c9bde3;font-size:15px}
#bp-home .bh-chip{display:inline-flex;align-items:center;gap:8px;padding:6px 16px 6px 6px;border-radius:999px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);font-size:14px;color:#efe6ff}
#bp-home .bh-chip img{width:32px;height:32px;border-radius:50%;object-fit:cover;background:#2a2038;border:1.5px solid #ffd23f}
#bp-home .bh-act{display:flex;flex-direction:column;gap:10px}
#bp-home button.bh-go{border:0;border-radius:999px;padding:17px;font-size:24px;color:#241a00;background:linear-gradient(#ffe680,#ffc21f);box-shadow:0 6px 0 #b97800,0 12px 28px rgba(255,190,40,.3),inset 0 2px 0 rgba(255,255,255,.7);cursor:pointer}
#bp-home button.bh-go:active{transform:translateY(4px);box-shadow:0 2px 0 #b97800}
#bp-home button.bh-go2{border-radius:999px;padding:15px;font-size:19px;color:#f5ecff;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);cursor:pointer}
#bp-home .pk-row{display:flex;gap:10px;margin:2px 0 0}
#bp-home .pk-row button{flex:1;text-align:left;padding:14px 14px!important;border-radius:20px!important;min-height:66px;font-size:17px!important;line-height:1.3;background:rgba(255,255,255,.07)!important;border:1px solid rgba(255,255,255,.14)!important;color:#f5ecff!important}
#bp-home .pk-row b{display:block;color:#3fd68a!important;font-size:15px}
#bp-home .pk-row button:first-child b{color:#ffd23f!important}
#bp-home .pk-note{margin:8px 0 0;text-align:center;color:#c9bde3!important;font-size:13px}
#bp-home .pr-homecta{width:100%;margin:2px 0 0!important;font-size:16px!important;text-align:left!important;padding:14px 16px!important;animation:none!important}
.bp-sp{display:flex;align-items:center;gap:12px;text-align:left;margin:8px 0;padding:10px 12px;border-radius:18px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.12)}
.bp-sp img{width:44px;height:44px;flex:none}.bp-sp b{display:block;font-size:17px;color:#fff}.bp-sp span{font-size:13px;color:#c9bde3;font-family:'Noto Sans KR',sans-serif!important}
""")

# ---------- 콤보 단계: 알약 ----------
rep("const COMBO_NAMES = [[10, '풍년 대폭발!', '#ff4d6d'], [7, '탱글탱글!', '#ff9a4d'], [5, '말랑말랑!', '#ffc93a'], [3, '쫀득쫀득!', '#3ec5ff']];",
    "const COMBO_NAMES = [[8, '풍년 대폭발!', '#ffd23f'], [5, '탱글탱글!', '#ff9a2e'], [3, '쫀득쫀득!', '#3fd68a']];")
rep("COMBO_NAMES[3]", "COMBO_NAMES[COMBO_NAMES.length - 1]")
rep("  if (combo === tier[0] || combo >= 10) fxPop(tier[1], L.W / 2, L.by + L.bs * 0.5, { size: 40 + Math.min(combo, 12), c1: '#fff', c2: tier[2], life: 1.1, delay: 0.12, wobble: true, rot: -0.04 });",
    "  if (combo === tier[0] || combo >= 10) fxPop(tier[1], L.W / 2, L.by + L.bs * 0.5, { size: 34 + Math.min(combo, 8), life: 1.1, delay: 0.12, wobble: true, rot: -0.04, pill: tier[2] });")
rep("    if (G.combo >= 2) fxPop(JE.sketch ? `쫀득 ${G.combo}!` : `콤보 x${G.combo}`, L.W / 2, L.by - 14, { size: 20 + Math.min(G.combo, 8), life: 0.7, c1: '#e8fbff', c2: '#3ec5ff', delay: 0.06, burst: null });",
    "    if (G.combo >= 2) fxPop(`콤보 x${G.combo}!`, L.bx + L.bs - 62, L.by + 2, { size: 20, life: 0.9, delay: 0.06, pill: '#ffd23f', rot: 0.07, burst: null });")
rep("  FX.pops.push({ text, x: clamp(x, size * 2, L.W - size * 2), y, size,", "  FX.pops.push({ pill: o.pill || null, text, x: clamp(x, size * 2, L.W - size * 2), y, size,")
rep("    if (q.burst && JE.sketch && !DK) {", r"""    if (q.pill) { c.font = `400 ${q.size}px ${JE.FONT}`; const pw = c.measureText(q.text).width + q.size * 1.3, ph = q.size * 1.65; // STITCH_V4 알약
      c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = 14; c.shadowOffsetY = 4; c.fillStyle = q.pill; rr(c, -pw / 2, -ph / 2, pw, ph, ph / 2); c.fill(); c.shadowColor = 'transparent';
      c.fillStyle = 'rgba(255,255,255,.35)'; rr(c, -pw / 2 + ph * 0.3, -ph / 2 + ph * 0.1, pw - ph * 0.6, ph * 0.22, ph * 0.11); c.fill();
      c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#241a00'; c.fillText(q.text, 0, q.size * 0.06); c.restore(); continue; }
    if (q.burst && JE.sketch && !DK) {""")

# ---------- 판·블록·트레이·HUD ----------
rep("  const r = s * 0.26;\n  c.save(); c.shadowColor = col; c.shadowBlur = s * 0.3; c.shadowOffsetY = s * 0.05; c.globalAlpha = 0.5; c.fillStyle = col; rr(c, s * 0.06, s * 0.06, s * 0.88, s * 0.88, r); c.fill(); c.restore();",
    "  const r = s * 0.22; /* STITCH_V4 평평한 광택 젤리: 번짐 없이 또렷하게 */\n  c.save(); c.shadowColor = 'rgba(0,0,0,.45)'; c.shadowBlur = s * 0.12; c.shadowOffsetY = s * 0.07; c.fillStyle = col; rr(c, s * 0.02, s * 0.02, s * 0.96, s * 0.96, r); c.fill(); c.restore();")
rep("function dkPanel(c, x, y, w, h, r) {\n  c.save(); c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 24; c.shadowOffsetY = 8;\n  const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#3a2d58'); g.addColorStop(1, '#241a3a'); c.fillStyle = g; rr(c, x, y, w, h, r); c.fill(); c.restore();\n  c.lineWidth = 1.6; const sg = c.createLinearGradient(0, y, 0, y + h); sg.addColorStop(0, 'rgba(255,255,255,.35)'); sg.addColorStop(1, 'rgba(255,255,255,.06)'); c.strokeStyle = sg; rr(c, x + 0.8, y + 0.8, w - 1.6, h - 1.6, r); c.stroke();\n}",
    "function dkPanel(c, x, y, w, h, r) {\n  c.save(); c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = 22; c.shadowOffsetY = 8; c.fillStyle = '#1b1328'; rr(c, x, y, w, h, r); c.fill(); c.restore();\n  c.lineWidth = 1.5; c.strokeStyle = 'rgba(255,255,255,.12)'; rr(c, x + 0.75, y + 0.75, w - 1.5, h - 1.5, r); c.stroke();\n}")
rep("{ c.fillStyle = (r + col) % 2 ? 'rgba(12,8,24,.42)' : 'rgba(12,8,24,.52)'; rr(c, cellX(col) + 1, cellY(r) + 1, s - 2, s - 2, s * 0.24); c.fill(); c.strokeStyle = 'rgba(255,255,255,.07)'; c.lineWidth = 1; rr(c, cellX(col) + 1.5, cellY(r) + 1.5, s - 3, s - 3, s * 0.24); c.stroke(); } // DARK_V3",
    "{ c.fillStyle = '#251b33'; rr(c, cellX(col) + 1, cellY(r) + 1, s - 2, s - 2, s * 0.2); c.fill(); } // STITCH_V4")
rep("    { const ty = L.trayY - 14, tg = c.createLinearGradient(0, ty, 0, H); tg.addColorStop(0, 'rgba(48,36,78,.92)'); tg.addColorStop(1, 'rgba(18,12,30,.96)'); c.fillStyle = tg; c.fillRect(0, ty, W, H - ty); c.fillStyle = 'rgba(255,255,255,.16)'; c.fillRect(0, ty, W, 1.5); } // DARK_V3",
    "    { const ty = L.trayY - 12, th = L.trayH + 24; c.fillStyle = 'rgba(255,255,255,.05)'; rr(c, L.bx, ty, L.bs, th, 22); c.fill(); c.lineWidth = 1.2; c.strokeStyle = 'rgba(255,255,255,.11)'; rr(c, L.bx + 0.6, ty + 0.6, L.bs - 1.2, th - 1.2, 22); c.stroke(); } // STITCH_V4")
rep("""    c.font = `700 12px ${JE.FONT}`; c.textAlign = 'center'; c.fillStyle = 'rgba(255,255,255,.55)';""", """    c.font = `400 13px ${JE.FONT}`; c.textAlign = 'center'; c.fillStyle = 'rgba(245,236,255,.62)';""")
# HUD
a = s.index("function dkHud(c, rowY, score, best, W) {"); b = s.index("function render(c) {")
s = s[:a] + r"""function dkHud(c, rowY, score, best, W) { // STITCH_V4
  const sf = JE.safe, bx = 18 + sf.left, pr = B.pauseRect(rowY, W), scTxt = Math.round(score).toLocaleString(), bestTxt = Math.max(best, 0).toLocaleString();
  c.textBaseline = 'middle'; c.textAlign = 'left';
  c.save(); c.translate(bx + 9, rowY + 2); c.fillStyle = '#ffd23f'; c.beginPath(); c.moveTo(-8, -9); c.lineTo(8, -9); c.lineTo(7, 0); c.quadraticCurveTo(6, 5, 0, 6); c.quadraticCurveTo(-6, 5, -7, 0); c.closePath(); c.fill();
  c.fillRect(-1.6, 5, 3.2, 5); c.fillRect(-5, 9, 10, 2.6); c.strokeStyle = '#ffd23f'; c.lineWidth = 2; c.beginPath(); c.arc(-9, -4, 4, Math.PI * 0.5, Math.PI * 1.5); c.stroke(); c.beginPath(); c.arc(9, -4, 4, -Math.PI * 0.5, Math.PI * 0.5); c.stroke(); c.restore();
  c.font = `400 16px ${JE.FONT}`; c.fillStyle = 'rgba(245,236,255,.78)'; c.fillText(bestTxt, bx + 26, rowY + 3);
  const bw = c.measureText(bestTxt).width + bx + 30, half = Math.min(W / 2 - bw, pr.x - W / 2) - 8;
  let fs = 46; c.font = `400 ${fs}px ${JE.FONT}`; const tw0 = c.measureText(scTxt).width; if (tw0 > half * 2) fs = Math.max(24, Math.floor(46 * half * 2 / tw0));
  c.save(); c.textAlign = 'center'; c.font = `400 ${fs}px ${JE.FONT}`; c.shadowColor = 'rgba(255,210,63,.35)'; c.shadowBlur = 16; c.fillStyle = score > best && best > 0 ? '#ffd23f' : '#f5ecff'; c.fillText(scTxt, W / 2, rowY + 3); c.restore();
  const cx = pr.x + pr.w / 2, cy = pr.y + pr.h / 2, R = 22;
  c.fillStyle = 'rgba(255,255,255,.08)'; c.beginPath(); c.arc(cx, cy, R, 0, Math.PI * 2); c.fill(); c.lineWidth = 1.2; c.strokeStyle = 'rgba(255,255,255,.18)'; c.stroke();
  c.fillStyle = '#f5ecff'; rr(c, cx - 7, cy - 8, 4.6, 16, 1.6); c.fill(); rr(c, cx + 2.4, cy - 8, 4.6, 16, 1.6); c.fill();
  return pr;
}
""" + s[b:]
# 배지(알약)
rep("badges.forEach((b, i) => { if (JE.sketch && !DK) {", "badges.forEach((b, i) => { if (DK) { if (i === 0 && G.combo >= 2) { c.fillStyle = '#ffd23f'; rr(c, bx, by, ws[i], 24, 12); c.fill(); c.fillStyle = '#241a00'; } else { c.fillStyle = 'rgba(165,107,255,.14)'; rr(c, bx, by, ws[i], 24, 12); c.fill(); c.lineWidth = 1.4; c.strokeStyle = '#a56bff'; rr(c, bx + 0.7, by + 0.7, ws[i] - 1.4, 22.6, 11.3); c.stroke(); c.fillStyle = '#e2d0ff'; } c.textAlign = 'center'; c.fillText(b.t, bx + ws[i] / 2, by + 13); bx += ws[i] + 8; return; } if (JE.sketch && !DK) {")
rep("c.font = B.font(12, 800); c.textBaseline = 'middle';\n    const ws = badges.map", "c.font = `400 13px ${JE.FONT}`; c.textBaseline = 'middle';\n    const ws = badges.map")

# ---------- 올 클리어 큰 장면 ----------
a = s.index("  if (FX.big) { // SPECIAL_V1 올 클리어 큰 장면"); b = s.index("  if (FX.flash > 0) { c.fillStyle = `rgba(${FX.flashCol}", a)
s = s[:a] + r"""  if (FX.big) { // STITCH_V4 올 클리어 큰 장면
    const q = FX.big.t, k = q / 2.4, a = k < 0.1 ? k / 0.1 : k > 0.8 ? (1 - k) / 0.2 : 1, sc = q < 0.45 ? JE.ease.outBack(Math.min(1, q / 0.45)) : 1, cx = W / 2, cy = L.by + L.bs * 0.48;
    c.save(); c.fillStyle = `rgba(15,9,25,${0.62 * a})`; c.fillRect(0, 0, W, H);
    c.globalAlpha = a; c.lineWidth = 2; c.strokeStyle = 'rgba(255,210,63,.55)'; c.beginPath(); c.arc(cx, cy, L.bs * 0.5 * sc + Math.sin(q * 3) * 3, 0, Math.PI * 2); c.stroke();
    c.strokeStyle = 'rgba(165,107,255,.6)'; c.beginPath(); c.arc(cx, cy, L.bs * 0.37 * sc, 0, Math.PI * 2); c.stroke();
    const mr = L.bs * 0.13 * sc, my = cy - L.bs * 0.2; c.fillStyle = '#241a30'; c.beginPath(); c.arc(cx, my, mr, 0, Math.PI * 2); c.fill();
    c.save(); c.beginPath(); c.arc(cx, my, mr - 2, 0, Math.PI * 2); c.clip(); try { JE.art && JE.art.draw(c, 'pungi_cheer', cx, my + mr * 0.1, mr * 2.3, mr * 2.3); } catch (e) {} c.restore();
    c.lineWidth = 3; c.strokeStyle = '#ffd23f'; c.beginPath(); c.arc(cx, my, mr, 0, Math.PI * 2); c.stroke();
    const fs = Math.min(W * 0.14, 58) * sc; c.font = `400 ${fs}px ${JE.FONT}`; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineWidth = fs * 0.18; c.strokeStyle = 'rgba(20,10,30,.85)'; c.strokeText(FX.big.text, cx, cy + L.bs * 0.06);
    const tw = c.measureText(FX.big.text).width, g = c.createLinearGradient(cx - tw / 2, 0, cx + tw / 2, 0); COLORS.forEach((col, i) => g.addColorStop(i / 5, col)); c.fillStyle = g; c.fillText(FX.big.text, cx, cy + L.bs * 0.06);
    const bt = '+1,000 보너스', bf = 22 * sc; c.font = `400 ${bf}px ${JE.FONT}`; const bw = c.measureText(bt).width + 44, bh = bf * 1.9, by2 = cy + L.bs * 0.22;
    c.shadowColor = 'rgba(255,190,40,.5)'; c.shadowBlur = 18; c.fillStyle = '#ffd23f'; rr(c, cx - bw / 2, by2 - bh / 2, bw, bh, bh / 2); c.fill(); c.shadowColor = 'transparent'; c.fillStyle = '#241a00'; c.fillText(bt, cx, by2 + 1);
    c.restore();
  }
""" + s[b:]
rep("      FX.big = { t: 0, text: '올 클리어!' }; for (let q = 0; q < 3; q++) fxRing(L.W / 2, L.by + L.bs / 2, COLORS[q * 2], L.bs * 0.5, 14, 0.9 + q * 0.2); fxStars(L.W / 2, L.by + L.bs / 2, 40, '#fff6b0');\n      if (JE.sketch) FX.pungi = { t: 0, say: '대풍년!!', mood: 'love' }; // SPECIAL_V1",
    "      FX.big = { t: 0, text: '올 클리어!' }; fxStars(L.W / 2, L.by + L.bs / 2, 40, '#fff6b0'); // STITCH_V4")
rep("      fxPop('+1000', L.W / 2, L.by + L.bs * 0.32 + 56, { size: 34, c1: '#fff', c2: '#ffd23f', life: 1.6, delay: 0.35 });\n", "")
rep("if (FX.big.t > 2.2) FX.big = null;", "if (FX.big.t > 2.4) FX.big = null;")

# ---------- 특수 젤리 안내 창 ----------
rep("    if (!JE.store.get('spSeen', 0)) { JE.store.set('spSeen', 1); setTimeout(() => JE.ui.toast('특수 젤리가 나왔어요! 그 칸이 줄과 함께 지워지면 펑!'), 700); }",
    "    if (!JE.store.get('spSeen', 0)) { JE.store.set('spSeen', 1); setTimeout(() => spGuide(), 700); }")
rep("function drawCube(c, x, y, s, col, o = {}) {", r"""function spIcon(sp) { // STITCH_V4 안내용 아이콘 (캔버스 → 그림)
  const z = 56, cv = document.createElement('canvas'), d = 2; cv.width = cv.height = z * d; const c = cv.getContext('2d'); c.scale(d, d);
  const col = sp === 'bomb' ? COLORS[1] : sp === 'line' ? COLORS[4] : COLORS[5], sprc = dkSprite(col, 44, false);
  c.drawImage(sprc.cv, (z - 44) / 2 - sprc.pad, (z - 44) / 2 - sprc.pad, 44 + sprc.pad * 2, 44 + sprc.pad * 2); c.save(); c.translate(z / 2, z / 2); spGlyph(c, 44, sp); c.restore(); return cv.toDataURL();
}
function spGuide() {
  const rows = [['bomb', '폭탄 젤리', '줄과 함께 지워지면 주변 3×3 칸을 한꺼번에 터뜨려요.'], ['line', '줄 지우개', '지워지는 순간 가로줄과 세로줄을 통째로 지워요.'], ['rainbow', '무지개 젤리', '판에서 가장 많은 색 블록을 모두 없애요.']];
  const was = G.state; if (was === 'play') G.state = 'pause';
  JE.ui.modal('<h2>특수 젤리가 나왔어요!</h2><p>반짝이는 칸이 줄과 함께 지워지면 펑!</p>' + rows.map(r => `<div class="bp-sp"><img src="${spIcon(r[0])}"><div><b>${r[1]}</b><span>${r[2]}</span></div></div>`).join(''), [{ label: '알겠어요', onClick: () => { if (was === 'play') G.state = 'play'; } }]);
}
function drawCube(c, x, y, s, col, o = {}) {""")

# ---------- 홈 전체 화면 ----------
rep("function home() {\n  G.state = 'home'; G.drag = null;", r"""function home() { // STITCH_V4 홈 전체 화면
  G.state = 'home'; G.drag = null; demoBoard();
  const old = document.getElementById('bp-home'); if (old) old.remove();
  const sv = JE.store.get('save', null), el = document.createElement('div'); el.id = 'bp-home';
  const face = JE.art ? JE.art.tag('pungi_face', '') : '';
  el.innerHTML = `<div class="bh-top"><div class="bh-best">🏆 BEST ${Number(JE.best.get('main') || 0).toLocaleString()}</div><button class="bh-gear" data-act="snd" aria-label="소리">${JE.audio.muted ? '🔇' : '🔊'}</button></div>
    <div class="bh-mid"><div class="bh-jel"><i></i><i></i><i></i></div><h1>블락풍</h1><p class="bh-sub">밤하늘 아래 쫀득한 8×8 젤리 퍼즐</p><div class="bh-chip">${face}<span>오늘도 쫀득하게 한 판 어때요?</span></div></div>
    <div class="bh-act">${sv ? '<button class="bh-go" data-act="resume">이어서 하기</button><button class="bh-go2" data-act="new">새로 시작</button>' : '<button class="bh-go" data-act="new">▶ 시작하기</button>'}<button class="bh-go2" data-act="rank">🏆 랭킹 보기</button>${JE.kit.meta.homeExtra()}${(window.PungRank && PungRank.homeCTA) ? PungRank.homeCTA() : ''}</div>`;
  document.body.appendChild(el);
  const close = () => el.remove();
  el.querySelectorAll('[data-act]').forEach(b => b.onclick = e => { e.stopPropagation(); JE.sfx.tap && JE.sfx.tap(); const a = b.dataset.act;
    if (a === 'resume') { close(); start(true); } else if (a === 'new') { close(); start(false); } else if (a === 'rank') openRanking(); else if (a === 'snd') { b.textContent = JE.audio.toggle() ? '🔇' : '🔊'; } });
  JE.kit.meta.bind({ el, close });
  banner(true);
}
function homeOld() {
  G.state = 'home'; G.drag = null;""")
P.write_text(s, encoding='utf-8'); print('OK')
