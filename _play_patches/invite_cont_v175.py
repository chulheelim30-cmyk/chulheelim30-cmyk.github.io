"""친구 초대 링크를 보내기만 해도 이어하기 (12-08 22:56 대표 "친구초대만해도 이어하게해줘").
사용: python3 invite_cont_v175.py <저장소 또는 앱 www 경로>   (invite_noad_wording_v174.py 다음에)
- shareInvite: 공유 창에서 보냈거나 링크를 복사하면 true, 취소·실패면 false
- 친구가 가입해 받은 보너스가 있으면 그걸 먼저 씀(기존 그대로)
- 없으면 초대 링크를 보내는 순간 바로 이어하기. 하루 3번까지(INVCONT_MAX), 넘으면 링크만 보내고 안내
- 대상: 풍년이의 모험(rv-inv 버튼), 엔진 게임의 friendContBtns(디저트풍·소원돌탑·합쳐텐)
표시 INVCONT_V175 — 여러 번 돌려도 한 번만.
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1])
MARK = 'INVCONT_V175'

SHARE_OLD = """    if (!code) { toast('초대 링크를 만들지 못했어요. 잠시 후 다시 해 주세요'); return; }
    const url = inviteURL(game, code), name = NAMES[game] || '풍년게임즈', text = `${m.nick}님이 ${name}에서 같이 순위 겨루자고 해요! 🏆 링크를 누르면 친구 랭킹에 바로 들어와요.`;
    try { if (navigator.share) { await navigator.share({ title: name, text, url }); return; } } catch (e) { if (e && e.name === 'AbortError') return; }
    if (await copyText(text + '\\n' + url)) toast('초대 링크를 복사했어요! 친구에게 붙여넣어 보내요'); else toast(url, 6000);
  }"""
SHARE_NEW = """    if (!code) { toast('초대 링크를 만들지 못했어요. 잠시 후 다시 해 주세요'); return false; }
    const url = inviteURL(game, code), name = NAMES[game] || '풍년게임즈', text = `${m.nick}님이 ${name}에서 같이 순위 겨루자고 해요! 🏆 링크를 누르면 친구 랭킹에 바로 들어와요.`;
    try { if (navigator.share) { await navigator.share({ title: name, text, url }); return true; } } catch (e) { if (e && e.name === 'AbortError') return false; }
    if (await copyText(text + '\\n' + url)) { toast('초대 링크를 복사했어요! 친구에게 붙여넣어 보내요'); return true; } toast(url, 6000); return false;
  }
  /*INVCONT_V175 초대 링크만 보내도 이어하기, 하루 3번*/
  const INVCONT_MAX = 3;
  function invContKey() { const d = new Date(Date.now() + 9 * 3600e3); return 'invc:' + d.toISOString().slice(0, 10); }
  PR.inviteContLeft = function () { return Math.max(0, INVCONT_MAX - (LS.get(invContKey(), 0) || 0)); };
  PR.inviteCont = async function (game) { // 보너스(친구 가입) 먼저, 없으면 링크를 보내면 바로 이어하기. true면 이어하기
    try { const n = await PR.bonusCount(); if (n > 0 && await PR.bonusClaim()) return true; } catch (e) {}
    const left = PR.inviteContLeft();
    const ok = await shareInvite(game);
    if (!ok) return false;
    if (left <= 0) { setTimeout(() => toast('오늘 친구 초대 이어하기는 다 썼어요. 내일 다시 할 수 있어요!', 4500), 1200); return false; }
    LS.set(invContKey(), INVCONT_MAX - left + 1); return true;
  };"""

ADV_OLD = """  rvStop(); try { const n = await PungRank.bonusCount(); if (n > 0 && await PungRank.bonusClaim()) { $('rv-ask').hidden = true; doRevive(); return; } await PungRank.shareInvite('pungadventure'); setTimeout(() => { try { PungRank.toast('친구가 링크로 들어와 닉네임을 만들면 이어하기가 생겨요!'); } catch (e) {} }, 2600); } catch (e) {}
});"""
ADV_NEW = """  rvStop(); try { if (await PungRank.inviteCont('pungadventure')) { $('rv-ask').hidden = true; doRevive(); return; } } catch (e) {} /*INVCONT_V175*/
});"""

ENG_OLD = """        const n = await PR.bonusCount();
        if (n > 0) { if (await PR.bonusClaim()) { window.__cdHold = false; close(); go(); return; } }
        await shareInvite(JE.gameId); setTimeout(() => toast('친구가 링크로 들어와 닉네임을 만들면 이어하기가 생겨요!', 4500), 2600);
      } catch (e) {}"""
ENG_NEW = """        if (await PR.inviteCont(JE.gameId)) { window.__cdHold = false; close(); go(); return; } /*INVCONT_V175*/
      } catch (e) {}"""

for f in sorted(root.glob('play/*/index.html')):
    s = f.read_text(encoding='utf-8')
    if MARK in s or 'async function shareInvite' not in s:
        continue
    assert SHARE_OLD in s, ('shareInvite', f)
    s = s.replace(SHARE_OLD, SHARE_NEW, 1)
    if "$('rv-inv').addEventListener" in s:
        assert ADV_OLD in s, ('adv', f); s = s.replace(ADV_OLD, ADV_NEW, 1)
    if ENG_OLD in s:
        s = s.replace(ENG_OLD, ENG_NEW, 1)
    f.write_text(s, encoding='utf-8')
    print('고침', f)
