/* 왕년이 찾기 퍼즐 엔진
   규칙: 풍년이(P)마다 상하좌우에 왕년이가 딱 1마리, 왕년이 곁의 풍년이도 딱 1마리(그래서 풍년이 둘이 만나는 칸에는 못 숨는다). 왕년이끼리는 대각선으로도 닿지 않는다.
   가장자리 숫자 = 그 줄에 숨은 왕년이 수. 올빼미(O) = 둘레 8칸에 숨은 왕년이 수.
   칸 상태: 0 모름, 1 왕년이, 2 비었음 */
const Engine=(()=>{
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const near4=(i,n)=>{const r=i/n|0,c=i%n,a=[];if(r)a.push(i-n);if(r<n-1)a.push(i+n);if(c)a.push(i-1);if(c<n-1)a.push(i+1);return a};
const near8=(i,n)=>{const r=i/n|0,c=i%n,a=[];for(let y=-1;y<2;y++)for(let x=-1;x<2;x++)if((x||y)&&r+y>=0&&r+y<n&&c+x>=0&&c+x<n)a.push((r+y)*n+c+x);return a};
/* 묶음: 왕년이가 정확히 k마리인 칸들 */
function groups(p){if(p._g)return p._g;const n=p.n,g=[];
  p.pung.forEach(i=>g.push({t:'pung',at:i,k:1,c:near4(i,n).filter(j=>!p.block[j])}));
  for(let r=0;r<n;r++)if(p.row[r]!=null)g.push({t:'row',at:r,k:p.row[r],c:[...Array(n)].map((_,c)=>r*n+c).filter(j=>!p.block[j])});
  for(let c=0;c<n;c++)if(p.col[c]!=null)g.push({t:'col',at:c,k:p.col[c],c:[...Array(n)].map((_,r)=>r*n+c).filter(j=>!p.block[j])});
  p.owl.forEach(o=>g.push({t:'owl',at:o.i,k:o.k,c:near8(o.i,n).filter(j=>!p.block[j])}));
  return p._g=g}
/* 풀숲(숨을 수 있는 칸)만 0, 나머지는 처음부터 2 */
const init=p=>[...Array(p.n**2).keys()].map(i=>!p.block[i]&&near4(i,p.n).filter(j=>p.block[j]==='P').length===1?0:2);
/* 한 번의 추리. 반환 {lv,why,at,set:[[칸,값]]} | {bad:1} | null */
function basic(p,s){const n=p.n;
  for(let i=0;i<n*n;i++)if(s[i]===1){const e=near8(i,n);if(e.some(j=>s[j]===1))return{bad:1};
    const z=e.filter(j=>!p.block[j]&&s[j]===0);if(z.length)return{lv:1,why:'touch',at:i,set:z.map(j=>[j,2])}}
  for(const g of groups(p)){let y=0;const z=[];for(const j of g.c)s[j]===1?y++:s[j]===0&&z.push(j);
    if(y>g.k||y+z.length<g.k)return{bad:1};
    if(z.length&&y===g.k)return{lv:1,why:'full',g,set:z.map(j=>[j,2])};
    if(z.length&&y+z.length===g.k)return{lv:1,why:'rest',g,set:z.map(j=>[j,1])}}
  let tot=0;for(let i=0;i<n*n;i++)tot+=s[i]===1;if(tot>p.pung.length)return{bad:1};
  return null}
/* 줄·풍년이·올빼미 하나 안에서 가능한 배치를 모두 따져 공통점 찾기 */
function combos(p,s){const n=p.n;
  for(const g of groups(p)){const z=g.c.filter(j=>s[j]===0),y=g.c.filter(j=>s[j]===1).length,k=g.k-y;
    if(!z.length||k<1)continue;
    const on={},kill={};let cnt=0;
    const go=(a,ch)=>{if(ch.length===k){cnt++;ch.forEach(j=>on[j]=(on[j]||0)+1);const u=new Set;ch.forEach(j=>near8(j,n).forEach(q=>s[q]===0&&!p.block[q]&&u.add(q)));u.forEach(q=>kill[q]=(kill[q]||0)+1);return}
      for(let i=a;i<z.length;i++)if(!ch.some(j=>near8(j,n).includes(z[i])))go(i+1,[...ch,z[i]])};
    go(0,[]);if(!cnt)return{bad:1};
    const set=[];z.forEach(j=>{if(on[j]===cnt)set.push([j,1]);else if(!on[j])set.push([j,2])});
    Object.keys(kill).forEach(q=>{if(kill[q]===cnt&&!z.includes(+q))set.push([+q,2])});
    if(set.length)return{lv:2,why:'combo',g,set}}
  return null}
const run=(p,s)=>{for(;;){const d=basic(p,s);if(!d)return 1;if(d.bad)return 0;d.set.forEach(([i,v])=>s[i]=v)}};
/* 이 칸이라고 가정하면 막히는지 */
function assume(p,s){for(let i=0;i<p.n**2;i++)if(!p.block[i]&&s[i]===0)for(const v of[1,2]){const t=s.slice();t[i]=v;if(!run(p,t))return{lv:3,why:v===1?'no':'must',at:i,set:[[i,3-v]]}}return null}
const step=(p,s)=>basic(p,s)||combos(p,s)||assume(p,s);
/* 찍지 않고 풀리는지 + 난이도. 추리가 모두 확실하므로 풀리면 정답은 하나뿐이다 */
function grade(p,max=3){const s=init(p),c=[0,0,0,0];
  for(;;){if(s.every((v,i)=>v||p.block[i]))break;const d=basic(p,s)||max>1&&combos(p,s)||max>2&&assume(p,s);if(!d||d.bad)return null;c[d.lv]++;d.set.forEach(([i,v])=>s[i]=v)}
  return{s,c,top:c[3]?3:c[2]?2:1}}
function draft(n,m,owls,hide,R){const N=n*n,ids=[...Array(N).keys()],sh=a=>{for(let i=a.length-1;i>0;i--){const j=R()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
  const w=new Set,b=Array(N).fill(0),pung=[];
  for(const i of sh(ids)){if(w.size===m)break;if(b[i]||near8(i,n).some(j=>w.has(j))||near4(i,n).some(j=>b[j]==='P'))continue;const q=sh(near4(i,n).filter(j=>!b[j]&&!w.has(j)&&!near4(j,n).some(x=>w.has(x))));if(!q.length)continue;w.add(i);b[q[0]]='P';pung.push(q[0])}
  if(w.size<m)return null;
  const owl=[];for(const i of sh([...ids])){if(owl.length===owls)break;if(b[i]||w.has(i))continue;const k=near8(i,n).filter(j=>w.has(j)).length;if(k<1)continue;b[i]='O';owl.push({i,k})}
  const row=Array(n).fill(0),col=Array(n).fill(0);w.forEach(i=>{row[i/n|0]++;col[i%n]++});
  const L=sh([...Array(2*n).keys()]);
  return{p:{n,pung:pung.sort((a,b)=>a-b),block:b,owl,row,col},L,hide}}
/* want: 원하는 난이도(1~3) */
function make(o,seed){const R=rng(seed);let best=null;
  for(let t=0;t<(o.tries||400);t++){const d=draft(o.n,o.m,o.owls||0,o.hide||0,R);if(!d)continue;const p=d.p;let g=grade(p,o.want);if(!g)continue;
    let h=0;for(const l of d.L){if(h>=d.hide)break;const a=l<o.n?p.row:p.col,x=l%o.n,v=a[x];a[x]=null;p._g=null;const q=grade(p,o.want);if(q){g=q;h++}else{a[x]=v;p._g=null}}
    if(h<d.hide)continue;
    const sc=g.c[1]+g.c[2]*3+g.c[3]*8;
    if(g.top===o.want){p.sol=g.s;p.top=g.top;p.sc=sc;delete p._g;return p}
    if(!best||g.top>best.top){p.sol=g.s;p.top=g.top;p.sc=sc;best=p}}
  if(best)delete best._g;return best}
return{make,step,init,grade,near4,near8,groups,rng}})();
if(typeof module!=='undefined')module.exports=Engine;
