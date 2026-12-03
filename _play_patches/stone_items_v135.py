"""v135 소원 돌탑 아이템 2종 (12/03 대표)
- '똑바로': 누르면 돌탑 전체가 가운데로 똑바로(흔들림도 멈춤)
- '꾹×3': 다음 돌 3개가 무조건 꾹(정확히 가운데). 3번째 꾹이면 기존 규칙대로 탑도 똑바로
- 얻는 법: 10단마다 번갈아(10·30·50단 똑바로, 20·40단 꾹×3), 각각 최대 2개
- 0개일 때 버튼 = '광고 보고 …' (아이템마다 한 판 1번)
- 광고 보고 이어하기는 원래도 '무너지기 전 + 탑 똑바로'(revive) → 그대로"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'play/stonetower/index.html')
t = p.read_text(encoding='utf-8')
if 'ITEMS_V135' in t: print('이미 적용'); sys.exit()
HELP = r'''
/* ---------------- 아이템 (ITEMS_V135) ---------------- */
const ITEM_MAX = 2;
const ITEMS = [
  { k: 'itS', name: '똑바로', ad: 'adS', col: '#3ec5ff' },
  { k: 'itA', name: '꾹×3', ad: 'adA', col: '#ffb020' },
];
function itemRect(i) {
  const s = JE.safe, w = Math.min(132, (L.W - 48) / 2), h = 40;
  return { x: i === 0 ? 16 + s.left : L.W - 16 - s.right - w, y: L.trayY - h - 10, w, h };
}
function itemGive(i, why) {
  const it = ITEMS[i]; if ((G[it.k] | 0) >= ITEM_MAX) return;
  G[it.k] = (G[it.k] | 0) + 1; G.itPulse = G.itPulse || [0, 0]; G.itPulse[i] = G.t + 2.5;
  const r = itemRect(i); fxPop(`${it.name} +1`, r.x + r.w / 2, r.y - 14, { size: 22, c1: '#fff', c2: it.col, life: 1 }); JE.sfx.coin();
}
function itemUse(i) {
  const it = ITEMS[i];
  if ((G[it.k] | 0) <= 0) {
    if ((G[it.ad] | 0) >= 1) { JE.ui.toast('10단마다 아이템이 생겨요'); return; }
    const prev = G.state; G.state = 'item-ad';
    JE.ui.modal(`<h2>${it.name}</h2><p>${i === 0 ? '돌탑 전체를 가운데로 똑바로 세워요.' : '다음 돌 3개가 무조건 꾹! 들어가요.'}<br>광고를 보면 바로 써요. (이번 판 1번)</p>`, [
      { label: `광고 보고 ${it.name}`, cls: 'ad', onClick: async () => { const ok = await JE.ads.rewarded(i === 0 ? 'straight' : 'perfect3'); G.state = prev; if (ok) { G[it.ad] = 1; G[it.k] = (G[it.k] | 0) + 1; itemUse(i); } } },
      { label: '닫기', cls: 'ghost', onClick: () => { G.state = prev; } },
    ]);
    return;
  }
  G[it.k]--;
  if (i === 0) {
    G.floors.forEach((fl, j) => JE.tweens.to(fl, { x: 0 }, 0.6, 'outBack', j * 0.012));
    G.sway.v = 0; G.sway.vel = 0;
    JE.sfx.fanfare(); JE.haptic('heavy'); fxFlash(0.3, '255,240,170'); fxZoom(0.06);
    fxPop('돌탑이 똑바로!', L.cx, L.H * 0.36, { big: 1, group: 'its' + G.t, size: 40, c1: '#e8fbff', c2: '#3ec5ff', life: 1.2 });
  } else {
    G.autoPerf = 3; JE.sfx.select(6); JE.haptic('success');
    fxPop('다음 3개는 무조건 꾹!', L.cx, L.H * 0.36, { big: 1, group: 'ita' + G.t, size: 34, c1: '#fff6c8', c2: '#f0a500', life: 1.2 });
  }
}
function drawItems(c) {
  if (G.state !== 'play' && G.state !== 'item-ad') return;
  for (let i = 0; i < 2; i++) {
    const it = ITEMS[i], r = itemRect(i), n = G[it.k] | 0, adOk = n <= 0 && (G[it.ad] | 0) < 1;
    const live = i === 1 && (G.autoPerf | 0) > 0;
    if (n <= 0 && !live && G.floors.length < 5) continue; // 처음 5단은 광고 버튼 숨김
    const pulse = G.itPulse && G.itPulse[i] > G.t ? 1 + Math.sin(G.t * 12) * 0.05 : 1;
    c.save(); c.translate(r.x + r.w / 2, r.y + r.h / 2); c.scale(pulse, pulse);
    c.globalAlpha = n > 0 || adOk || live ? 1 : 0.45;
    c.fillStyle = n > 0 || live ? it.col : '#fffdf6'; JE.roundRect(c, -r.w / 2, -r.h / 2, r.w, r.h, r.h / 2); c.fill();
    c.lineWidth = 2.5; c.strokeStyle = '#2b2b2b'; JE.roundRect(c, -r.w / 2, -r.h / 2, r.w, r.h, r.h / 2); c.stroke();
    c.fillStyle = n > 0 || live ? '#fff' : '#2b2b2b'; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.font = `900 ${adOk ? 12 : 14}px ${JE.FONT}`;
    c.fillText(live ? `꾹 ${G.autoPerf}번 남음` : adOk ? `광고 보고 ${it.name}` : `${it.name} ${n}`, 0, 1);
    c.restore();
  }
}
'''
R = [
 ("/* ---------------- 입력 ---------------- */\nfunction cardRect(i) {",
  HELP + "\n/* ---------------- 입력 ---------------- */\nfunction cardRect(i) {"),
 ("if (p.y < L.trayY) drop();",
  "for (let i = 0; i < 2; i++) if (inRect(p, itemRect(i)) && ((G[ITEMS[i].k] | 0) > 0 || G.floors.length >= 5)) { if (!G.falling) itemUse(i); return; } /*ITEMS_V135*/\n    if (p.y < L.trayY) drop();"),
 ("const perfect = Math.abs(dx) <= perfectTol;",
  "const forced = (G.autoPerf | 0) > 0; if (forced) G.autoPerf--; /*ITEMS_V135*/\n  const perfect = forced || Math.abs(dx) <= perfectTol;"),
 ("JE.sfx.coin(); wishFx(); } /*WISH_V2*/",
  "JE.sfx.coin(); wishFx(); itemGive(n % 2 === 1 ? 0 : 1); } /*WISH_V2*/ /*ITEMS_V135*/"),
 ("nextGold: 0, passedBest: false, bestH: JE.store.get('bestH', 0) });",
  "nextGold: 0, passedBest: false, bestH: JE.store.get('bestH', 0), itS: 0, itA: 0, adS: 0, adA: 0, autoPerf: 0, itPulse: [0, 0] });"),
 ("JE.brand.tray(c, L.trayY, G.t, L.W, L.H);",
  "JE.brand.tray(c, L.trayY, G.t, L.W, L.H); drawItems(c); /*ITEMS_V135*/"),
]
for a, b in R:
    n = t.count(a)
    if n != 1: print('찾기 실패', n, a[:60]); sys.exit(1)
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8'); print('ok', p)
