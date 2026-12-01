# -*- coding: utf-8 -*-
"""SHOP_V101 + THEATER_V101 (12-02 대표)
1) 간식 상점 키우기: 영구 강화 6종 → 13종(기존 단계 늘림 + 새 7종), '한 판 준비물' 5종(사서 쌓아 두고 다음 판에 자동 사용), 하루 한 번 무료 간식 선물
2) 이야기 다시보기: 처음 화면 '🎬 오프닝' → '🎬 이야기'. 오프닝·레벨 1~4 이야기(에필로그 포함)·최종 엔딩을 본 것만 골라 다시 보기
3) 같이 모험(PET_V101): 도감에서 고른 친구 1명이 판이 끝날 때까지 곁에서 둥실둥실 따라오며 15초마다 능력(아이템 도움의 절반 세기)
4) 펭귄 보스 방향(뒤집기 목록에서 뺌), 친구 도감 ✕ 두 개 → 하나
사용: python3 pung_shop_story_v101.py [index.html 경로 ...]  (기본: play/pungnyeon/index.html)
"""
import sys, io

MARK = 'SHOP_V101'

R = []  # (old, new)

# ---------- 상점 HTML ----------
R.append(('<div id="shop-grid"></div>',
          '<div id="shop-tabs"></div><div id="shop-gift"></div><div id="shop-grid"></div>'))
R.append(('#shop-grid{display:grid;grid-template-columns:repeat(3,1fr);',
          '#shop-tabs{display:flex;gap:6px;justify-content:center;margin:2px 0 6px}#shop-tabs button{border:2px solid #d4c8e6;background:#f4effa;color:#6a5a8a;border-radius:16px;padding:5px 14px;font:inherit;font-size:14px;cursor:pointer}#shop-tabs button.on{border-color:#ff8a3a;background:#ffe3b8;color:#7a4010}'
          '#shop-gift button{border:0;border-radius:16px;padding:6px 16px;margin:0 0 6px;font:inherit;font-size:14px;background:linear-gradient(#ffd96a,#ffb43a);color:#5a3010;cursor:pointer;box-shadow:0 2px 0 #d88a20}'
          '#shop-grid .dc .lv{display:flex;gap:2px;margin:1px 0}#shop-grid .dc .lv u{width:7px;height:7px;border-radius:4px;background:#e8dcc8}#shop-grid .dc .lv u.f{background:#ff9a3a}'
          '#shop-grid .it{cursor:default}#shop-grid .it .row{display:flex;gap:4px;margin-top:3px}#shop-grid .it .row button{border:0;border-radius:10px;padding:3px 8px;font:inherit;font-size:12px;cursor:pointer;background:#ffb43a;color:#4a2a10}#shop-grid .it .row button:disabled{background:#e4dcec;color:#9a8ab4;cursor:default}#shop-grid .it .row button.tg{background:#e4f6e8;color:#2a7a4a}#shop-grid .it .row button.tg.off{background:#eee;color:#999}'
          '#shop-grid{display:grid;grid-template-columns:repeat(4,1fr);'))

# ---------- 영구 강화 표 ----------
OLD_PERM_START = "const PERM = [\n  { k: 'cushion'"
NEW_PERM = r"""const PERM = [ // SHOP_V101: 6종 → 13종, 단계 늘림
  { k: 'cushion', icon: '🛋️', n: '푹신 방석', d: l => `한 판에 ${Math.max(1, l)}번, 부딪혀도 괜찮아요`, max: 3, cost: l => [300, 800, 1800][l] },
  { k: 'dash', icon: '💨', n: '출발 대시', d: l => `시작하자마자 ${1 + Math.max(1, l) * 2}초 무적 질주`, max: 3, cost: l => [400, 1000, 2200][l] },
  { k: 'mag', icon: '🧲', n: '간식 자석', d: () => '간식 끌어오는 거리 +20', max: 5, cost: l => 120 * (l + 1) },
  { k: 'yarnT', icon: '🧶', n: '털실공 오래', d: () => '털실공 친구 +1초', max: 5, cost: l => 150 * (l + 1) },
  { k: 'fever', icon: '🌈', n: '피버 오래', d: () => '피버 타임 +1초', max: 5, cost: l => 180 * (l + 1) },
  { k: 'fgauge', icon: '⚡', n: '피버 빨리', d: () => '피버 게이지 +8% 빨리 참', max: 5, cost: l => 200 * (l + 1) },
  { k: 'snk', icon: '🐟', n: '간식 점수', d: () => '간식 점수 +10%', max: 10, cost: l => 100 * (l + 1) },
  { k: 'belly', icon: '🍙', n: '든든한 배', d: () => '배고파지는 속도 -6%', max: 5, cost: l => 220 * (l + 1) },
  { k: 'tough', icon: '💪', n: '튼튼 몸', d: () => '부딪힐 때 배부름 손해 -8%', max: 5, cost: l => 250 * (l + 1) },
  { k: 'restUp', icon: '🍱', n: '쉼터 밥상', d: () => '쉼터 배부름 +5', max: 3, cost: l => 200 * (l + 1) },
  { k: 'wangT', icon: '🐱', n: '왕년이 오래', d: () => '왕년이가 2초 더 곁에 있어요', max: 3, cost: l => 260 * (l + 1) },
  { k: 'bossB', icon: '👑', n: '보스 보너스', d: () => '보스 친구 점수 +15%', max: 5, cost: l => 300 * (l + 1) },
  { k: 'coinUp', icon: '💰', n: '상점 간식 더', d: () => '달리며 받는 상점 간식 +10%', max: 5, cost: l => 400 * (l + 1) },
];
/* SHOP_V101: 한 판 준비물 (사서 가방에 쌓아 두면 다음 판 출발할 때 하나씩 자동 사용, 켜고 끌 수 있음) */
const ITEMS = [
  { k: 'cush1', icon: '🧺', n: '여분 방석', d: '이번 판 방석 +1', cost: 150 },
  { k: 'mag40', icon: '🧲', n: '왕자석', d: '처음 40초 간식 쏙쏙', cost: 120 },
  { k: 'wang', icon: '📦', n: '왕년이 동행', d: '출발부터 왕년이가 막아 줘요', cost: 150 },
  { k: 'fever0', icon: '🍡', n: '츄르 부스터', d: '출발 2초 뒤 바로 피버', cost: 250 },
  { k: 'cx2', icon: '🎒', n: '간식 두 배 가방', d: '이번 판 상점 간식 ×2', cost: 300 },
];
const INV = (() => { try { return JSON.parse(localStorage.getItem('pa2_inv') || '{}') || {}; } catch (e) { return {}; } })();
const INVOFF = (() => { try { return JSON.parse(localStorage.getItem('pa2_invoff') || '{}') || {}; } catch (e) { return {}; } })();
const invSave = () => { localStorage.setItem('pa2_inv', JSON.stringify(INV)); localStorage.setItem('pa2_invoff', JSON.stringify(INVOFF)); };
function useItems() { // start()에서: 켜 둔 준비물 하나씩 사용
  G.cx2 = 0; G.cf = 0; const used = [];
  ITEMS.forEach(it => { if (!((INV[it.k] | 0) > 0) || INVOFF[it.k]) return; INV[it.k]--; used.push(it.icon + ' ' + it.n);
    if (it.k === 'cush1') G.cush = (G.cush | 0) + 1;
    else if (it.k === 'mag40') G.magT = Math.max(G.magT || 0, 40);
    else if (it.k === 'wang') { G.wang = WANG_T + permL('wangT') * 2; G.wangOut = 0; G.seenWang = 1; }
    else if (it.k === 'fever0') setTimeout(() => { try { if (G.state === 'play' && !(G.fever > 0) && !G.demo) startFever(); } catch (e) {} }, 2000);
    else if (it.k === 'cx2') G.cx2 = 1; });
  if (used.length) { invSave(); used.forEach((s, i) => setTimeout(() => { try { pop(PX() + 60, PL.y - 130 - i * 26, s, '#fff3c0', 17); } catch (e) {} }, 300 + i * 350)); }
}
function coinGain(n) { const m = (1 + permL('coinUp') * 0.1) * (G.cx2 ? 2 : 1); G.cf = (G.cf || 0) + n * m; const w = Math.floor(G.cf); G.cf -= w; return w; }
const PERM_OLD_V23 = ["""
R.append((OLD_PERM_START, NEW_PERM + "\n  { k: 'cushion'"))

# ---------- 효과 연결 ----------
R.append(("- dt * FOOD_DRAIN)", "- dt * FOOD_DRAIN * (1 - permL('belly') * 0.06))"))
R.append(("const dmgOf = k => Math.round((DMG[k] || 24) *", "const dmgOf = k => Math.round((1 - permL('tough') * 0.08) * (DMG[k] || 24) *"))
R.append(("G.gauge + v * 1.2 * (1 + upL('gauge') * 0.15)", "G.gauge + v * 1.2 * (1 + upL('gauge') * 0.15) * (1 + permL('fgauge') * 0.08)"))
R.append(("function getWang(o) { G.wang = WANG_T;", "function getWang(o) { G.wang = WANG_T + permL('wangT') * 2;"))
R.append(("if (!G.demo) addCoin(big ? 5 : 1);", "if (!G.demo) addCoin(coinGain(big ? 5 : 1));"))
R.append(("bon = 3000 * B.lv;", "bon = Math.round(3000 * B.lv * (1 + permL('bossB') * 0.15));"))
R.append(("G.rest = 0; G.food = Math.min(100, (G.food || 0) + 15); pop(PX(), PL.y - 100, '배부름 +15', '#9af07a', 20);",
          "G.rest = 0; G.food = Math.min(100, (G.food || 0) + 15 + permL('restUp') * 5); pop(PX(), PL.y - 100, '배부름 +' + (15 + permL('restUp') * 5), '#9af07a', 20);"))
R.append(("if (permL('dash')) { G.dashT = 3; G.bannerTxt = '출발 대시!'; G.bannerSub = '3초 무적'; G.banner = 1.6; }",
          "if (permL('dash')) { G.dashT = 1 + permL('dash') * 2; G.bannerTxt = '출발 대시!'; G.bannerSub = G.dashT + '초 무적'; G.banner = 1.6; } try { useItems(); } catch (e) {} try { petJoin(); } catch (e) {}"))

# ---------- 상점 화면 ----------
OPEN_SHOP_START = "function openShop() {"
OPEN_SHOP_END = "$('shop-btn').addEventListener('click', openShop);"
NEW_SHOP = r"""let SHOP_TAB = 'perm'; // SHOP_V101
const shopDay = () => { const d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); };
function openShop() {
  localStorage.setItem('pa2_coin', COIN);
  $('shop-tabs').innerHTML = `<button data-tab="perm" class="${SHOP_TAB === 'perm' ? 'on' : ''}">⭐ 영구 강화</button><button data-tab="item" class="${SHOP_TAB === 'item' ? 'on' : ''}">🎒 한 판 준비물</button>`;
  $('shop-gift').innerHTML = localStorage.getItem('pa2_gift') === shopDay() ? '' : '<button id="shop-giftb">🎁 오늘의 간식 선물 받기 (+30)</button>';
  if (SHOP_TAB === 'perm') {
    const done = PERM.reduce((a, p) => a + Math.min(permL(p.k), p.max), 0), all = PERM.reduce((a, p) => a + p.max, 0);
    $('shop-grid').innerHTML = PERM.map(p => { const l = permL(p.k), mx = l >= p.max, c = mx ? 0 : p.cost(l), ok = !mx && COIN >= c;
      const dots = p.max > 1 ? `<span class="lv">${Array.from({ length: p.max }, (_, i) => `<u class="${i < l ? 'f' : ''}"></u>`).join('')}</span>` : '';
      return `<button class="dc${mx ? ' max on' : ''}${ok || mx ? '' : ' lock'}" data-k="${p.k}" ${ok ? '' : 'disabled'}><i>${p.icon}</i><b>${p.n}</b>${dots}<span>${p.d(l + (mx ? 0 : 1))}</span><em>${mx ? '완료' : `🐟 ${c.toLocaleString()}`}</em></button>`; }).join('');
    $('shop-n').textContent = `가진 간식 ${COIN.toLocaleString()}개 · 강화 ${done}/${all}`;
  } else {
    $('shop-grid').innerHTML = ITEMS.map(it => { const n = INV[it.k] | 0, off = !!INVOFF[it.k];
      return `<div class="dc it${n ? ' on' : ''}" data-i="${it.k}"><i>${it.icon}</i><b>${it.n}</b><span>${it.d}</span><span>가방에 <b style="font-size:13px">${n}</b>개</span><span class="row"><button data-buy="${it.k}" ${COIN >= it.cost ? '' : 'disabled'}>🐟 ${it.cost}</button><button class="tg${off ? ' off' : ''}" data-tog="${it.k}">${off ? '안 써요' : '쓸게요'}</button></span></div>`; }).join('');
    $('shop-n').textContent = `가진 간식 ${COIN.toLocaleString()}개 · 다음 판 출발 때 '쓸게요' 준비물을 하나씩 써요`;
  }
  $('shop').hidden = false;
}
$('shop-tabs').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; SHOP_TAB = b.dataset.tab; openShop(); });
$('shop-gift').addEventListener('click', e => { if (!e.target.closest('#shop-giftb') || localStorage.getItem('pa2_gift') === shopDay()) return; localStorage.setItem('pa2_gift', shopDay()); COIN += 30; localStorage.setItem('pa2_coin', COIN); sfx('big'); openShop(); });
$('shop-grid').addEventListener('click', e => {
  const buy = e.target.closest('[data-buy]'), tog = e.target.closest('[data-tog]');
  if (buy) { const it = ITEMS.find(i => i.k === buy.dataset.buy); if (!it || COIN < it.cost) return; COIN -= it.cost; INV[it.k] = (INV[it.k] | 0) + 1; localStorage.setItem('pa2_coin', COIN); invSave(); sfx('big'); openShop(); return; }
  if (tog) { const k = tog.dataset.tog; if (INVOFF[k]) delete INVOFF[k]; else INVOFF[k] = 1; invSave(); openShop(); return; }
  const b = e.target.closest('button.dc'); if (!b || b.disabled) return; const p = PERM.find(p => p.k === b.dataset.k); if (!p) return; const l = permL(p.k); if (l >= p.max) return; const c = p.cost(l); if (COIN < c) return;
  COIN -= c; PERM_LV[p.k] = l + 1; localStorage.setItem('pa2_coin', COIN); localStorage.setItem('pa2_perm', JSON.stringify(PERM_LV)); sfx('big'); openShop(); });
"""

# ---------- 이야기 다시보기 ----------
R.append(('<button class="btn ghost" id="op-btn">🎬 오프닝</button>', '<button class="btn ghost" id="op-btn">🎬 이야기</button>'))
THEATER_HTML = '''<div class="ov" id="theater" hidden style="background:rgba(20,14,50,.6)"><div class="card alb">
 <h2>🎬 이야기 다시보기 <small id="th-n"></small></h2>
 <div class="sub" style="margin:2px 0 6px">한 번 본 이야기는 언제든 다시 볼 수 있어요</div>
 <div id="th-grid"></div>
 <button class="btn ghost" id="th-close">닫기</button>
</div></div>
'''
R.append(('<div class="ov" id="shop" hidden', THEATER_HTML + '<div class="ov" id="shop" hidden'))
R.append(('#shop-grid{display:grid;', '#th-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:4px 0 8px}#th-grid .dc span{font-size:11.5px}#shop-grid{display:grid;'))
R.append(("$('op-btn').addEventListener('click', () => opOpen(false));", "$('op-btn').addEventListener('click', openTheater); // THEATER_V101"))
R.append(("function storyEvent(e) {", "function storyEvent(e) { markSeen('e' + e);"))
R.append(("function storyEnding() {", "function storyEnding() { markSeen('end');"))
THEATER_JS = r"""
/* THEATER_V101: 이야기 다시보기 (본 것만 열림, 다시 봐도 만남 횟수·진행은 안 바뀜) */
function seenList() { try { return JSON.parse(localStorage.getItem('pa2_seen') || '[]') || []; } catch (e) { return []; } }
function markSeen(k) { const s = seenList(); if (!s.includes(k)) { s.push(k); localStorage.setItem('pa2_seen', JSON.stringify(s)); } }
const THV = [
  { k: 'op', icon: '🌙', n: '오프닝', d: '그날, 호수공원에서' },
  { k: 'e1', icon: '🌸', n: '레벨 1 · 봄', d: '10단계 이야기 + 에필로그' },
  { k: 'e2', icon: '☔', n: '레벨 2 · 여름', d: '20단계 이야기 + 에필로그' },
  { k: 'e3', icon: '🍂', n: '레벨 3 · 가을', d: '30단계 이야기 + 에필로그' },
  { k: 'e4', icon: '⛄', n: '레벨 4 · 겨울', d: '40단계 이야기 + 에필로그' },
  { k: 'end', icon: '🏡', n: '최종 엔딩', d: '꿈에서 깨어, 우리 집' },
];
function thOk(k) { if (k === 'op' || seenList().includes(k)) return true; const m = meetN(); if (m > 0) return true; if (k === 'end') return false; const P = (+localStorage.getItem('pa2_prog') || 0) % TOT; return P >= +k.slice(1) * 10; }
function openTheater() {
  const ok = THV.filter(t => thOk(t.k)).length;
  $('th-grid').innerHTML = THV.map(t => { const o = thOk(t.k); return `<button class="dc${o ? '' : ' lock'}" data-k="${t.k}" ${o ? '' : 'disabled'}><i>${o ? t.icon : '🔒'}</i><b>${t.n}</b><span>${o ? t.d : t.k === 'end' ? '50단계를 깨면 열려요' : `${+t.k.slice(1) * 10}단계를 깨면 열려요`}</span></button>`; }).join('');
  $('th-n').textContent = `${ok}/${THV.length}`; $('theater').hidden = false;
}
$('th-grid').addEventListener('click', e => { const b = e.target.closest('.dc'); if (!b || b.disabled) return; const k = b.dataset.k, back = () => { if (G.state === 'home' || G.state === 'over' || !$('home').hidden) openTheater(); };
  $('theater').hidden = true; try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); AC.resume(); } catch (er) {}
  if (k === 'op') opOpen(false, opScenes(), 'op', back);
  else if (k === 'end') opOpen(false, endScenes(Math.max(1, meetN())), 'replay', back);
  else opOpen(false, seasonScenes(+k.slice(1)), 'replay', back); });
$('th-close').addEventListener('click', () => { $('theater').hidden = true; });
"""
R.append(("// CLOSEX_V97:", THEATER_JS + "// CLOSEX_V97:"))


# ---------- PET_V101: 같이 모험 (도감에서 고른 친구가 판이 끝날 때까지 곁에서 달림) ----------
PET_JS = r"""/* PET_V101: 같이 모험 — 고른 친구 한 명이 판이 끝날 때까지 곁에서 둥실둥실 따라오며 PET_CD초마다 능력을 써요.
   상시 동행이라 아이템으로 잠깐 도와줄 때(fDesc)보다 약하게: 시간·양 ×0.5, 배부름 회복 ×0.3, 하트는 두 번에 한 번, 별 조각은 네 번에 한 번 */
const PET_CD = 15;
const petM = lv => fMul(lv) * 0.5;
function petDesc(nk, lv) { const m = petM(lv), r = x => Math.round(x * 10) / 10; return `${PET_CD}초마다 ` + abilOf(nk)[1].map(([k, v]) => ({ snack: `간식 ${Math.max(1, Math.round(v * m))}묶음`, line: `간식 줄 ${Math.max(4, Math.round(v * m))}개`, clear: '앞길 장애물 치우기', guard: `${r(v * m)}초 보호막`, dash: `${r(v * m)}초 무적 대시`, heal: `배부름 +${Math.round(v * fMul(lv) * 0.3)}`, magnet: `${r(v * m * 1.7)}초 자석`, treasure: `보너스 +${Math.round(v * m)}점`, yarn: `털실공 ${r(v * m * 1.5)}초`, heart: '하트 1개(두 번에 한 번)', piece: '별 조각(네 번에 한 번)' }[k])).join(' + '); }
function petJoin() { G.pet = null; if (G.demo) return; const nk = frPicks()[0]; if (!nk) return; frHelped(nk); G.pet = { nk, lv: frLevel(nk), cd: 6, n: 0, ph: 0, x: PX() - 92, yb: GY - 108 }; const D = NEWF[nk] || BOSSES[nk] || { n: '친구' }; setTimeout(() => { try { if (G.state === 'play' && G.pet) pop(PX() - 40, GY - 150, `🐾 같이 모험: ${D.n}`, '#ffd0ea', 18); } catch (e) {} }, 900); }
function stepPet(dt) { const P = G.pet; if (!P || G.state !== 'play') return; P.ph += dt * 4; P.x = PX() - 92; const ty = PL.y - 108; P.yb += (ty - P.yb) * Math.min(1, dt * 5); P.cd -= dt; if (P.cd <= 0) { P.cd = PET_CD; petFx(P); } }
function petFx(P) {
  const m = petM(P.lv), [an, ef] = abilOf(P.nk); P.n++; let off = 260;
  for (const [k, v] of ef) {
    if (k === 'snack') { const n = Math.max(1, Math.round(v * m)); for (let i = 0; i < n; i++) { snackArc(PX() + off, 170, 70); off += 380; } }
    else if (k === 'line') { const n = Math.max(4, Math.round(v * m)); snackLine(PX() + off, n, GY - 30); off += n * 34 + 200; }
    else if (k === 'clear') { let n = 0; const R = v * m; objs.forEach(q => { if (!q.gone && FHAZ.includes(q.t) && q.x > PX() - 30 && q.x < PX() + R) { q.gone = true; n++; burst(q.x, q.y || GY - 20, 10, 'puff', ['#fff', '#ffe7a8'], 180); } }); if (n) { G.bonus += 30 * n; pop(PX() + 90, PL.y - 90, `쿵! ${n}개 치웠어요 +${30 * n}`, '#fff1b8', 16); } }
    else if (k === 'guard') G.safe = Math.max(G.safe || 0, v * m);
    else if (k === 'dash') G.dashT = Math.max(G.dashT || 0, v * m);
    else if (k === 'heal') { const h = Math.round(v * fMul(P.lv) * 0.3); G.food = Math.min(100, (G.food || 0) + h); pop(PX(), PL.y - 100, '배부름 +' + h, '#9af07a', 16); }
    else if (k === 'magnet') G.magT = Math.max(G.magT || 0, v * m * 1.7);
    else if (k === 'treasure') { const b = Math.round(v * m); G.bonus += b; pop(PX() + 60, PL.y - 100, `+${b}점`, '#ffe58a', 18); }
    else if (k === 'yarn') { G.yarn = Math.max(G.yarn || 0, v * m * 1.5); BUD.x = PX() - 40; BUD.y = PL.y - 110; BUD.cd = 0.2; }
    else if (k === 'heart') { if (P.n % 2 === 0) { objs.push({ t: 'heart', x: PX() + off, y: GY - 130 }); off += 420; } }
    else if (k === 'piece') { if (P.n % 4 === 0) { objs.push({ t: 'piece', x: PX() + off, y: GY - 120 }); off += 420; } }
  }
  pop(P.x, P.yb - 96, an + '!', '#ffd0ea', 15); burst(P.x, P.yb - 40, 14, 'spark', ['#ff9ad0', '#fff', '#ffd27a'], 200); sfx('snack');
}
function drawPet() {
  const P = G.pet; if (!P || G.demo) return; const [fk, ff] = fImg(P.nk), im = IMG[fk]; if (!im || !im.complete || !im.naturalWidth) return;
  const h = 58, w = im.naturalWidth * h / im.naturalHeight, x = P.x - G.cam, yb = P.yb + Math.sin(P.ph * 1.5) * 6;
  ctx.fillStyle = 'rgba(30,20,50,.22)'; ctx.beginPath(); ctx.ellipse(x, GY + 3, w * 0.22, 4, 0, 0, 7); ctx.fill();
  ctx.save(); ctx.translate(x, yb); if (!BFL.has(fk)) ctx.scale(-1, 1); if (ff) ctx.filter = ff; ctx.drawImage(im, -w / 2, -h, w, h); ctx.restore();
  const k = 1 - Math.max(0, P.cd) / PET_CD, cy = yb - h - 12; ctx.save(); ctx.lineWidth = 4; ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.beginPath(); ctx.arc(x, cy, 8, 0, 7); ctx.stroke(); ctx.strokeStyle = '#ff8fc8'; ctx.beginPath(); ctx.arc(x, cy, 8, -Math.PI / 2, -Math.PI / 2 + k * Math.PI * 2); ctx.stroke(); ctx.restore();
}
"""
R.append(("function drawHelper() {", PET_JS + "function drawHelper() {"))
R.append(("Object.assign(G, { flying: 0,", "Object.assign(G, { pet: null, flying: 0,"))
R.append(("function drawPals() {\n  drawHelper();", "function drawPals() {\n  drawPet(); drawHelper();"))
R.append(("  G.pals = G.pals.filter(p => p.life > 0);", "  G.pals = G.pals.filter(p => p.life > 0); stepPet(dt);"))
R.append(("function frSpawnList() { const pk = frPicks(); if (pk.length) return pk; const L = [...frSet()]; return L; }",
          "function frSpawnList() { const pk = frPicks(), L = [...frSet()].filter(k => !pk.includes(k)); return L.length ? L : [...frSet()]; } // PET_V101: 같이 모험 중인 친구는 빼고 다른 친구가 도와주러 옴"))
R.append(("'데려갈 친구 1명을 고르면 그 친구만 도와주러 와요 (고르지 않으면 이긴 보스 중 무작위)'",
          "'🐾 같이 모험할 친구 1명을 고르면 판이 끝날 때까지 곁에서 달려요 · 다른 친구들은 가끔 도와주러 와요'"))
R.append(("`데려갈 친구: ${pk.map(nm).join(' · ')}`", "`🐾 같이 모험 중: ${pk.map(nm).join(' · ')} · 판이 끝날 때까지 함께 달려요`"))
R.append(("'❤ 데려가는 중 (빼기)' : '데려가기'", "'🐾 같이 모험 중 (빼기)' : '🐾 같이 모험하기'"))
R.append(("<br>${fDesc(sel, lv)}<br>", "<br>도와주러 올 때: ${fDesc(sel, lv)}<br><span style=\"color:#c0407a\">같이 모험: ${petDesc(sel, lv)}</span><br>"))

# ---------- FIX_V101: 펭귄 그림 방향(뒤집기 목록에서 빼기), 친구 도감 ✕ 두 개 ----------
R.append((" b_penguin b_penguin2", ""))
R.append(("if (card.querySelector('.cl-x') ||", "if (card.querySelector('.cl-x,#fd-x') ||"))


def patch(path):
    t = io.open(path, encoding='utf-8').read()
    if MARK in t:
        print('이미 적용됨:', path); return
    for old, new in R:
        c = t.count(old)
        if c != 1:
            raise SystemExit(f'못 찾음/중복({c}): {old[:70]!r} in {path}')
        t = t.replace(old, new)
    # 옛 PERM 표 지우기: PERM_OLD_V23 = [ ... ]; 를 주석 배열로 남기지 않고 통째로 제거
    a = t.index('const PERM_OLD_V23 = [')
    b = t.index('];', a) + 2
    t = t[:a] + t[b:]
    # 상점 화면 교체
    a = t.index(OPEN_SHOP_START); b = t.index(OPEN_SHOP_END)
    t = t[:a] + NEW_SHOP + t[b:]
    io.open(path, 'w', encoding='utf-8').write(t)
    print('적용:', path)


if __name__ == '__main__':
    for p in (sys.argv[1:] or ['play/pungnyeon/index.html']):
        patch(p)
