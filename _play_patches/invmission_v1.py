import sys
STREAK="""      ${M.d.streak > 0 ? `<p class="pk-note">연속 출석 ${M.d.streak}일${M.d.allDone ? ' · 오늘 도장 완료' : ''}</p>` : ''}`;
  };
  M.resultExtra"""
NEW="""      <div class="pk-row"><button data-pk="inv">👥 오늘의 미션 · 친구 초대하기 <b>${M.invDone() ? '완료!' : '0/1'}</b></button></div>`; /*INVM_V1 오늘의 미션은 친구 초대만*/
  };
  M.invDay = () => new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10);
  M.invDone = () => JE.store.get('invday', '') === M.invDay();
  M.invGo = async function (btn) {
    const PR = window.PungRank;
    if (!PR) return;
    if (!PR.inviteUrl || !PR.inviteUrl(JE.gameId)) { try { PR.open(JE.gameId); } catch (e) {} JE.ui.toast('닉네임을 만들면 친구를 초대할 수 있어요'); return; }
    let ok = false; try { ok = await PR.shareInvite(JE.gameId); } catch (e) {}
    if (ok) { JE.store.set('invday', M.invDay()); const b = btn && btn.querySelector('b'); if (b) b.textContent = '완료!'; JE.sfx.coin && JE.sfx.coin(); JE.ui.toast('오늘의 미션 완료!'); }
  };
  M.resultExtra"""
OLDBIND="      if (b.dataset.pk === 'share') { M.share(); return; }"
NEWBIND="      if (b.dataset.pk === 'inv') { M.invGo(b); return; }\n      if (b.dataset.pk === 'share') { M.share(); return; }"
for g in sys.argv[1:]:
    P=f'play/{g}/index.html'; s=open(P,encoding='utf-8').read()
    if 'INVM_V1' in s: print(g,'skip'); continue
    assert s.count(STREAK)==1,(g,'streak',s.count(STREAK)); assert s.count(OLDBIND)==1,(g,'bind')
    s=s.replace(STREAK,NEW).replace(OLDBIND,NEWBIND)
    open(P,'w',encoding='utf-8').write(s); print(g,'ok')
