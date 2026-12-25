// Gemensam motor för Albert & Abraham. Scener ligger i <ep>/scenes.js som window.SC={key(p,t,d)}
const c=document.getElementById('c'),g=c.getContext('2d'),W=1080,H=1920;
const GOLD='#E3B55B',IV='#F5EEDC',BL='#7fa8e6',NV='#0B1330';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647,gs=()=>Math.sqrt(-2*Math.log(rnd()+1e-9))*Math.cos(6.283*rnd());
const A=(a,f)=>{g.save();g.globalAlpha*=cl(a);f();g.restore()};
const glowC=(x,y,r,col,a=1)=>{const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,col);q.addColorStop(1,'rgba(0,0,0,0)');A(a,()=>{g.globalCompositeOperation='lighter';g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r)})};
const dot=(x,y,r,f)=>{g.fillStyle=f;g.beginPath();g.arc(x,y,r,0,7);g.fill()};
const path=(d,f,s,w)=>{const p=new Path2D(d);if(f){g.fillStyle=f;g.fill(p)}if(s){g.strokeStyle=s;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke(p)}};
const goldG=(y0,y1)=>{const q=g.createLinearGradient(0,y0,0,y1);q.addColorStop(0,'#f8e2a8');q.addColorStop(.55,GOLD);q.addColorStop(1,'#c8923a');return q};
function txt(s,x,y,z,o={}){g.save();g.font=`${o.w||600} ${z}px ${o.f||'O'}`;g.textAlign=o.al||'center';if(o.max){const m=g.measureText(s).width;if(m>o.max){z*=o.max/m;g.font=`${o.w||600} ${z}px ${o.f||'O'}`}}
 if(!o.flat){g.shadowColor='rgba(4,7,26,.95)';g.shadowBlur=26;g.shadowOffsetY=5}g.fillStyle=o.c==='gold'?goldG(y-z*.8,y+z*.1):o.c||IV;g.fillText(s,x,y);g.restore()}
const T1=(s,y,z,a,c='gold')=>A(ez(a),()=>txt(s,540,y+(1-ez(a))*30,z,{f:'S',w:400,c,max:900}));
const david=(x,y,r,col=GOLD,w=.17)=>{for(const q of[0,Math.PI]){g.beginPath();for(let a=0;a<3;a++)g[a?'lineTo':'moveTo'](x+r*Math.sin(q+a*2.0944),y-r*Math.cos(q+a*2.0944));g.closePath();g.strokeStyle=col;g.lineWidth=r*w;g.lineJoin='round';g.stroke()}};
const cross=(x,y,r,col=IV)=>{g.fillStyle=col;g.fillRect(x-r*.13,y-r,r*.26,r*2);g.fillRect(x-r*.62,y-r*.5,r*1.24,r*.26)};
const moon=(x,y,r,col=BL)=>{x-=r*.12;path(`M${x+r*.42},${y-r*.9}A${r},${r} 0 1 0 ${x+r*.42},${y+r*.9}A${r*.8},${r*.8} 0 1 1 ${x+r*.42},${y-r*.9}Z`,col)};
const layer=f=>{const k=document.createElement('canvas');k.width=1300;k.height=2100;const q=k.getContext('2d');f(q);return k};
const star=(q,x,y,r,a,col='#f5eedc')=>{q.globalAlpha=a;q.fillStyle=col;q.beginPath();q.arc(x,y,r,0,7);q.fill()};
const S1=layer(q=>{for(let i=0;i<900;i++)star(q,rnd()*1300,rnd()*1900,[.7,.9,1.2,1.7][i%4],.15+rnd()*.6)}),S2=layer(q=>{for(let i=0;i<2600;i++){const t=rnd()*1.3-.15;star(q,1300*t+gs()*85,1500-1150*t+gs()*110,[.6,.8,1.1][i%3],.08+rnd()*.4,'#dfe6ff')}});
const TW=Array.from({length:46},()=>[rnd()*1080,rnd()*1250,1.6+rnd()*2,rnd()*6.3,.6+rnd()*1.8]);
function sky(t){const q=g.createLinearGradient(0,0,0,H);[[0,'#070b20'],[.45,NV],[.78,'#1b2a55'],[1,'#33365a']].forEach(a=>q.addColorStop(...a));g.fillStyle=q;g.fillRect(0,0,W,H);
 glowC(620,820,900,'rgba(74,98,176,.34)');g.drawImage(S2,-110+t*.55,-60+t*.3);g.drawImage(S1,-60-t*.5,-20-t*.25);
 for(const [x,y,r,p,s] of TW)A(.35+.6*Math.abs(Math.sin(t*s+p)),()=>{dot(x,y,r,IV)})}
const dune=(y,a,f,p)=>{g.beginPath();g.moveTo(0,H);for(let x=0;x<=W;x+=20)g.lineTo(x,y+Math.sin(x/260+p)*a+Math.sin(x/610+p*2)*a*.8);g.lineTo(W,H);g.fillStyle=f;g.fill()};
const dunes=(t,o=0)=>{dune(1420+o,34,'#1a2345',1+t*.004);dune(1510+o,40,'#141b38',2.6-t*.006);dune(1620+o,34,'#0a1028',4+t*.008)};
function cap(t){for(const s of TL.sc)for(let i=0;i<s.l.length;i++){const l=s.l[i],nx=s.l[i+1]?s.l[i+1].t:l.e+.35;if(t<l.t-.05||t>=nx-.02)continue;
 const w=l.x.split(' '),L=w.map(x=>x.length+1.6),sum=L.reduce((a,b)=>a+b),rows=[[]];let z=62,a=0;g.font=`600 ${z}px O`;let rw=0;
 const tw=g.measureText(l.x).width,lim=tw>860?tw/Math.ceil(tw/800)+90:900;w.forEach((x,k)=>{const m=g.measureText(x+' ').width;if(rw+m>Math.min(lim,900)){rows.push([]);rw=0}rows[rows.length-1].push([x,m,(a+=L[k])-L[k]]);rw+=m});
 const y0=1470-(rows.length-1)*76;A(ez((t-l.t+.05)*7),()=>{rows.forEach((r,j)=>{let x=540-(r.reduce((q,b)=>q+b[1],0)-g.measureText(' ').width)/2;g.font=`600 ${z}px O`;
  for(const [s1,m,at] of r){const on=(t-l.t)/(l.e-l.t)*sum>=at-1;g.globalAlpha=on?1:.34;txt(s1,x,y0+j*76,z,{al:'left',c:on?IV:'#b9c3e0'});x+=m;g.font=`600 ${z}px O`}})})}}
window.__total=TL.total;
window.__render=t=>{g.globalAlpha=1;g.setTransform(1,0,0,1,0,0);sky(t);const i=TL.sc.findIndex(s=>t<s.e),n=i<0?TL.sc.length-1:i,s=TL.sc[n],d=s.e-s.s,u=t-s.s;
 const f=Math.min(n?ez(u/.45):1,n<TL.sc.length-1?ez((s.e-t)/.35):1);A(f,()=>{const z=1+.035*cl(u/d);g.translate(540,900);g.scale(z,z);g.translate(-540,-900);SC[s.key](cl(u/d),u,d,s)});
 const q=g.createLinearGradient(0,1120,0,1920);q.addColorStop(0,'rgba(7,11,32,0)');q.addColorStop(.35,'rgba(7,11,32,.62)');q.addColorStop(1,'rgba(7,11,32,.85)');g.fillStyle=q;g.fillRect(0,1120,W,800);
 cap(t);const e=ez(t/.4)*1,o=ez((TL.total-t)/.8);A(1-Math.min(t<.4?.35+.65*e:1,o),()=>{g.fillStyle='#050818';g.fillRect(0,0,W,H)})};
