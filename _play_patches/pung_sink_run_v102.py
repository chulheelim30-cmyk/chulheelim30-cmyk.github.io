# -*- coding: utf-8 -*-
"""SINK_V102 + PETRUN_V102 (12-02 대표)
1) 꾸미기를 간식으로 바로 열기: 잠긴 꾸미기(분홍 리본·투쟁 머리띠 빼고 10종)를 상점 간식으로 살 수 있음. 두 번 눌러야 사짐(실수 방지). 원래 조건으로 여는 길도 그대로
2) 준비물 묶음: '한 판 준비물' 탭 맨 앞에 풀세트 두 종 (5종 1개씩 970→790, 5종 3개씩 2,910→2,190)
3) 같이 모험 땅 동물: 날개 달린 친구(+빙글이 로봇)만 둥실 날고, 나머지는 땅에서 달리며 풍년이가 뛴 자리에서 똑같이 점프. 왕년이가 오면 왕년이 머리 위에 올라탐(자리 겹침 방지)
사용: python3 pung_sink_run_v102.py [index.html 경로 ...]  (기본: play/pungnyeon/index.html)
v101 패치(pung_shop_story_v101.py) 뒤에 돌려야 함
"""
import sys, io

MARK = 'SINK_V102'
R = []

# ---------- 1) 꾸미기 간식 구매 ----------
OPEN_DECO_START = "function openDeco() {"
OPEN_DECO_END = "let SHOP_TAB = 'perm'; // SHOP_V101"
NEW_DECO = r"""/* SINK_V102: 잠긴 꾸미기를 상점 간식으로 바로 열기 (원래 조건으로 열리는 길도 그대로). 두 번 눌러야 사짐 */
const DECO_PRICE = { scarf: 300, beanie: 600, flower: 1000, bowtie: 1500, crown: 1200, glasses: 1200, cape: 2000, santa: 2500, raincoat: 2000, backpack: 3000 };
const decoBought = () => { try { return JSON.parse(localStorage.getItem('pa2_decobuy') || '[]') || []; } catch (e) { return []; } };
const decoHas = d => decoOpen(d) || decoBought().includes(d.k);
let DECO_ARM = '';
function openDeco() {
  localStorage.setItem('pa2_snk', DECO.tot); localStorage.setItem('pa2_coin', COIN);
  const row = (k, icon, name, open, lock, price) => { const can = !open && price && COIN >= price, arm = can && DECO_ARM === k;
    const sub = open ? (DECO.cur === k ? '입는 중' : '입히기') : price ? `${lock}<br>${arm ? '<b style="color:#e0502a;font-size:11.5px">한 번 더 누르면 사요</b>' : `<em style="font-style:normal;font-weight:700;color:${can ? '#c26a10' : '#a89cc0'}">또는 🐟 ${price.toLocaleString()}</em>`}` : lock;
    return `<button class="dc${DECO.cur === k ? ' on' : ''}${open ? '' : ' lock'}" data-k="${k}"${can ? ` data-buy="${price}"` : ''} ${open || can ? '' : 'disabled'} style="${can ? 'cursor:pointer;' : ''}${arm ? 'border-color:#ff8a3a;' : ''}"><i>${open ? icon : '🔒'}</i><b>${name}</b><span>${sub}</span></button>`; };
  $('deco-grid').innerHTML = row('', '🐱', '그대로', true, '') + DECOS.map(d => row(d.k, d.icon, d.name, decoHas(d), d.bk ? '보스 5종 친구' : d.days ? `발도장 ${d.days}개` : d.dist ? `누적 ${d.dist.toLocaleString()}m` : d.naps ? `꿀잠 ${d.naps}번` : `간식 ${d.need.toLocaleString()}개`, DECO_PRICE[d.k])).join('');
  $('deco-n').textContent = `모은 간식 ${DECO.tot.toLocaleString()}개 · 상점 간식 🐟 ${COIN.toLocaleString()}`; $('deco').hidden = false;
}
$('deco-grid').addEventListener('click', e => { const b = e.target.closest('.dc'); if (!b || b.disabled) return; const k = b.dataset.k;
  if (b.dataset.buy) { const c = +b.dataset.buy; if (DECO_ARM !== k) { DECO_ARM = k; openDeco(); return; } DECO_ARM = ''; if (COIN < c) { openDeco(); return; }
    COIN -= c; localStorage.setItem('pa2_coin', COIN); const L = decoBought(); if (!L.includes(k)) L.push(k); localStorage.setItem('pa2_decobuy', JSON.stringify(L)); sfx('big'); }
  DECO_ARM = ''; DECO.cur = k; localStorage.setItem('pa2_deco', DECO.cur); openDeco(); });
"""
# 기존 꾸미기 클릭(입히기만) 지우기
R.append(("$('deco-grid').addEventListener('click', e => { const b = e.target.closest('.dc'); if (!b || b.disabled) return; DECO.cur = b.dataset.k; localStorage.setItem('pa2_deco', DECO.cur); openDeco(); });\n", ""))

# ---------- 2) 준비물 묶음 ----------
R.append(("    $('shop-grid').innerHTML = ITEMS.map(it => { const n = INV[it.k] | 0, off = !!INVOFF[it.k];",
          "    $('shop-grid').innerHTML = BUNS.map(u => { const full = ITEMS.reduce((a, it) => a + it.cost, 0) * u.n; return `<div class=\"dc it\" style=\"border-color:#ff8fc8;background:linear-gradient(#fff4fa,#ffe0ef)\"><i>${u.icon}</i><b>${u.nm}</b><span>준비물 5종 ${u.n}개씩</span><span><s style=\"color:#b8a0b0\">🐟 ${full.toLocaleString()}</s></span><span class=\"row\"><button data-bun=\"${u.k}\" ${COIN >= u.cost ? '' : 'disabled'} style=\"background:#ff8fc8;color:#fff\">🐟 ${u.cost.toLocaleString()}</button></span></div>`; }).join('') + ITEMS.map(it => { const n = INV[it.k] | 0, off = !!INVOFF[it.k];"))
R.append(("  const buy = e.target.closest('[data-buy]'), tog = e.target.closest('[data-tog]');",
          "  const buy = e.target.closest('[data-buy]'), tog = e.target.closest('[data-tog]'), bun = e.target.closest('[data-bun]');\n"
          "  if (bun) { const u = BUNS.find(x => x.k === bun.dataset.bun); if (!u || COIN < u.cost) return; COIN -= u.cost; ITEMS.forEach(it => { INV[it.k] = (INV[it.k] | 0) + u.n; }); localStorage.setItem('pa2_coin', COIN); invSave(); sfx('big'); openShop(); return; }"))
R.append(("function coinGain(n) {",
          "const BUNS = [{ k: 'b1', icon: '🎁', nm: '한 판 풀세트', n: 1, cost: 790 }, { k: 'b3', icon: '🎁', nm: '세 판 풀세트', n: 3, cost: 2190 }]; // SINK_V102: 준비물 묶음\nfunction coinGain(n) {"))

# ---------- 3) PETRUN_V102: 땅 동물은 땅에서 달림 ----------
R.append(("function stepPet(dt) { const P = G.pet; if (!P || G.state !== 'play') return; P.ph += dt * 4; P.x = PX() - 92; const ty = PL.y - 108; P.yb += (ty - P.yb) * Math.min(1, dt * 5); P.cd -= dt; if (P.cd <= 0) { P.cd = PET_CD; petFx(P); } }",
          r"""/* PETRUN_V102: 날개 달린 친구(+빙글이 로봇)만 둥실 날고, 나머지는 땅에서 달려요. 풍년이가 지나간 자리의 높이를 그대로 따라 뛰고, 왕년이가 오면 머리 위에 올라타요 */
const PET_AIR = new Set(['crow', 'owl', 'robot', 'bat', 'gull', 'pigeon', 'hawk', 'woodpecker', 'magpie', 'kingfisher']);
const petWangTop = () => { if (G.nap > 0) return 0; const on = G.wang > 0 || (G.wangOut > 0 && G.wangOut < 1.1); if (!on) return 0; const hide = G.boss && G.boss.hp > 0 && !G.braveB;
  if (G.wangOut > 0) return GY + 4 - 92 + 14; if (hide) return GY + 4 - (G.boss.kind === 'owl' ? 92 : 70) + 8; if (!PL.ground) return Math.min(GY + 4, PL.y + 26) - 98 + 16; return GY + 4 - 82 + 12; };
function stepPet(dt) { const P = G.pet; if (!P || G.state !== 'play') return; P.ph += dt * 4; P.air = PET_AIR.has(P.nk); P.x = PX() - (P.air ? 92 : 58);
  if (P.air) { const ty = PL.y - 108; P.yb += (ty - P.yb) * Math.min(1, dt * 5); }
  else { const H = P.hist || (P.hist = []); H.push([PX(), PL.y]); while (H.length > 2 && H[1][0] <= P.x) H.shift(); if (H.length > 240) H.splice(0, H.length - 240);
    let ty = H[0][0] <= P.x ? H[0][1] : GY; const top = petWangTop(); P.ride = !!top; if (top) ty = Math.min(ty, top); ty = Math.min(GY, ty) + 3;
    P.yb += (ty - P.yb) * Math.min(1, dt * (P.ride ? 9 : 18)); P.ox = P.ox == null ? -58 : P.ox + ((P.ride ? -102 : -58) - P.ox) * Math.min(1, dt * 8); P.dx = PX() + P.ox; }
  P.cd -= dt; if (P.cd <= 0) { P.cd = PET_CD; petFx(P); } }"""))
R.append(("const h = 58, w = im.naturalWidth * h / im.naturalHeight, x = P.x - G.cam, yb = P.yb + Math.sin(P.ph * 1.5) * 6;",
          "const h = 58, w = im.naturalWidth * h / im.naturalHeight, x = (P.air || P.dx == null ? P.x : P.dx) - G.cam, run = !P.air && !P.ride && P.yb >= GY - 2, yb = P.air ? P.yb + Math.sin(P.ph * 1.5) * 6 : P.yb - (run ? Math.abs(Math.sin(P.ph * 2.4)) * 5 : 0);"))
R.append(("ctx.save(); ctx.translate(x, yb); if (!BFL.has(fk)) ctx.scale(-1, 1); if (ff) ctx.filter = ff; ctx.drawImage(im, -w / 2, -h, w, h); ctx.restore();\n  const k = 1 - Math.max(0, P.cd) / PET_CD",
          "ctx.save(); ctx.translate(x, yb); if (run) ctx.rotate(Math.sin(P.ph * 2.4) * 0.05); if (!BFL.has(fk)) ctx.scale(-1, 1); if (ff) ctx.filter = ff; ctx.drawImage(im, -w / 2, -h, w, h); ctx.restore();\n  const k = 1 - Math.max(0, P.cd) / PET_CD"))
R.append(("function drawPet() {\n  const P = G.pet; if (!P || G.demo) return;", "function drawPet(front) {\n  const P = G.pet; if (!P || G.demo || (front ? P.air : !P.air)) return; /* PETRUN_V102: 나는 친구는 풍년이 뒤, 땅 친구는 풍년이 앞에서 나란히 */"))
R.append(("drawCat(); ctx.restore(); drawCape();", "drawCat(); ctx.restore(); drawCape(); drawPet(1);"))
R.append(("function petJoin() { G.pet = null;", "function petJoin() { /* PETRUN_V102 */ G.pet = null;"))
R.append(("G.pet = { nk, lv: frLevel(nk), cd: 6, n: 0, ph: 0, x: PX() - 92, yb: GY - 108 };",
          "G.pet = { nk, lv: frLevel(nk), cd: 6, n: 0, ph: 0, x: PX() - 92, yb: PET_AIR.has(nk) ? GY - 108 : GY + 3, hist: [] };"))


def patch(path):
    t = io.open(path, encoding='utf-8').read()
    if MARK in t:
        print('이미 적용됨:', path); return
    if 'SHOP_V101' not in t:
        raise SystemExit('v101 패치가 먼저 필요: ' + path)
    for old, new in R:
        c = t.count(old)
        if c != 1:
            raise SystemExit(f'못 찾음/중복({c}): {old[:70]!r} in {path}')
        t = t.replace(old, new)
    a = t.index(OPEN_DECO_START); b = t.index(OPEN_DECO_END)
    t = t[:a] + NEW_DECO + t[b:]
    io.open(path, 'w', encoding='utf-8').write(t)
    print('적용:', path)


if __name__ == '__main__':
    for p in (sys.argv[1:] or ['play/pungnyeon/index.html']):
        patch(p)
