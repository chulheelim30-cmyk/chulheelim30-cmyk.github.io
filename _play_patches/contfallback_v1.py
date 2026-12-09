import sys
OLD="    if (!me() || !LS.get('bonus:ok', 0)) return [];\n"
NEW="""    if (!me()) return [{ label: '👥 닉네임 만들고 친구 초대로 이어하기', cls: 'alt', keepOpen: true, onClick: async () => { window.__cdHold = true; try { await PR.open(JE.gameId, { invite: { score: 0 } }); } catch (e) {} } }]; /*CONTFB_V1*/
    if (!LS.get('bonus:ok', 0)) return [];
"""
for g in ['blockpung','dessertpung','stonetower','hapchyeoten']:
    p=f'play/{g}/index.html'; s=open(p,encoding='utf-8').read()
    if 'CONTFB_V1' in s: continue
    assert s.count(OLD)==1,g
    open(p,'w',encoding='utf-8').write(s.replace(OLD,NEW))
    print('ok',g)
