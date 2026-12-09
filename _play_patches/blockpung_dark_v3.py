#!/usr/bin/env python3
"""블락풍 디자인 v3 '밤 젤리': 크레용 낙서장 → 어두운 자주빛 차콜 배경 + 광택 젤리 블록
- 배경(보랏빛 차콜, 파랑 아님), 판·트레이·HUD·모달·홈 전부 다크 글라스 스타일, 블록은 선명한 6색 광택 젤리(보석 모양 아님, 둥근 젤리)
- 줄 지울 때 빛줄기가 쓸고 지나감, 크레용 지그재그·낙서 폭발은 이 게임에서만 끔(다른 게임은 그대로)
"""
import pathlib, sys
P = pathlib.Path(__file__).resolve().parent.parent / 'play/blockpung/index.html'; s = P.read_text(encoding='utf-8')
if 'DARK_V3' in s: print('already'); sys.exit(0)
def rep(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)

# 0) 색·플래그
rep("const COLORS = JE.brand.JELLY.slice(0, 6); // 풍년 공통 6색", r"""const COLORS = JE.brand.JELLY.slice(0, 6); // 풍년 공통 6색
/* DARK_V3 밤 젤리: 선명한 6색 (저장은 색 번호라 호환) */
const DK = true;
['#ff4d7a', '#ff9a2e', '#ffd534', '#3fd68a', '#3db8ff', '#a56bff'].forEach((c, i) => { COLORS[i] = c; });
document.documentElement.classList.add('dk'); document.body.classList.add('dk');
{ const st = document.createElement('style'); st.id = 'dk-css'; st.textContent = `
body.dk,html.dk,html.dk body{background:#0f0b18!important}
body.dk .je-ov{background:rgba(8,5,16,.66)!important}
body.dk .je-card{background:linear-gradient(#30254a,#1e1731)!important;color:#f4effb!important;border:1.5px solid rgba(255,255,255,.16)!important;border-radius:28px!important;box-shadow:0 24px 60px rgba(0,0,0,.65),inset 0 1px 0 rgba(255,255,255,.14),0 0 40px rgba(150,90,255,.18)!important;transform:none!important}
body.dk .je-card::before{display:none!important}
body.dk .je-btns{background:linear-gradient(rgba(30,23,49,0),#1e1731 16px)!important}
body.dk .je-card h2{color:#fff!important;text-shadow:0 2px 12px rgba(190,140,255,.45)}
body.dk .je-card p{color:#c9bde3!important}
body.dk .je-card p b{color:#fff!important}
body.dk .je-big{color:#fff!important;text-shadow:0 0 22px rgba(255,190,80,.5)!important}
body.dk .je-btn{color:#2a1a00!important;border:0!important;border-radius:18px!important;background:linear-gradient(#ffe680,#ffb81f)!important;box-shadow:0 5px 0 #b97800,0 10px 22px rgba(255,170,30,.28),inset 0 2px 0 rgba(255,255,255,.7)!important}
body.dk .je-btn:active{transform:translateY(4px)!important;box-shadow:0 1px 0 #b97800,inset 0 2px 0 rgba(255,255,255,.7)!important}
body.dk .je-btn.ad,body.dk .je-btn.alt{background:linear-gradient(#8fe8ff,#2fa9ff)!important;color:#06243a!important;box-shadow:0 5px 0 #1a6fa8,0 10px 22px rgba(60,180,255,.25),inset 0 2px 0 rgba(255,255,255,.7)!important}
body.dk .je-btn.ghost{background:rgba(255,255,255,.1)!important;color:#f4effb!important;box-shadow:0 4px 0 rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.18)!important}
body.dk .je-toast{background:rgba(40,30,66,.96)!important;color:#fff!important;border:1.5px solid rgba(255,255,255,.2)!important;box-shadow:0 8px 24px rgba(0,0,0,.5)!important}
body.dk .je-tag{background:rgba(255,255,255,.14)!important;color:#fff!important;border:0!important}
body.dk .je-tag.pg-new{background:linear-gradient(#ffe680,#ffb81f)!important;color:#2a1a00!important}
body.dk .je-rank li{color:#f4effb!important}
body.dk .je-rank li:nth-child(odd){background:rgba(255,255,255,.06)!important}
body.dk .pg-mark{background:rgba(255,255,255,.1)!important;border:1.5px solid rgba(255,255,255,.22)!important;color:#d8cdf0!important}
body.dk .pg-mark b{color:#fff!important}
body.dk .pg-title{color:#fff!important;background:linear-gradient(#fff 10%,#ffe27a 55%,#ff9a3d);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;text-shadow:none!important;filter:drop-shadow(0 4px 0 rgba(0,0,0,.45)) drop-shadow(0 0 16px rgba(255,170,70,.45));transform:none!important}
body.dk .pg-dot{border:0!important;background-image:linear-gradient(rgba(255,255,255,.5),rgba(255,255,255,0) 55%,rgba(0,0,0,.22))!important;box-shadow:0 0 12px currentColor,inset 0 1px 0 rgba(255,255,255,.7)!important;border-radius:10px!important}
body.dk .pg-best{background:rgba(255,255,255,.1)!important;border:1.5px solid rgba(255,255,255,.2)!important;color:#d8cdf0!important}
body.dk .pg-best b{color:#ffd23f!important}
body.dk .pg-grade{border:0!important;color:#2a1a00!important;background-image:linear-gradient(rgba(255,255,255,.55),rgba(255,255,255,0) 60%)!important;box-shadow:0 0 24px rgba(255,200,80,.4)!important}
body.dk .pg-stats span{background:rgba(255,255,255,.1)!important;border:0!important;color:#d8cdf0!important}
body.dk .pg-stats span b{color:#fff}
body.dk .pg-say,body.dk .pg-tip{color:#d8cdf0!important}
body.dk .je-btn:not(.ghost):not(.ad):not(.alt){background:linear-gradient(#ffe680,#ffb81f)!important}
body.dk .je-card,body.dk .je-card button{font-family:inherit}
body.dk .pk-row button{background:rgba(255,255,255,.1)!important;border:1.5px solid rgba(255,255,255,.22)!important;color:#f4effb!important;box-shadow:none!important;border-radius:16px!important}
body.dk .pk-row b{color:#ffd23f!important}
body.dk .pk-mis li{background:rgba(255,255,255,.08)!important;border:1px solid rgba(255,255,255,.14)!important;color:#f4effb!important}
body.dk .pk-mis li.done{background:rgba(63,214,138,.16)!important}
body.dk .pk-mis .bar{background:rgba(255,255,255,.12)!important;border:0!important}
body.dk .pk-mis .bar i{background:linear-gradient(#7af0b4,#3fd68a)!important}
body.dk .pk-mis .r{color:#c9bde3!important}
body.dk .pk-mis .rr{background:#3db8ff!important;border:0!important;color:#05243a!important}
body.dk .pk-stamps span{background:rgba(255,255,255,.08)!important;border:1px dashed rgba(255,255,255,.3)!important;color:#c9bde3!important}
body.dk .pk-stamps span.on{background:#ffd23f!important;color:#2a1a00!important;border-style:solid!important}
body.dk .pk-games a{background:rgba(255,255,255,.08)!important;border:1px solid rgba(255,255,255,.18)!important;color:#f4effb!important}
body.dk .pk-games small,body.dk .pk-note{color:#c9bde3!important}
body.dk .pk-banner,body.dk .gz-banner{background:rgba(255,210,63,.1)!important;border:1.5px dashed rgba(255,210,63,.5)!important;color:#ffe9a0!important}
body.dk .pr-card{background:linear-gradient(#30254a,#1e1731)!important;color:#f4effb!important;border:1.5px solid rgba(255,255,255,.16)!important;border-radius:28px!important;box-shadow:0 24px 60px rgba(0,0,0,.65)!important}
body.dk .pr-card::before{display:none!important}
body.dk .pr-tag{background:rgba(255,255,255,.14)!important;color:#fff!important;border:0!important}
body.dk .pr-tabs button{background:rgba(255,255,255,.08)!important;color:#f4effb!important;border:1px solid rgba(255,255,255,.2)!important}
body.dk .pr-tabs button.on{background:#ffd23f!important;color:#2a1a00!important;box-shadow:none!important}
body.dk .pr-list li:nth-child(odd){background:rgba(255,255,255,.06)!important}
body.dk .pr-list li.me{background:rgba(255,210,63,.2)!important;outline:1.5px solid #ffd23f!important}
body.dk .pr-list .r,body.dk .pr-list .x,body.dk .pr-list li.msg{color:#c9bde3!important}
body.dk .pr-mine,body.dk .pr-me,body.dk .pr-join p,body.dk .pr-small{color:#c9bde3!important}
body.dk .pr-me b,body.dk .pr-mine b{color:#ffd23f!important}
body.dk .pr-join{background:rgba(255,255,255,.06)!important;border:1.5px dashed rgba(255,255,255,.3)!important}
body.dk .pr-join input{background:rgba(0,0,0,.3)!important;color:#fff!important;border:1.5px solid rgba(255,255,255,.25)!important}
body.dk .pr-btn{background:linear-gradient(#ffe680,#ffb81f)!important;color:#2a1a00!important;border:0!important;box-shadow:0 4px 0 #b97800!important}
body.dk .pr-btn.g{background:rgba(255,255,255,.1)!important;color:#f4effb!important;box-shadow:none!important}
body.dk .pr-homecta{background:rgba(255,210,63,.12)!important;border:1.5px dashed rgba(255,210,63,.55)!important;color:#ffe9a0!important;border-radius:16px!important}
body.dk .pr-homecta b{color:#ffd23f!important}
body.dk .pr-inv-h,body.dk .pr-h{color:#fff!important}
body.dk .pr-link{color:#8fd0ff!important}
body.dk .pr-pinwarn{background:rgba(255,77,122,.12)!important;color:#ffd0dc!important}
`; document.head.appendChild(st); }
const dkRG = (c, x, y, r, a, b) => { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, a); g.addColorStop(1, b); return g; };""")

# 1) 블록: 광택 젤리 스프라이트
rep("function sprite(col, s, face) {\n  s = Math.max(4, Math.round(s));", r"""function dkSprite(col, s, face) {
  s = Math.max(4, Math.round(s));
  const key = 'dk' + col + s + (face ? 'f' : ''); if (SPR[key]) return SPR[key];
  const pad = Math.ceil(s * 0.4), d = JE.dpr, cv = document.createElement('canvas');
  cv.width = (s + pad * 2) * d; cv.height = (s + pad * 2) * d;
  const c = cv.getContext('2d'); c.scale(d, d); c.translate(pad, pad);
  const r = s * 0.26;
  c.save(); c.shadowColor = col; c.shadowBlur = s * 0.3; c.shadowOffsetY = s * 0.05; c.globalAlpha = 0.5; c.fillStyle = col; rr(c, s * 0.06, s * 0.06, s * 0.88, s * 0.88, r); c.fill(); c.restore();
  const g = c.createLinearGradient(0, 0, 0, s); g.addColorStop(0, JE.shade(col, 0.3)); g.addColorStop(0.5, col); g.addColorStop(1, JE.shade(col, -0.26));
  c.fillStyle = g; rr(c, 0, 0, s, s, r); c.fill();
  c.save(); rr(c, 0, 0, s, s, r); c.clip();
  c.fillStyle = 'rgba(0,0,0,.14)'; c.fillRect(0, s * 0.8, s, s * 0.2);
  c.fillStyle = dkRG(c, s * 0.5, s * 1.05, s * 0.7, 'rgba(255,255,255,.22)', 'rgba(255,255,255,0)'); c.fillRect(0, s * 0.5, s, s * 0.5);
  const lw = Math.max(1.5, s * 0.08), rg = c.createLinearGradient(0, 0, s * 0.4, s); rg.addColorStop(0, 'rgba(255,255,255,.75)'); rg.addColorStop(0.45, 'rgba(255,255,255,0)'); rg.addColorStop(1, 'rgba(0,0,0,.28)');
  c.strokeStyle = rg; c.lineWidth = lw; rr(c, lw / 2, lw / 2, s - lw, s - lw, r); c.stroke();
  c.restore();
  const hg = c.createLinearGradient(0, s * 0.08, 0, s * 0.34); hg.addColorStop(0, 'rgba(255,255,255,.9)'); hg.addColorStop(1, 'rgba(255,255,255,.12)');
  c.fillStyle = hg; rr(c, s * 0.14, s * 0.1, s * 0.52, s * 0.2, s * 0.1); c.fill();
  c.fillStyle = 'rgba(255,255,255,.75)'; c.beginPath(); c.arc(s * 0.8, s * 0.24, s * 0.045, 0, Math.PI * 2); c.fill();
  c.lineWidth = Math.max(1.2, s * 0.04); c.strokeStyle = JE.shade(col, -0.5); rr(c, c.lineWidth / 2, c.lineWidth / 2, s - c.lineWidth, s - c.lineWidth, r); c.stroke();
  if (face) {
    const ink = JE.shade(col, -0.62), lw2 = Math.max(1.3, s * 0.06);
    c.strokeStyle = ink; c.lineWidth = lw2; c.lineCap = 'round';
    c.beginPath(); c.arc(s * 0.35, s * 0.5, s * 0.08, Math.PI * 1.1, Math.PI * 1.9); c.stroke();
    c.beginPath(); c.arc(s * 0.65, s * 0.5, s * 0.08, Math.PI * 1.1, Math.PI * 1.9); c.stroke();
    c.beginPath(); c.arc(s * 0.5, s * 0.58, s * 0.07, 0.15 * Math.PI, 0.85 * Math.PI); c.stroke();
    c.fillStyle = 'rgba(255,255,255,.35)';
    c.beginPath(); c.ellipse(s * 0.22, s * 0.62, s * 0.1, s * 0.06, 0, 0, Math.PI * 2); c.fill();
    c.beginPath(); c.ellipse(s * 0.78, s * 0.62, s * 0.1, s * 0.06, 0, 0, Math.PI * 2); c.fill();
  }
  return (SPR[key] = { cv, pad, s });
}
function sprite(col, s, face) {
  if (DK) return dkSprite(col, s, face);
  s = Math.max(4, Math.round(s));""")
rep("  if (JE.sketch) { // 11-22 손그림 크레용 블록", "  if (JE.sketch && !DK) { // 11-22 손그림 크레용 블록")
# 회색(막힘) 연출: 스프라이트 경로의 어두운 덮개 색을 보랏빛으로
rep("c.fillStyle = '#26332f'; rr(c, -s / 2, -s / 2, s, s, s * 0.29); c.fill(); }", "c.fillStyle = '#1a1326'; rr(c, -s / 2, -s / 2, s, s, s * 0.26); c.fill(); }")

# 2) 배경·판·칸·트레이·HUD
rep("function render(c) {\n  const { W, H } = L;\n  B.bg(c, 0);\n", r"""function dkBg(c) {
  const { W, H } = L, g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#2a1d44'); g.addColorStop(0.55, '#171024'); g.addColorStop(1, '#0d0914');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.fillStyle = dkRG(c, W * 0.5, L.by + L.bs * 0.5, Math.max(W, H) * 0.62, 'rgba(120,70,210,.30)', 'rgba(120,70,210,0)'); c.fillRect(0, 0, W, H);
  if (BG) for (const sp of BG.spots) { c.save(); c.translate(sp.x, sp.y); c.globalAlpha = 0.5; c.fillStyle = sp.g; c.fillRect(-sp.rad, -sp.rad, sp.rad * 2, sp.rad * 2); c.restore(); }
  const r = JE.rng(11); c.fillStyle = '#fff';
  for (let i = 0; i < 28; i++) { const x = r() * W, y = r() * H, a = 0.12 + 0.2 * (0.5 + 0.5 * Math.sin(G.t * 1.6 + i * 1.7)); c.globalAlpha = a; c.beginPath(); c.arc(x, y, 0.8 + r() * 1.2, 0, Math.PI * 2); c.fill(); }
  c.globalAlpha = 1;
}
function dkPanel(c, x, y, w, h, r) {
  c.save(); c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 24; c.shadowOffsetY = 8;
  const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#3a2d58'); g.addColorStop(1, '#241a3a'); c.fillStyle = g; rr(c, x, y, w, h, r); c.fill(); c.restore();
  c.lineWidth = 1.6; const sg = c.createLinearGradient(0, y, 0, y + h); sg.addColorStop(0, 'rgba(255,255,255,.35)'); sg.addColorStop(1, 'rgba(255,255,255,.06)'); c.strokeStyle = sg; rr(c, x + 0.8, y + 0.8, w - 1.6, h - 1.6, r); c.stroke();
}
function dkHud(c, rowY, score, best, W) {
  const sf = JE.safe, bx = 18 + sf.left, pr = B.pauseRect(rowY, W), scTxt = Math.round(score).toLocaleString(), bestTxt = Math.max(best, Math.round(score)).toLocaleString();
  c.textBaseline = 'middle'; c.textAlign = 'left';
  c.font = B.font(11, 800); c.fillStyle = 'rgba(255,255,255,.5)'; c.fillText('BEST', bx, rowY - 9);
  c.font = B.font(20, 800); c.fillStyle = '#ffd23f'; c.fillText(bestTxt, bx, rowY + 9);
  const bw = Math.max(c.measureText(bestTxt).width, 36) + bx, half = Math.min(W / 2 - bw, pr.x - W / 2) - 8;
  let fs = 52; c.font = B.font(fs, 900); const tw0 = c.measureText(scTxt).width; if (tw0 > half * 2) fs = Math.max(24, Math.floor(52 * half * 2 / tw0));
  c.save(); c.textAlign = 'center'; c.font = B.font(fs, 900); c.shadowColor = 'rgba(200,140,255,.7)'; c.shadowBlur = 18; c.fillStyle = '#fff'; c.fillText(scTxt, W / 2, rowY + 3); c.restore();
  const cx = pr.x + pr.w / 2, cy = pr.y + pr.h / 2, R = 19;
  c.fillStyle = 'rgba(255,255,255,.1)'; c.beginPath(); c.arc(cx, cy, R, 0, Math.PI * 2); c.fill(); c.lineWidth = 1.5; c.strokeStyle = 'rgba(255,255,255,.3)'; c.stroke();
  c.fillStyle = '#fff'; rr(c, cx - 6.5, cy - 7, 4.4, 14, 2); c.fill(); rr(c, cx + 2.1, cy - 7, 4.4, 14, 2); c.fill();
  return pr;
}
function render(c) {
  const { W, H } = L;
  dkBg(c);
""")
rep("B.panel(c, L.bx - fr, L.by - fr, L.bs + fr * 2, L.bs + fr * 2, 20);", "dkPanel(c, L.bx - fr, L.by - fr, L.bs + fr * 2, L.bs + fr * 2, 22);")
rep("    if (JE.sketch) JE.sketch.cell(c, cellX(col) + 2, cellY(r) + 2, s - 4, s - 4, s * 0.22);\n    else { c.fillStyle = 'rgba(0,0,0,.22)'; rr(c, cellX(col), cellY(r), s, s, s * 0.29); c.fill(); }",
    "    { c.fillStyle = (r + col) % 2 ? 'rgba(12,8,24,.42)' : 'rgba(12,8,24,.52)'; rr(c, cellX(col) + 1, cellY(r) + 1, s - 2, s - 2, s * 0.24); c.fill(); c.strokeStyle = 'rgba(255,255,255,.07)'; c.lineWidth = 1; rr(c, cellX(col) + 1.5, cellY(r) + 1.5, s - 3, s - 3, s * 0.24); c.stroke(); } // DARK_V3")
rep("    B.tray(c, L.trayY - 14, G.t);", "    { const ty = L.trayY - 14, tg = c.createLinearGradient(0, ty, 0, H); tg.addColorStop(0, 'rgba(48,36,78,.92)'); tg.addColorStop(1, 'rgba(18,12,30,.96)'); c.fillStyle = tg; c.fillRect(0, ty, W, H - ty); c.fillStyle = 'rgba(255,255,255,.16)'; c.fillRect(0, ty, W, 1.5); } // DARK_V3")
rep("c.fillStyle = BC.sub;\n    const hint =", "c.fillStyle = 'rgba(255,255,255,.55)';\n    const hint =")
rep("    B.hudBand(c, JE.safe.top + 88);\n    B.hudRow(c, rowY, G.scoreShown, G.best || 0);", "    dkHud(c, rowY, G.scoreShown, G.best || 0, W);")
# 배지: 다크 글라스
rep("badges.push({ t: `콤보 x${G.combo}${G.miss ? ' ' + '•'.repeat(3 - G.miss) : ''}`, fg: BC.soda, sk: '#1f86c4' });\n    badges.push({ t: '같은 색 줄 x2', fg: BC.pink, sk: '#d6457f' });",
    "badges.push({ t: `콤보 x${G.combo}${G.miss ? ' ' + '•'.repeat(3 - G.miss) : ''}`, fg: '#7ee0ff', sk: '#7ee0ff' });\n    badges.push({ t: '같은 색 줄 x2', fg: '#ff9ad5', sk: '#ff9ad5' });")
rep("badges.forEach((b, i) => { if (JE.sketch) {", "badges.forEach((b, i) => { if (JE.sketch && !DK) {")
rep("c.fillStyle = JE.sketch ? (b.sk || BC.ink) : b.fg;", "c.fillStyle = (JE.sketch && !DK) ? (b.sk || BC.ink) : b.fg;")
# 3) 줄 지우는 빛줄기, 크레용 효과 끄기
rep("    if (JE.sketch && k < 0.8) { c.save(); c.globalAlpha = 1 - k / 0.8; JE.sketch.zigzag(c, x, y, w, h, gl.k === 'r', gl.same ? '#ff7ab8' : '#ffc93a'); c.restore(); }",
    """    if (k < 0.9) { c.save(); rr(c, x, y, w, h, 12); c.clip(); const p = Math.min(1, k / 0.7), horiz = gl.k === 'r', len = horiz ? w : h, pos = (horiz ? x : y) + len * p - len * 0.12, th = len * 0.34; // DARK_V3 빛줄기
      const lg = horiz ? c.createLinearGradient(pos - th, 0, pos + th, 0) : c.createLinearGradient(0, pos - th, 0, pos + th); lg.addColorStop(0, 'rgba(255,255,255,0)'); lg.addColorStop(0.5, gl.same ? 'rgba(255,170,225,.95)' : 'rgba(255,255,255,.95)'); lg.addColorStop(1, 'rgba(255,255,255,0)');
      c.globalAlpha = 1 - k / 0.9; c.fillStyle = lg; c.fillRect(x, y, w, h); c.restore(); }""")
rep("if (q.burst && JE.sketch) {", "if (q.burst && JE.sketch && !DK) {")
P.write_text(s, encoding='utf-8'); print('OK')
