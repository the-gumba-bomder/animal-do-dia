const fs=require('fs');const out={};
const load=f=>{let s=fs.readFileSync(f,'utf8');const a=s.indexOf('const slug'),b=s.indexOf('const M = Modifier');return new Function(s.slice(0,b)+';return {BICHOS,SIL,drawing,cod,T1,TITULO,glyphPath,widthOf}')()};
const W5=load('/home/claude/animais/pacote/animal-w5/widget.js'),W4=load('/home/claude/animais/pacote/animal-w4/widget.js');
const pts=(W,t)=>{const p=W.drawing(t);if(/[CQ]/.test(p))return null;return p.slice(1,-1).split('L').map(q=>q.split(' ').map(Number))};
// simplificação: tira o ponto que menos muda a área até caber (curvas ficam, retas perdem pontos)
const slim=(P,n)=>{P=P.filter((p,i)=>{const q=P[(i+1)%P.length];return p[0]!==q[0]||p[1]!==q[1]});const ar=i=>{const a=P[(i+P.length-1)%P.length],b=P[i],c=P[(i+1)%P.length];return Math.abs((b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]))/2};
 while(P.length>n){let m=1e9,k=0;for(let i=0;i<P.length;i++){const v=ar(i);if(v<m){m=v;k=i}}P.splice(k,1)}return P};
// mesma conta que o widget fará: curva que passa por todos os pontos, com quina só onde o contorno vira de verdade
const curve=P=>{const n=P.length,u=i=>{const a=P[(i+n-1)%n],b=P[i%n],c=P[(i+1)%n],p=[b[0]-a[0],b[1]-a[1]],q=[c[0]-b[0],c[1]-b[1]],lp=Math.hypot(...p)||1,lq=Math.hypot(...q)||1;if((p[0]*q[0]+p[1]*q[1])/lp/lq<0.25)return[0,0];const t=[p[0]/lp*lq+q[0]/lq*lp,p[1]/lp*lq+q[1]/lq*lp],l=Math.hypot(...t)||1;return[t[0]/l,t[1]/l]};
 let o='M'+P[0].join(' ');for(let i=0;i<n;i++){const b=P[i],c=P[(i+1)%n],l=Math.hypot(c[0]-b[0],c[1]-b[1])/3,s=u(i),e=u((i+1)%n);o+='C'+[b[0]+s[0]*l,b[1]+s[1]*l,c[0]-e[0]*l,c[1]-e[1]*l,c[0],c[1]].map(v=>Math.round(v*10)/10).join(' ')}return o+'Z'};
const S={};for(const k in W5.SIL){const a=W5.SIL[k],p=pts(W4,W4.SIL[k][3]);S[k]={cm:a[0],w:a[1],h:a[2],old:W5.drawing(a[3]),raw:p?W4.drawing(W4.SIL[k][3]):null,neu:p?curve(slim(p.slice(),92)):W5.drawing(a[3]),n:p?slim(p.slice(),92).length:0,pts:p?slim(p.slice(),92):null}}
const T=[];let x=1;for(const c of W5.TITULO){if(c!==' ')T.push([x,W5.glyphPath(W5.T1[c][1])]);x+=c===' '?50:W5.T1[c][0]}
fs.writeFileSync('/home/claude/fg/paths.json',JSON.stringify({S,T,tw:W5.widthOf(W5.TITULO)+4,B:W5.BICHOS}));
