/*PE_TRACK v1 (12-02): 익명 이용 통계 — 유입 경로·게임 시작/끝·광고 시청만. 이름·연락처·IP 저장 안 함.
  ?src=yt 처럼 들어오면 유입 경로로 기록. ?me=1 로 한 번 열면 그 기기는 집계에서 빠짐. 자동화 브라우저도 빠짐. */
(function () {
  'use strict';
  if (window.__PE) return;
  var U = 'https://guwnuaeainixryxdxids.supabase.co/rest/v1/page_events',
      K = 'sb_publishable_hv3vbXs_oAme0P-Dbcus2Q_1p5u90SN';
  var off = false, q = location.search;
  try { if (/[?&]me=1/.test(q)) localStorage.setItem('pe_me', '1'); off = localStorage.getItem('pe_me') === '1'; } catch (e) {}
  var app = !!(window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform());
  if (!/\.github\.io$/.test(location.hostname) && !app) off = true;
  if (navigator.webdriver) off = true;
  var TEST = /[?&]pe=test/.test(q); if (TEST) off = false;   // 점검용: 기록에 test 표시
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  var vid = ls('pe_vid'), isNew = 0;
  if (!vid) { vid = Math.random().toString(36).slice(2) + Date.now().toString(36); ls('pe_vid', vid); isNew = 1; }
  // 유입 경로: ?src= / utm_source → 인앱 브라우저 표시 → referrer 호스트 → direct
  var p = new URLSearchParams(q), ua = navigator.userAgent || '';
  var src = (p.get('src') || p.get('utm_source') || '').toLowerCase().replace(/[^a-z0-9_.-]/g, '').slice(0, 40);
  if (p.get('utm_campaign')) src = (src || 'utm') + ':' + p.get('utm_campaign').toLowerCase().replace(/[^a-z0-9_.-]/g, '').slice(0, 30);
  if (!src) {
    try { src = sessionStorage.getItem('pe_src') || ''; } catch (e) {}
    if (!src) src = /KAKAOTALK/i.test(ua) ? 'kakao' : /Instagram/i.test(ua) ? 'instagram' : /NAVER/.test(ua) ? 'naver' :
      (function () { try { var h = new URL(document.referrer).hostname; return h === location.hostname ? 'internal' : h.replace(/^www\./, ''); } catch (e) { return 'direct'; } })();
  }
  try { sessionStorage.setItem('pe_src', src); } catch (e) {}
  if (!ls('pe_src1')) ls('pe_src1', src);           // 처음 들어온 경로(첫 방문 기준)
  if (!ls('pe_d1')) ls('pe_d1', String(Date.now()));
  var m = location.pathname.match(/\/play\/([a-z]+)\//), G = m ? m[1] : 'hub';
  var dsf = Math.floor((Date.now() - (+ls('pe_d1') || Date.now())) / 864e5); // 첫 방문 후 지난 날
  function send(ev, meta) {
    if (off) return;
    meta = meta || {}; meta.g = meta.g || G; meta.d = dsf; if (app) meta.app = 1; if (TEST) meta.test = 1;
    try {
      fetch(U, { method: 'POST', keepalive: true,
        headers: { apikey: K, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
        body: JSON.stringify({ site: 'pung', event: ev, vid: vid, src: src, mobile: /Mobi|Android|iPhone/i.test(ua), meta: meta }) }).catch(function () {});
    } catch (e) {}
  }
  window.__PE = { send: send, src: src, vid: vid };
  send('visit', { n: isNew, f: ls('pe_src1') });

  // 판 시작·끝: 11개 게임 공통 랭킹 라이브러리(PungRank)에 붙임
  // 판 시작이 잡히는 게임(풍년이의 모험)은 시작~끝 한 쌍만, 안 잡히는 게임은 3초 간격으로 한 판.
  // 화면을 벗어날 때의 중간 저장은 판 끝으로 세지 않음(시작만 있고 끝이 없으면 '중간 이탈 판').
  var t0 = 0, inRun = false, seenStart = false, lastEnd = 0;
  function hookRank() {
    var R = window.PungRank; if (!R || R.__pe) return !!R; R.__pe = 1;
    var st = R.start, sb = R.submit;
    if (st) R.start = function () { t0 = Date.now(); inRun = true; seenStart = true; send('start'); return st.apply(this, arguments); };
    if (sb) R.submit = function (game, score, durMs) {
      var now = Date.now();
      if (!document.hidden && (seenStart ? inRun : now - lastEnd > 3000)) {
        var dur = durMs != null ? durMs : (t0 ? now - t0 : null);
        send('end', { s: Math.floor(+score || 0), dur: dur != null ? Math.round(dur / 1000) : null });
        inRun = false; lastEnd = now;
      }
      return sb.apply(this, arguments);
    };
    return true;
  }
  // 광고(앱에서만 있음): 보상형·전면 결과 기록
  function hookAds() {
    var A = window.PA_ADS; if (!A || A.__pe) return; A.__pe = 1;
    ['rewarded', 'interstitial'].forEach(function (k) {
      var f = A[k]; if (typeof f !== 'function') return;
      A[k] = function () {
        var r = f.apply(this, arguments), kk = k === 'rewarded' ? 'rv' : 'is';
        if (r && r.then) r.then(function (x) { send('ad', { k: kk, r: String(x == null ? 'ok' : x).slice(0, 10) }); }, function () { send('ad', { k: kk, r: 'err' }); });
        else send('ad', { k: kk, r: 'ok' });
        return r;
      };
    });
  }
  // 게임 목록·스토어 링크 클릭
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('a[href]'); if (!a) return;
    var h = a.getAttribute('href') || '';
    var to = /play\.google\.com|apps\.apple\.com/.test(h) ? 'store' : (h.match(/^(?:\.\/|\/play\/)?([a-z]+)\/(?:\?|$)/) || [])[1];
    if (to) send('click', { to: to });
  }, true);
  var tries = 0;
  (function wait() { var ok = hookRank(); hookAds(); if ((!ok || !window.PA_ADS) && ++tries < 40) setTimeout(wait, 250); })();
})();
