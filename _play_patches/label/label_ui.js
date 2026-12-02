/* LABEL_UI_V113 (12-02 대표 '위에 시간 글씨 등 전체적으로 바꿔야'): 1차 출시 3종(디저트풍·소원 돌탑·열풍)을 풍년게임즈 공책 스타일에서
 * 깔끔한 퍼즐 레이블 스타일로. 손글씨(Gaegu)→굵은 고딕, 공책 줄·빨간 여백선·연필 테두리 없앰, 위 점수 띠·아래 안내 띠는 흰 반투명 둥근 판,
 * 홈·결과 창의 고양이·'풍년게임즈' 배지·게임 중 고양이 말풍선 없앰. 게임 규칙·점수는 그대로. */
(function () {
  'use strict';
  const JE = window.JE, B = JE && JE.brand, S = JE && JE.sketch; if (!JE || !B || !S) return;
  const F = '"Pretendard","Apple SD Gothic Neo","Noto Sans KR","Noto Sans CJK KR","Malgun Gothic",system-ui,sans-serif';
  // 12-02 18:25 대표 '캐릭터 톤에 맞게': 검정·회색 대신 코코아 글씨, 크림 판, 게임 색 테두리 (수채·색연필 캐릭터와 어울리게)
  const INK = '#4A3A33', SUB = '#9C8C80', CREAM = '#FFFBF4', rr = JE.roundRect;
  JE.FONT = F; B.FONT = F;
  B.font = (size, w = 900) => `${w >= 600 ? 800 : 500} ${size}px ${F}`;
  Object.assign(B.C, { text: INK, ink: INK, deep: INK, sub: SUB });
  S.C.ink = INK; S.C.sub = SUB;
  const ac = () => window.LABEL_ACCENT || (S.theme && S.theme.ac) || '#FF7A59';
  const rgba = (h, a) => { const n = [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); return `rgba(${n[0]},${n[1]},${n[2]},${a})`; };
  const chip = (c, x, y, w, h, r, fill) => { c.save(); c.shadowColor = 'rgba(74,58,51,.12)'; c.shadowBlur = 8; c.shadowOffsetY = 2; c.fillStyle = fill || CREAM; rr(c, x, y, w, h, r); c.fill(); c.shadowColor = 'transparent'; c.lineWidth = 1.5; c.strokeStyle = rgba(ac(), .45); rr(c, x + .75, y + .75, w - 1.5, h - 1.5, r); c.stroke(); c.restore(); };
  B.chip = chip; B.CREAM = CREAM; B.INK = INK; B.accent = ac; B.rgba = rgba;
  const shadow = (c, on) => { if (on) { c.shadowColor = 'rgba(74,58,51,.12)'; c.shadowBlur = 18; c.shadowOffsetY = 4; } else { c.shadowColor = 'transparent'; c.shadowBlur = 0; c.shadowOffsetY = 0; } };
  // 배경: 줄 없는 부드러운 그라데이션 (게임이 자기 그림을 그리면 그게 우선)
  B.bg = function (c, cam = 0, W = JE.W, H = JE.H) {
    const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#FFFDF8'); g.addColorStop(1, window.LABEL_PAPER || '#FBF3E6');
    c.fillStyle = g; c.fillRect(0, 0, W, H);
  };
  JE.bg = c => B.bg(c, 0);
  B.panel = function (c, x, y, w, h, r = 18, o = {}) {
    if (!(w > 2 && h > 2)) return;
    c.save(); shadow(c, true); c.fillStyle = o.fill || 'rgba(255,251,244,.95)'; rr(c, x, y, w, h, Math.min(r + 4, 24)); c.fill(); shadow(c, false); c.lineWidth = 2; c.strokeStyle = rgba(ac(), .35); rr(c, x + 1, y + 1, w - 2, h - 2, Math.min(r + 4, 24)); c.stroke(); c.restore();
  };
  B.hudBand = function (c, bandH, W = JE.W) {
    const s = JE.safe, y = (s.top || 0) + 8, h = bandH - y - 4; if (h < 20) return;
    chip(c, 10 + (s.left || 0), y, W - 20 - (s.left || 0) - (s.right || 0), h, 22, 'rgba(255,251,244,.92)');
  };
  B.tray = function (c, y, t = 0, W = JE.W, H = JE.H) {
    chip(c, 0, y, W, H - y + 30, 22, 'rgba(255,251,244,.94)');
  };
  B.pill = function (c, x, y, w, label, val, col = INK, h = 30) {
    chip(c, x, y, w, h, h / 2);
    c.textBaseline = 'middle';
    c.font = B.font(11, 500); c.fillStyle = SUB; c.textAlign = 'left'; c.fillText(label, x + 12, y + h / 2 + 1);
    c.font = B.font(14, 800); c.fillStyle = (col === '#fff' || col === '#ffffff') ? INK : col; c.textAlign = 'right'; c.fillText(val, x + w - 12, y + h / 2 + 1);
  };
  B.pauseBtn = function (c, cx, cy) {
    c.save(); c.shadowColor = 'rgba(74,58,51,.12)'; c.shadowBlur = 8; c.shadowOffsetY = 2; c.fillStyle = CREAM; c.beginPath(); c.arc(cx, cy, 19, 0, Math.PI * 2); c.fill(); c.shadowColor = 'transparent'; c.lineWidth = 1.5; c.strokeStyle = rgba(ac(), .45); c.stroke();
    c.fillStyle = INK; rr(c, cx - 6, cy - 7, 4, 14, 2); c.fill(); rr(c, cx + 2, cy - 7, 4, 14, 2); c.fill(); c.restore();
  };
  B.hudRow = function (c, rowY, score, best, W = JE.W) {
    const s = JE.safe, bx = 24 + (s.left || 0), bestTxt = Math.max(best, Math.round(score)).toLocaleString();
    c.textBaseline = 'middle'; c.textAlign = 'left';
    c.font = B.font(10, 800); c.fillStyle = SUB; c.fillText('BEST', bx, rowY - 8);
    c.font = B.font(15, 800); c.fillStyle = INK; c.fillText(bestTxt, bx, rowY + 9);
    const bw = Math.max(c.measureText(bestTxt).width, 30) + 12;
    const pr = B.pauseRect(rowY, W), scTxt = Math.round(score).toLocaleString();
    const half = Math.min(W / 2 - (bx + bw), pr.x - W / 2) - 8;
    let fs = 38; c.font = B.font(fs); const tw0 = c.measureText(scTxt).width; if (tw0 > half * 2) fs = Math.max(22, Math.floor(fs * half * 2 / tw0));
    c.textAlign = 'center'; c.font = B.font(fs); c.fillStyle = INK; c.fillText(scTxt, W / 2, rowY + 2);
    B.pauseBtn(c, pr.x + pr.w / 2, pr.y + pr.h / 2);
    return pr;
  };
  B.gauge = function (c, x, y, w, k, col = '#36d6a0', h = 12) {
    if (!(w > 4)) return; const kk = Math.max(0, Math.min(1, k));
    c.save(); c.fillStyle = 'rgba(74,58,51,.10)'; rr(c, x, y, w, h, h / 2); c.fill();
    if (w * kk > h) { c.fillStyle = col; rr(c, x, y, w * kk, h, h / 2); c.fill(); }
    c.restore();
  };
  if (JE.kit) JE.kit.badges = function (c, list, y) {
    c.font = B.font(12, 800); c.textBaseline = 'middle';
    const ws = list.map(b => c.measureText(b.t).width + 24), tot = ws.reduce((a, x) => a + x, 0) + (list.length - 1) * 8;
    let bx = JE.W / 2 - tot / 2;
    list.forEach((b, i) => { chip(c, bx, y, ws[i], 24, 12); c.fillStyle = INK; c.textAlign = 'center'; c.fillText(b.t, bx + ws[i] / 2, y + 12.5); bx += ws[i] + 8; });
  };
  // 12-02 대표 '이것도 바꾸자': '풍년게임즈 더보기'(도장판·-풍 이름·풍년이) → 레이블의 '다른 게임' (1차 3종만, 나머지는 출시 예정)
  const M = JE.kit && JE.kit.meta;
  if (M) {
    const L3 = [{ id: 'dessertpung', name: '디저트풍', d: '떨어뜨려 유행 디저트 합체' }, { id: 'stonetower', name: '소원 돌탑', d: '돌을 쌓고 소원 빌기' }, { id: 'hapchyeoten', name: '열풍', d: '같은 색 둘이면 10!' }];
    const fixBtn = h => typeof h === 'string' ? h.replace(/(data-pk="games">)[^<]*(<b>[^<]*<\/b>)?/g, '$1다른 게임') : h;
    ['homeExtra', 'resultExtra'].forEach(k => { const f = M[k]; if (typeof f === 'function') M[k] = function () { return fixBtn(f.apply(this, arguments)); }; });
    M.openGames = function () {
      try { M.css && M.css(); } catch (e) {}
      const here = location.pathname.split('/').filter(Boolean).slice(-1)[0];
      const list = L3.filter(g => g.id !== here && g.id !== JE.gameId);
      const card = g => `<a href="../${g.id}/" target="_blank" rel="noopener" data-g="${g.id}" class="lb-game"><img src="../${g.id}/icon.png" alt=""><span><b>${g.name}</b><small>${g.d}</small></span></a>`;
      const m = JE.ui.modal(`<h2>다른 게임</h2><div class="lb-games">${list.map(card).join('')}</div><p class="lb-soon">새 게임 7종 출시 예정</p>`, [{ label: '닫기', cls: 'ghost' }]);
      m.el && m.el.querySelectorAll('[data-g]').forEach(el => el.addEventListener('click', e => {
        JE.sfx.tap(); const AIT = window.__AIT__, g = L3.find(x => x.id === el.dataset.g);
        if (AIT && AIT.openGame) { e.preventDefault(); try { AIT.openGame(g.id, g.name); } catch (er) {} }
      }));
    };
  }
  // 도전장(공유 그림): 공책·풍년이 대신 크림 카드 + 게임 아이콘 (12-02 출시 점검)
  if (M) {
    const icoImg = new Image(); if (window.LABEL_ICON) icoImg.src = window.LABEL_ICON;
    M.cardCanvas = function (score, best) {
      const W = 1080, H = 1350, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
      const c = cv.getContext('2d'), A = ac(), name = window.LABEL_NAME || document.title.split('·')[0].trim();
      c.fillStyle = window.LABEL_PAPER || '#FBF3E6'; c.fillRect(0, 0, W, H);
      c.fillStyle = CREAM; rr(c, 60, 60, W - 120, H - 120, 56); c.fill(); c.lineWidth = 6; c.strokeStyle = rgba(A, .35); rr(c, 63, 63, W - 126, H - 126, 54); c.stroke();
      if (icoImg.complete && icoImg.naturalWidth) { c.save(); rr(c, W / 2 - 130, 150, 260, 260, 64); c.clip(); c.drawImage(icoImg, W / 2 - 130, 150, 260, 260); c.restore(); }
      c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = A; c.font = `800 44px ${F}`; c.fillText('도전장', W / 2, 480);
      c.fillStyle = INK; c.font = `900 104px ${F}`; c.fillText(name, W / 2, 590);
      c.fillStyle = SUB; c.font = `700 46px ${F}`; c.fillText('내 점수', W / 2, 730);
      c.fillStyle = INK; c.font = `900 190px ${F}`; c.fillText(Number(score).toLocaleString(), W / 2, 860);
      if (best > score) { c.fillStyle = SUB; c.font = `700 40px ${F}`; c.fillText(`최고 기록 ${Number(best).toLocaleString()}점`, W / 2, 975); }
      c.fillStyle = A; rr(c, W / 2 - 330, 1060, 660, 120, 60); c.fill();
      c.fillStyle = '#fff'; c.font = `800 52px ${F}`; c.fillText('이 점수, 이길 수 있어?', W / 2, 1122);
      return cv;
    };
  }
  // 고양이 등장 끔
  S.peek = function () {}; S.dash = function () {};
  // 홈·결과 창: 고양이·배지 없이
  const dots = cols => `<div class="pg-dots">${cols.map(c => `<span class="pg-dot" style="background-color:${c}"></span>`).join('')}</div>`;
  B.homeHTML = function ({ title, desc = '', best = 0, colors = B.JELLY.slice(0, 5), extra = '' }) {
    const icon = (window.LABEL_ICON ? `<img class="lb-icon" src="${window.LABEL_ICON}" alt="">` : dots(colors));
    return `${icon}<div class="pg-title">${title}</div>${desc ? `<p>${desc}</p>` : ''}<div class="pg-best">BEST <b>${Number(best).toLocaleString()}</b></div>${extra}`;
  };
  B.resultHTML = function ({ title = '결과', isNew = false, grade = null, score = 0, stats = [], best = 0, tip = '' }) {
    return `${isNew ? '<span class="je-tag pg-new">신기록!</span>' : ''}<h2>${title}</h2>
      ${grade ? `<div class="pg-grade" style="background-color:${grade.col}">${grade.g}</div>` : ''}
      <div class="je-big pg-score">${Number(score).toLocaleString()}</div>
      ${stats.length ? `<div class="pg-stats">${stats.map(([k, v]) => `<span>${k} <b>${v}</b></span>`).join('')}</div>` : ''}
      <div class="pg-best">BEST <b>${Math.max(best, score).toLocaleString()}</b></div>${tip ? `<p class="pg-tip">${tip}</p>` : ''}`;
  };
  const css = () => { const A = ac(); return `
  .je-card,.je-card *,.je-toast,.je-rank,.je-rank *{font-family:${F}!important;letter-spacing:-0.01em}
  .je-ov{background:rgba(74,58,51,.30)!important;backdrop-filter:blur(6px)}
  .je-card{background:${CREAM}!important;border:2px solid ${rgba(A,.25)}!important;border-radius:28px!important;box-shadow:0 20px 60px rgba(20,20,24,.18)!important;color:${INK}!important;padding:28px 22px 22px!important}
  .je-card::before,.je-card::after{display:none!important}
  .je-card h2{font-weight:800!important;font-size:22px!important;color:${INK}!important}
  .je-card p{color:#7A6A5F!important;font-size:15px!important;line-height:1.55!important;font-weight:500!important}
  .je-card b{font-weight:800!important}
  .pg-title{font-size:34px!important;font-weight:900!important;text-shadow:none!important;color:${INK}!important;letter-spacing:-0.04em!important}
  .pg-mark,.pg-pungi,.pg-say,.pg-face{display:none!important}
  .lb-icon{width:84px;height:84px;border-radius:22px;display:block;margin:2px auto 12px;box-shadow:0 8px 24px rgba(20,20,24,.14)}
  .pg-dot{border:0!important;border-radius:50%!important;width:12px!important;height:12px!important}
  .pg-best{background:#F6EEE3!important;border:0!important;border-radius:999px!important;color:${SUB}!important;font-weight:700!important;font-size:13px!important}
  .pg-best b{color:${INK}!important}
  .je-big,.pg-score{font-weight:900!important;color:${INK}!important;text-shadow:none!important;letter-spacing:-0.03em}
  .pg-stats span{background:#F6EEE3!important;border:0!important;border-radius:12px!important;color:${SUB}!important;font-weight:600!important}
  .pg-stats b{color:${INK}!important}
  .je-card .je-btn.je-btn.je-btn.je-btn,.je-btn.je-btn.je-btn.je-btn.je-btn{border:0!important;border-radius:16px!important;box-shadow:none!important;text-shadow:none!important;font-weight:800!important;font-size:17px!important;min-height:52px;background:${A}!important;color:#fff!important;transform:none!important}
  .je-card .je-btn.je-btn.je-btn.alt,.je-btn.je-btn.je-btn.je-btn.alt{background:#FFFFFF!important;color:${INK}!important;border:2px solid ${rgba(A,.5)}!important}
  .je-card .je-btn.je-btn.je-btn.ghost,.je-btn.je-btn.je-btn.je-btn.ghost{background:#F6EEE3!important;color:${INK}!important}
  .je-card .je-btn.je-btn.je-btn.ad,.je-btn.je-btn.je-btn.je-btn.ad{background:#FFF1E8!important;color:#C2410C!important}
  .je-tag,.pg-new{border:0!important;border-radius:999px!important;background:${A}!important;color:#fff!important;font-weight:800!important}
  .je-toast{border:0!important;border-radius:14px!important;background:rgba(31,31,36,.92)!important;color:#fff!important;font-weight:700!important}
  .pk-row button,.pk-mis li,.pk-stamps span,.pk-games a,.pk-banner,.gz-banner{border:0!important;box-shadow:none!important;border-radius:14px!important;background:#F6EEE3!important;color:${INK}!important;font-family:${F}!important}
  .pk-row button{font-weight:700!important;font-size:15px!important}
  .pk-mis .rr{border:0!important;background:${A}!important;color:#fff!important}
  .pk-mis .bar{border:0!important;background:rgba(31,31,36,.08)!important}
  .pk-mis .bar i{background:${A}!important}
  .pk-stamps span.on{background:${A}!important;color:#fff!important}
  .lb-games{display:flex;flex-direction:column;gap:10px;margin:14px 0 6px}
  .lb-game{display:flex;align-items:center;gap:14px;padding:12px;border-radius:18px;background:#F6EEE3;text-decoration:none;color:${INK}!important;text-align:left}
  .lb-game img{width:56px;height:56px;border-radius:14px;flex:none;box-shadow:0 4px 12px rgba(74,58,51,.15)}
  .lb-game b{display:block;font-size:17px;font-weight:800}.lb-game small{display:block;font-size:13px;color:${SUB};margin-top:2px;font-weight:600}
  .lb-soon{font-size:13px!important;color:${SUB}!important;margin:8px 0 0!important}`; };
  const put = () => { try { let st = document.getElementById('lb-ui'); if (!st) { st = document.createElement('style'); st.id = 'lb-ui'; } st.textContent = css(); document.head.appendChild(st); } catch (e) {} };
  const prevInit = JE.init;
  JE.init = function () { const r = prevInit.apply(this, arguments); put(); setTimeout(put, 0); return r; };
  put();
})();
