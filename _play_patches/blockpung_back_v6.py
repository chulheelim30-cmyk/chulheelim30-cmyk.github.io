import sys,json
P='play/blockpung/index.html'
s=open(P,encoding='utf-8').read()
if 'BACK_V6' in s: sys.exit('done')
a="function pause() {"
assert s.count(a)==1
add='''/* BACK_V6 뒤로가기: 게임 중이면 일시정지, 일시정지 창이면 계속하기, 홈에서만 앱 종료 */
let bkPushed = false;
function bkPush() { try { history.pushState({ bp: 1 }, ''); bkPushed = true; } catch (e) {} }
bkPush();
addEventListener('popstate', () => {
  bkPushed = false;
  const ov = document.querySelector('.je-ov.on');
  if (G.state === 'play') { bkPush(); pause(); return; }
  if (ov && G.state === 'pause') { bkPush(); const b = ov.querySelector('.je-btn'); if (b) b.click(); return; }
  if (ov || G.state === 'over-wait' || G.state === 'stuck') { bkPush(); return; }
});
'''
s=s.replace(a,add+a)
b="function start(resume) {"
assert s.count(b)==1
s=s.replace(b,b+" if (!bkPushed) bkPush();")
open(P,'w',encoding='utf-8').write(s)
d=json.load(open('play/version.json')); d['v']+=1; json.dump(d,open('play/version.json','w')); print(d)
