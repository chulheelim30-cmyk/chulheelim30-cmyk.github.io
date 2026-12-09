import sys,json,re
P='play/blockpung/index.html'
s=open(P,encoding='utf-8').read()
if 'MORE_V8' in s: sys.exit('done')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
i=s.index("const m = JE.ui.modal(`${JE.art ? JE.art.tag('pungi_' + (JE.sketch ? JE.sketch.pick(['love'")
j=s.index("[{ label: '닫기', cls: 'ghost' }]);",i)
new="const m = JE.ui.modal(`<style>.pk-games{max-height:58vh;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:2px}.pk-games a{min-height:0!important;padding:12px 8px!important}</style><h2>풍년게임즈 더보기</h2><p class=\"pk-note\" style=\"margin:2px 0 0\">풍년이랑 같이 노는 다른 게임이에요</p><div class=\"pk-games\">${list.map(card).join('')}</div>`, /*MORE_V8*/ "
s=s[:i]+new+s[j:]
rep("    M.refreshStamps().then(() => { const b = m.el && m.el.querySelector('.pk-board'); if (b) b.innerHTML = M.boardHTML(); M.checkMaster(); });\n","    M.refreshStamps().then(() => { M.checkMaster(); });\n")
rep('<button data-pk="games">다른 게임 <b>${M.stampCount()}/10</b></button></div>\n      ${M.d.streak','<button data-pk="games">다른 게임 <b>보기</b></button></div>\n      ${M.d.streak')
open(P,'w',encoding='utf-8').write(s)
d=json.load(open('play/version.json')); d['v']+=1; json.dump(d,open('play/version.json','w')); print(d)
