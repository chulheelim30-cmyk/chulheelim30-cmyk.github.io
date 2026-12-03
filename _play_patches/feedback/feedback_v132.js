/* FEEDBACK_V132 (12-03): 홈 창 아래 '의견 보내기'. 홈페이지에 '의견을 매일 확인합니다'라고 약속한 통로.
 * Supabase RPC pung_feedback_send → 테이블 pung_feedback (읽기는 관리자만). 매일 21:13 예약 점검이 이 테이블을 읽음.
 * 한 기기 하루 5건, 2~1000자. 연락처는 선택. */
(function () {
  'use strict';
  const JE = window.JE, M = JE && JE.kit && JE.kit.meta; if (!JE || !M) return;
  const URL = 'https://guwnuaeainixryxdxids.supabase.co/rest/v1/rpc/pung_feedback_send';
  const KEY = 'sb_publishable_hv3vbXs_oAme0P-Dbcus2Q_1p5u90SN';
  const KINDS = [['bug', '버그·오류'], ['idea', '바라는 점'], ['praise', '좋았던 점'], ['etc', '기타']];
  const dev = () => {
    try { let d = localStorage.getItem('pung_fb_dev'); if (!d) { d = 'd' + Date.now().toString(36) + Math.random().toString(36).slice(2, 8); localStorage.setItem('pung_fb_dev', d); } return d; } catch (e) { return null; }
  };
  const isApp = () => { const C = window.Capacitor; return !!(C && C.isNativePlatform && C.isNativePlatform()); };
  const ver = () => { try { const m = (document.head.innerHTML.match(/var V=(\d+)/) || [])[1]; return m ? 'v' + m : ''; } catch (e) { return ''; } };
  const css = `
  .lb-fb{display:block;margin:12px auto 0;background:none!important;border:0!important;box-shadow:none!important;color:#9C8C80!important;font-size:13px!important;font-weight:600!important;text-decoration:underline;text-underline-offset:3px;padding:6px 10px;cursor:pointer}
  .fb-kinds{display:flex;flex-wrap:wrap;gap:5px;justify-content:center;margin:12px 0 10px}
  .fb-kinds button{border:0;border-radius:999px;padding:7px 10px;background:#F6EEE3;color:#4A3A33;font-weight:700;font-size:13px;font-family:inherit;white-space:nowrap}
  .fb-kinds button.on{background:var(--fb-ac,#FF7A59);color:#fff}
  .fb-box{width:100%;box-sizing:border-box;min-height:110px;border:2px solid #EADFD2;border-radius:16px;padding:12px;font-size:15px;font-family:inherit;color:#4A3A33;background:#fff;resize:none;outline:none}
  .fb-box:focus{border-color:var(--fb-ac,#FF7A59)}
  .fb-ct{width:100%;box-sizing:border-box;margin-top:8px;border:2px solid #EADFD2;border-radius:14px;padding:10px 12px;font-size:14px;font-family:inherit;color:#4A3A33;background:#fff;outline:none}
  .fb-note{font-size:12px!important;color:#9C8C80!important;margin:8px 0 0!important;line-height:1.45!important}`;
  const putCss = () => { if (document.getElementById('fb-css')) return; const s = document.createElement('style'); s.id = 'fb-css'; s.textContent = css; document.head.appendChild(s); };

  async function send(body) {
    const ctl = typeof AbortController !== 'undefined' ? new AbortController() : null, t = ctl && setTimeout(() => ctl.abort(), 8000);
    try {
      const r = await fetch(URL, { method: 'POST', headers: { apikey: KEY, Authorization: 'Bearer ' + KEY, 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: ctl && ctl.signal });
      if (!r.ok) return { ok: false, reason: 'http' };
      return await r.json();
    } catch (e) { return { ok: false, reason: 'net' }; } finally { if (t) clearTimeout(t); }
  }

  M.openFeedback = function () {
    putCss();
    let kind = 'idea';
    const ac = (JE.brand && JE.brand.accent && JE.brand.accent()) || '#FF7A59';
    const m = JE.ui.modal(`<h2>의견 보내기</h2><p>불편한 점, 바라는 점 모두 좋아요.<br>보내 주신 의견은 매일 확인해요.</p>
      <div class="fb-kinds" style="--fb-ac:${ac}">${KINDS.map(([k, t]) => `<button data-k="${k}" class="${k === kind ? 'on' : ''}">${t}</button>`).join('')}</div>
      <textarea class="fb-box" style="--fb-ac:${ac}" maxlength="1000" placeholder="예) 3판째에 화면이 멈췄어요"></textarea>
      <input class="fb-ct" style="--fb-ac:${ac}" maxlength="120" placeholder="답장 받을 이메일 (선택)">
      <p class="fb-note">개인정보(이름·전화번호)는 적지 말아 주세요. 이메일은 답장에만 써요.</p>`, [
      { label: '보내기', keepOpen: true, onClick: async (btn, close) => {
        const box = m.el.querySelector('.fb-box'), txt = (box.value || '').trim();
        if (txt.length < 2) { JE.ui.toast('내용을 조금만 더 적어 주세요'); box.focus(); return; }
        btn.disabled = true; btn.textContent = '보내는 중…';
        const r = await send({ p_game: JE.gameId || location.pathname.split('/').filter(Boolean).slice(-1)[0] || '?', p_kind: kind, p_body: txt,
          p_contact: (m.el.querySelector('.fb-ct').value || '').trim() || null, p_device: dev(), p_app_ver: ver(),
          p_platform: isApp() ? 'app' : 'web', p_ua: (navigator.userAgent || '').slice(0, 200) });
        if (r && r.ok) { close(); JE.ui.toast('고마워요! 잘 받았어요', 2000); return; }
        btn.disabled = false; btn.textContent = '보내기';
        JE.ui.toast(r && r.reason === 'limit' ? '오늘은 더 보낼 수 없어요. 내일 다시 보내 주세요' : '보내지 못했어요. 인터넷 연결을 확인해 주세요', 2200);
      } },
      { label: '닫기', cls: 'ghost' },
    ], { dismiss: () => {} });
    m.el.querySelectorAll('[data-k]').forEach(b => b.onclick = e => {
      e.stopPropagation(); kind = b.dataset.k; m.el.querySelectorAll('[data-k]').forEach(x => x.classList.toggle('on', x === b));
    });
  };

  const baseHome = M.homeExtra;
  if (typeof baseHome === 'function') M.homeExtra = function () { putCss(); return baseHome.apply(this, arguments) + '<button class="lb-fb" data-fb="1">의견 보내기</button>'; };
  const baseBind = M.bind;
  M.bind = function (modal) {
    if (typeof baseBind === 'function') baseBind.apply(this, arguments);
    if (!modal || !modal.el) return;
    modal.el.querySelectorAll('[data-fb]').forEach(b => b.onclick = e => { e.stopPropagation(); JE.sfx.tap(); M.openFeedback(); });
  };
})();
