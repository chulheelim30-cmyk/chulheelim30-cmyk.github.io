"""10종 랭킹 제출을 새 방식(pung_run + pung_submit2)으로 (12-02, RANKRUN_V105).
문제: 10종 엔진의 PungRank 는 옛 pung_submit 을 부름. 서버는 v48부터 옛 방식을 전부 거절(ok:false, 'legacy')
→ 닉네임 등록한 사람의 10종 점수가 랭킹에 안 올라감. 풍년이의 모험과 같은 코드로 맞춤.
사용: python3 rank_run_v105.py <웹 저장소 또는 pung-apps 경로>  (여러 번 돌려도 한 번만)"""
import sys, pathlib
root = pathlib.Path(sys.argv[1])
GAMES = 'jellystack blockpung hapchyeoten ddeokpung dotpung bangulpung taengtaengpung jumppung miklpung omokpung dessertpung'.split()
R = [
    ("  let markT = Date.now(), inviting = false;",
     "  let markT = Date.now(), inviting = false, runTok = null; /*RANKRUN_V105*/\n  async function newRun() { runTok = null; try { const r = await rpc('pung_run', {}); runTok = (r && r.run) || null; } catch (e) { runTok = null; } }\n  newRun();"),
    ("  function pendSet(game, s, dur) { const p = LS.get('pend', {}); if (!p[game] || s > p[game].s) { p[game] = { s, dur }; LS.set('pend', p); } }",
     "  function pendSet(game, s, dur, run) { const p = LS.get('pend', {}); if (!p[game] || s > p[game].s) { p[game] = { s, dur, run }; LS.set('pend', p); } }"),
    ("  async function send(game, s, dur) {", "  async function send(game, s, dur, run) {"),
    ("    if (navigator.onLine === false) { pendSet(game, s, dur); return { queued: true }; }",
     "    if (navigator.onLine === false) { pendSet(game, s, dur, run); return { queued: true }; }"),
    ("      const r = await rpc('pung_submit', { p_id: m.id, p_secret: m.secret, p_game: game, p_score: Math.floor(s), p_dur_ms: Math.floor(dur), p_sig: await sig(game, Math.floor(s), m.id) });\n      if (r && r.error === 'rate') { pendSet(game, s, dur); return r; }",
     "      const r = await rpc('pung_submit2', { p_id: m.id, p_secret: m.secret, p_game: game, p_score: Math.floor(s), p_run: run || null });\n      if (r && r.error === 'rate') { pendSet(game, s, dur, run); return r; }"),
    ("      pendSet(game, s, dur); return { queued: true };", "      pendSet(game, s, dur, run); return { queued: true };"),
    ("    for (const g of Object.keys(p)) await send(g, p[g].s, p[g].dur);", "    for (const g of Object.keys(p)) await send(g, p[g].s, p[g].dur, p[g].run);"),
    ("      const now = Date.now(), dur = durMs != null ? durMs : now - markT; markT = now;\n",
     "      const now = Date.now(), dur = durMs != null ? durMs : now - markT; markT = now; const run = runTok; newRun();\n"),
    ("      if (!me()) { pendSet(game, score, dur); return Promise.resolve({ queued: true }); }\n      return send(game, score, dur);",
     "      if (!me()) { pendSet(game, score, dur, run); return Promise.resolve({ queued: true }); }\n      return send(game, score, dur, run);"),
    ("    start() { markT = Date.now(); },", "    start() { markT = Date.now(); newRun(); },"),
]
for g in GAMES:
    f = root / 'play' / g / 'index.html'
    if not f.exists(): f = root / g / 'www' / 'index.html'
    if not f.exists(): print('skip', g); continue
    s = f.read_text(encoding='utf-8')
    if 'RANKRUN_V105' in s: print('ok', g, '(이미 적용)'); continue
    for a, b in R:
        assert s.count(a) == 1, (g, a[:60], s.count(a))
        s = s.replace(a, b)
    f.write_text(s, encoding='utf-8'); print('ok', g)
