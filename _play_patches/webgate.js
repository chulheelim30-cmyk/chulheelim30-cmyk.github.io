/*WEBGATE v1 (12-02 대표: 출시하면 웹은 막고 앱으로 연결). /play/gate.json 의 on 이 true 면 웹 게임 대신 '앱에서 플레이' 화면.
  앱 안(Capacitor)·대표 기기(?me=1 로 한 번 연 기기)·?web=1 은 그대로. 출시 전 게임은 '출시 예정' + 알림 안내. */
(function () {
  try {
    if (window.Capacitor || !/\.github\.io$/.test(location.hostname)) return;
    var q = location.search; if (/[?&](web|me)=1/.test(q)) return;
    try { if (localStorage.getItem('pe_me') === '1') return; } catch (e) {}
    var m = location.pathname.match(/\/play\/([a-z]+)\//), id = m ? m[1] : 'hub';
    var hide = document.createElement('style'); hide.id = 'wg-hide'; hide.textContent = 'html{visibility:hidden}'; document.documentElement.appendChild(hide);
    var show = function () { var h = document.getElementById('wg-hide'); if (h) h.remove(); };
    setTimeout(show, 2500);
    fetch('/play/gate.json?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (g) {
      if (!g || !g.on) { show(); return; }
      var A = g.apps || {}, F = '"Pretendard","Apple SD Gothic Neo","Noto Sans KR",system-ui,sans-serif';
      var store = function (pkg) { return 'https://play.google.com/store/apps/details?id=' + pkg + '&referrer=utm_source%3Dweb_gate'; };
      var card = function (k) { var a = A[k]; return '<a class="wg-app" href="' + store(a.pkg) + '"><img src="/play/' + k + '/icon.png" alt=""><span><b>' + a.name + '</b><small>Google Play에서 받기</small></span><i>설치</i></a>'; };
      var body;
      if (id !== 'hub' && A[id] && A[id].live) body = '<img class="wg-ic" src="/play/' + id + '/icon.png" alt=""><h1>' + A[id].name + '</h1><p>이제 앱에서 만나요.<br>설치하면 더 빠르고 편하게 즐길 수 있어요.</p><a class="wg-btn" href="' + store(A[id].pkg) + '">Google Play에서 받기</a><p class="wg-s">아이폰은 준비 중이에요.</p>';
      else if (id !== 'hub') body = '<h1>곧 출시돼요</h1><p>이 게임은 출시 준비 중이에요.<br>지금 나온 게임부터 만나 보세요.</p><div class="wg-list">' + Object.keys(A).filter(function (k) { return A[k].live; }).map(card).join('') + '</div>';
      else body = '<h1>앱에서 플레이</h1><p>지금 나온 게임이에요.</p><div class="wg-list">' + Object.keys(A).filter(function (k) { return A[k].live; }).map(card).join('') + '</div><p class="wg-s">새 게임 7종 출시 예정 · 아이폰은 준비 중</p>';
      var st = document.createElement('style');
      st.textContent = '#wg{position:fixed;inset:0;z-index:2147483647;background:#FBF3E6;display:flex;align-items:center;justify-content:center;padding:24px;font-family:' + F + ';color:#4A3A33;overflow:auto}' +
        '#wg .wg-c{width:100%;max-width:420px;background:#FFFBF4;border-radius:28px;padding:32px 22px;text-align:center;box-shadow:0 16px 48px rgba(74,58,51,.14)}' +
        '#wg h1{font-size:28px;font-weight:900;margin:12px 0 6px;letter-spacing:-.03em}#wg p{font-size:15px;line-height:1.6;color:#7A6A5F;margin:0 0 18px}' +
        '#wg .wg-ic{width:110px;height:110px;border-radius:28px;box-shadow:0 8px 24px rgba(74,58,51,.18)}' +
        '#wg .wg-btn{display:block;background:#4A3A33;color:#fff;text-decoration:none;font-weight:800;font-size:17px;padding:17px;border-radius:16px}' +
        '#wg .wg-s{font-size:13px;margin:14px 0 0}#wg .wg-list{display:flex;flex-direction:column;gap:10px;text-align:left}' +
        '#wg .wg-app{display:flex;align-items:center;gap:12px;background:#F6EEE3;border-radius:18px;padding:12px;text-decoration:none;color:#4A3A33}' +
        '#wg .wg-app img{width:54px;height:54px;border-radius:14px}#wg .wg-app span{flex:1}#wg .wg-app b{display:block;font-size:16px}#wg .wg-app small{color:#9C8C80;font-size:12px}' +
        '#wg .wg-app i{font-style:normal;background:#4A3A33;color:#fff;font-weight:800;font-size:13px;padding:8px 12px;border-radius:999px}';
      document.head.appendChild(st);
      var d = document.createElement('div'); d.id = 'wg'; d.innerHTML = '<div class="wg-c">' + body + '</div>';
      var put = function () { document.body.appendChild(d); show(); try { window.__PE && window.__PE.send('gate', { g: id }); } catch (e) {} try { if (window.JE && JE.audio && JE.audio.ctx) JE.audio.ctx.suspend(); } catch (e) {} };
      if (document.body) put(); else document.addEventListener('DOMContentLoaded', put);
    }).catch(show);
  } catch (e) {}
})();
