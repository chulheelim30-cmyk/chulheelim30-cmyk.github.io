"""v136 소원 돌탑 아이템 버튼 디자인 다듬기 (12/03 대표 "덜 짜치게")
- 검은 굵은 테두리 알약 → 게임 카드·상단 칸과 같은 크림 종이 카드(얇은 황토 테두리, 부드러운 그림자)
- 왼쪽 동그란 아이콘(똑바로: 가지런히 쌓인 돌 / 꾹×3: 과녁), 오른쪽 위 개수 배지
- 0개: '광고로 받기' + 작은 AD 표시 / 꾹×3 쓰는 중: 점 3개로 남은 횟수"""
import sys, pathlib, re
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'play/stonetower/index.html')
t = p.read_text(encoding='utf-8')
if 'ITEMUI_V136' in t: print('이미 적용'); sys.exit()
i = t.find('function drawItems(c) {'); j = t.find('\n}\n', i) + 3
assert i > 0 and j > i
NEW = r'''function drawItems(c) { /*ITEMUI_V136*/
  if (G.state !== 'play' && G.state !== 'item-ad') return;
  const INK = '#4a3826', SUB = '#9a8566', PAPER = '#fffaf0', EDGE = '#e2cfa8';
  for (let i = 0; i < 2; i++) {
    const it = ITEMS[i], r = itemRect(i), n = G[it.k] | 0, adOk = n <= 0 && (G[it.ad] | 0) < 1;
    const live = i === 1 && (G.autoPerf | 0) > 0;
    if (n <= 0 && !live && G.floors.length < 5) continue; // 처음 5단은 광고 버튼 숨김
    const on = n > 0 || live, col = i === 0 ? '#5f93bf' : '#d4972a';
    const pulse = G.itPulse && G.itPulse[i] > G.t ? 1 + Math.sin(G.t * 12) * 0.04 : 1;
    c.save(); c.translate(r.x + r.w / 2, r.y + r.h / 2); c.scale(pulse, pulse);
    c.globalAlpha = on || adOk ? 1 : 0.5;
    const x = -r.w / 2, y = -r.h / 2, w = r.w, h = r.h, rad = 16;
    // 카드
    c.shadowColor = 'rgba(90,60,20,.20)'; c.shadowBlur = 10; c.shadowOffsetY = 3;
    c.fillStyle = PAPER; JE.roundRect(c, x, y, w, h, rad); c.fill();
    c.shadowColor = 'transparent'; c.shadowBlur = 0; c.shadowOffsetY = 0;
    c.lineWidth = live ? 2.5 : 1.5; c.strokeStyle = live ? col : EDGE; JE.roundRect(c, x, y, w, h, rad); c.stroke();
    // 아이콘
    const ir = h * 0.34, ix = x + 10 + ir, iy = 0;
    c.fillStyle = on ? col : '#efe4cf'; c.beginPath(); c.arc(ix, iy, ir, 0, Math.PI * 2); c.fill();
    c.strokeStyle = on ? '#fff' : SUB; c.fillStyle = on ? '#fff' : SUB; c.lineWidth = 1.8; c.lineCap = 'round';
    if (i === 0) { // 가지런히 쌓인 돌 3개 + 가운데 선
      [[-0.44, 0.34], [0, 0.5], [0.44, 0.66]].forEach(([dy, ww]) => { JE.roundRect(c, ix - ir * ww, iy + dy * ir - ir * 0.13, ir * ww * 2, ir * 0.26, ir * 0.13); c.fill(); });
    } else { // 과녁
      c.beginPath(); c.arc(ix, iy, ir * 0.62, 0, Math.PI * 2); c.stroke();
      c.beginPath(); c.arc(ix, iy, ir * 0.22, 0, Math.PI * 2); c.fill();
    }
    // 글자
    const tx = ix + ir + 9;
    c.textAlign = 'left'; c.textBaseline = 'middle';
    c.fillStyle = INK; c.font = `800 14px ${JE.FONT}`; c.fillText(it.name, tx, iy - 7);
    if (live) {
      for (let k = 0; k < 3; k++) { c.fillStyle = k < G.autoPerf ? col : '#eadfca'; c.beginPath(); c.arc(tx + 5 + k * 12, iy + 9, 4, 0, Math.PI * 2); c.fill(); }
    } else if (adOk) {
      c.fillStyle = '#2b2b2b'; JE.roundRect(c, tx, iy + 3, 20, 13, 4); c.fill();
      c.fillStyle = '#fff'; c.font = `800 9px ${JE.FONT}`; c.fillText('AD', tx + 3.5, iy + 10);
      c.fillStyle = SUB; c.font = `700 11px ${JE.FONT}`; c.fillText('광고로 받기', tx + 25, iy + 10);
    } else {
      c.fillStyle = SUB; c.font = `700 11px ${JE.FONT}`; c.fillText(n > 0 ? '눌러서 쓰기' : '10단마다 생겨요', tx, iy + 10);
    }
    // 개수 배지
    if (n > 0) {
      const bx = x + w - 6, by = y + 4;
      c.fillStyle = col; c.beginPath(); c.arc(bx, by, 10, 0, Math.PI * 2); c.fill();
      c.lineWidth = 2; c.strokeStyle = PAPER; c.stroke();
      c.fillStyle = '#fff'; c.textAlign = 'center'; c.font = `900 12px ${JE.FONT}`; c.fillText(String(n), bx, by + 0.5);
    }
    c.restore();
  }
}
'''
t = t[:i] + NEW + t[j:]
# 버튼 크기 살짝 조정
a = "const s = JE.safe, w = Math.min(132, (L.W - 48) / 2), h = 40;"
assert t.count(a) == 1
t = t.replace(a, "const s = JE.safe, w = Math.min(138, (L.W - 48) / 2), h = 46;")
p.write_text(t, encoding='utf-8'); print('ok')
