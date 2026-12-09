import re
p='play/blockpung/index.html'; s=open(p,encoding='utf-8').read()
assert 'MAP_V17' not in s
a=s.index('function msMap() {'); b=s.index('function msStart(n) {')
new='''function msMap() { /*MAP_V17*/
  const d = msLoad(), cur = d.lv; let rows = '';
  for (let n = cur + 2; n >= 1; n--) { const st = d.stars[n] | 0, lock = n > cur, now = n === cur, g = msGoal(n);
    if (now) rows += `<div class="mp-now" data-lv="${n}"><img src="img/pungi_sit.webp" alt=""><div><small>지금 도전 중</small><b>Lv.${n} · ${msText(g)}</b><i>블록 ${g.limit}개 안에</i></div></div>`;
    else rows += `<div class="mp-r${lock ? ' lk' : ' dn'}" data-lv="${lock ? '' : n}"><span class="mp-d">${lock ? '🔒' : '✓'}</span><div><b>Lv.${n} · ${msText(g)}</b>${!lock ? `<i>${'★'.repeat(st)}${'☆'.repeat(3 - st)}</i>` : ''}</div></div>`; }
  const css = `<style>.mp-l{position:relative;display:flex;flex-direction:column;gap:10px;margin:8px 0 4px;max-height:46vh;overflow-y:auto;text-align:left;padding:2px}
.mp-l::before{content:'';position:absolute;left:23px;top:10px;bottom:10px;width:3px;background:rgba(63,214,138,.45);border-radius:2px}
.mp-r{position:relative;display:flex;align-items:center;gap:12px;padding:6px 8px;border-radius:14px;font-size:14px;color:#f4effb}
.mp-r.dn{cursor:pointer}.mp-r.lk{opacity:.55}.mp-r i{display:block;font-style:normal;font-size:11px;color:#ffd23f;letter-spacing:2px}
.mp-d{flex:none;width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#2a2150;border:2px solid #3fd68a;color:#3fd68a;font-weight:900;font-size:15px;position:relative;z-index:1}
.mp-r.lk .mp-d{border-color:#6a5a98;color:#9d8fc8;font-size:13px}
.mp-now{position:relative;display:flex;align-items:center;gap:12px;padding:10px;border-radius:18px;background:rgba(255,210,63,.12);border:2px solid #ffd23f;box-shadow:0 0 18px rgba(255,210,63,.25);z-index:1}
.mp-now img{flex:none;width:54px;height:54px;border-radius:50%;padding:5px;box-sizing:border-box;object-fit:contain;background:radial-gradient(circle at 50% 35%,#4a3a82,#241b45);border:2px solid #ffd23f}
.mp-now small{display:block;font-size:11px;color:#ffd23f}.mp-now b{display:block;font-size:15px;color:#fff;margin:1px 0}.mp-now i{font-style:normal;font-size:12px;color:#cfc3ee}</style>`;
  const m = JE.ui.modal(`${css}<h2>미션 맵</h2><div class="mp-l">${rows}</div>`, [
    { label: `▶ Lv.${cur} 도전하기`, onClick: () => msStart(cur) },
    { label: '처음으로', cls: 'ghost', onClick: () => home() },
  ]);
  m.el.querySelectorAll('.mp-r.dn[data-lv]').forEach(el => { const n = +el.dataset.lv; if (n) el.onclick = () => { m.close(); msStart(n); }; });
  const ne = m.el.querySelector('.mp-now'); if (ne && ne.scrollIntoView) setTimeout(() => ne.scrollIntoView({ block: 'center' }), 30);
}
'''
s=s[:a]+new+s[b:]
open(p,'w',encoding='utf-8').write(s)
