const at=(s,i,t)=>t+s.s-s.l[i].t;
const SP=Array.from({length:700},(_,i)=>{const r=8+Math.pow(rnd(),.7)*210,a=(i%2)*3.1416+Math.log(r)*2.3+gs()*.22;return[r,a,1.2+rnd()*2.4,i%3]});
const galaxy=(x,y,k,t)=>{g.save();g.translate(x,y);g.rotate(-.35);g.scale(k,k*.62);for(const [r,a,q,c] of SP)A(.95-r/300,()=>dot(Math.cos(a+t*.12)*r,Math.sin(a+t*.12)*r,q,[IV,BL,GOLD][c]));g.restore();glowC(x,y,95*k,'rgba(255,238,200,.95)')};
const ray=(x,y,r0,r1,n,rot,col,w)=>{g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';for(let i=0;i<n;i++){const a=rot+i*6.2832/n;g.beginPath();g.moveTo(x+Math.cos(a)*r0,y+Math.sin(a)*r0);g.lineTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);g.stroke()}};
const rr=(x,y,w,h,r,f,st,lw)=>{g.beginPath();g.roundRect(x,y,w,h,r);if(f){g.fillStyle=f;g.fill()}if(st){g.strokeStyle=st;g.lineWidth=lw;g.stroke()}};
// sju dagar som sju fönster
const DAY=[
(x,y,t)=>{glowC(x,y,105,'rgba(255,240,200,.95)');dot(x,y,26,'#fff6df');ray(x,y,42,66,12,t*.3,GOLD,5)},
(x,y,t)=>{for(let k=0;k<4;k++){g.strokeStyle=k<2?IV:BL;g.lineWidth=6;g.beginPath();for(let i=-62;i<=62;i+=4)g.lineTo(x+i,y+(k<2?-48+k*22:22+k*18-36)+Math.sin(i/14+t*2+k)*6);g.stroke()}},
(x,y,t)=>{path(`M${x-70},${y+62}Q${x},${y+20} ${x+70},${y+62}Z`,'#6b4420');path(`M${x},${y+44}V${y-40}M${x},${y+10}Q${x-44},${y+2} ${x-46},${y-34}Q${x-8},${y-26} ${x},${y+10}M${x},${y-10}Q${x+44},${y-18} ${x+44},${y-56}Q${x+6},${y-46} ${x},${y-10}`,'#5fae7c','#8fd6a6',6)},
(x,y,t)=>{glowC(x-26,y-8,80,'rgba(255,200,110,.9)');dot(x-28,y-6,30,GOLD);ray(x-28,y-6,40,54,10,t*.3,GOLD,4);moon(x+48,y+18,27,BL);dot(x+30,y-54,4,IV);dot(x+62,y-40,3,IV);dot(x-60,y+58,3,IV)},
(x,y,t)=>{const b=Math.sin(t*3)*5;path(`M${x-60},${y+34}Q${x-10},${y-2} ${x+34},${y+34}L${x+62},${y+12}V${y+56}L${x+34},${y+34}Q${x-10},${y+70} ${x-60},${y+34}Z`,BL);path(`M${x-56},${y-30-b}Q${x-26},${y-60} ${x},${y-28}Q${x+26},${y-60} ${x+56},${y-30-b}`,null,IV,7)},
(x,y,t)=>{const f=(a,b,k)=>{g.fillStyle=GOLD;g.beginPath();g.ellipse(a,b,24*k,20*k,0,0,7);g.fill();for(const [q,w] of[[-27,-20],[-10,-36],[10,-36],[27,-20]])dot(a+q*k,b+w*k,9*k,GOLD)};f(x-24,y+36,.95);f(x+30,y-18,.95)},
(x,y,t)=>{for(const d of[-28,28]){glowC(x+d,y-34,60,'rgba(255,190,100,.9)');g.fillStyle=IV;g.fillRect(x+d-9,y-14,18,66);const f=Math.sin(t*6+d)*2;path(`M${x+d},${y-62}C${x+d+16+f},${y-38} ${x+d+10},${y-20} ${x+d},${y-18}C${x+d-10},${y-20} ${x+d-16+f},${y-38} ${x+d},${y-62}Z`,'#ffd98c')}g.fillStyle=GOLD;g.fillRect(x-60,y+52,120,8)}];
const WP=[[165,690],[415,690],[665,690],[915,690],[290,1010],[540,1010],[790,1010]];
const CMB=layer(q=>{for(let i=0;i<5200;i++){const x=rnd()*1000,y=rnd()*560,z=Math.sin(x/47+Math.sin(y/31)*2)+Math.sin(y/39+Math.sin(x/57)*2.2)+gs()*.55;q.globalAlpha=.34;q.fillStyle=z>.75?'#ffb347':z>0?'#e8c98a':z>-.8?'#5f8fe8':'#27408f';q.beginPath();q.arc(x,y,7+rnd()*13,0,7);q.fill()}});
const BURST=Array.from({length:260},(_,i)=>[rnd()*6.2832,60+Math.sqrt(rnd())*430,2+rnd()*5,i%4]);
const DOTS=Array.from({length:100},(_,i)=>i);
window.SC={
hook(p,t,d,s){const u=at(s,1,t),v=ez(at(s,2,t)*1.2);T1('Creation',430,190,t*1.6+.5);
 for(let i=0;i<6;i++){const x=195+(i%2)*160,y=650+Math.floor(i/2)*160;A(ez(t*2.4-i*.42+.4),()=>{glowC(x,y,100,'rgba(255,190,100,.55)');dot(x,y,56,'#2a2a49');g.strokeStyle=GOLD;g.lineWidth=5;g.beginPath();g.arc(x,y,56,0,7);g.stroke();txt(String(i+1),x,y+24,68,{f:'S',w:400,c:'gold'})})}
 A(ez(u*1.4),()=>galaxy(800,810,1.02,t));A(.75*ez(u*2)*(1-v),()=>{g.fillStyle=IV;g.fillRect(538.5,590,3,470)});
 A(v,()=>{glowC(540,820,230,'rgba(255,220,150,.75)');path('M470,800H610M470,850H610',null,IV,14);path('M590,768L640,825L590,882M490,768L440,825L490,882',null,IV,14)});
 A(ez(t*1.6),()=>txt('6 days',275,1180,70,{f:'S',w:400,c:GOLD}));A(ez(u*1.6),()=>txt('13.8 billion years',780,1180,58,{f:'S',w:400,c:BL,max:480}))},
week(p,t,d,s){T1('One week',430,170,t*1.6);const u=at(s,1,t),v=at(s,2,t),w=at(s,3,t);
 WP.forEach(([x,y],i)=>{const on=i===0?ez(u*2):i===3?ez(u*2-2.6):i<6?ez(u*1.6-i*.35-1):ez(v*2);const hi=i===6?ez(w*2):0;A(.3+.7*ez(t*2-i*.15),()=>{glowC(x,y,210,'rgba(255,190,100,.5)',on*.6+hi*.4);
  g.beginPath();g.moveTo(x-104,y+130);g.lineTo(x-104,y-46);g.quadraticCurveTo(x-104,y-140,x,y-146);g.quadraticCurveTo(x+104,y-140,x+104,y-46);g.lineTo(x+104,y+130);g.closePath();g.fillStyle=on>.5?'#1d2b5e':'#141c3e';g.fill();g.strokeStyle=hi>.3?GOLD:'rgba(227,181,91,.65)';g.lineWidth=5+hi*5;g.stroke();A(on,()=>DAY[i](x,y-8,t));txt(String(i+1),x,y+116,38,{c:on>.5?GOLD:'#7d88b0'})})})},
nosun(p,t,d,s){const u=at(s,1,t),v=at(s,2,t),b=ez(v*1.5);A(1-b,()=>{T1('No sun yet',440,150,t*1.7);
  g.save();g.translate(540,960);g.scale(1,.42);dot(0,40,350,'#0a1028');dot(0,0,350,'#3a3f63');dot(0,0,322,'#2a2f55');g.strokeStyle='#8f97c4';g.lineWidth=8;for(let i=0;i<24;i++){const a=i*.2618;g.beginPath();g.moveTo(Math.cos(a)*(i%2?285:262),Math.sin(a)*(i%2?285:262));g.lineTo(Math.cos(a)*312,Math.sin(a)*312);g.stroke()}g.restore();
  path('M500,960L540,690L590,972Z','#8f97c4');path('M540,690L590,972L612,960Z','#4b5180');
  A(ez(t*1.5-1.2)*(.75+.25*Math.sin(t*2.4)),()=>txt('?',540,660,150,{f:'S',w:400,c:IV}));A(ez(u*1.6),()=>txt('Augustine, c. 400',540,1200,56,{c:BL}))});
 A(b,()=>{T1('All at once',440,160,v*1.5);const k=1-Math.pow(1-cl(v/2.2),3);glowC(540,840,440,'rgba(255,215,140,.75)',1-k*.45);for(const [a,r,z,c] of BURST){const X=540+Math.cos(a+k*.4)*r*k,Y=850+Math.sin(a+k*.4)*r*k*.8;dot(X,Y,z,[IV,GOLD,BL,'#8fd6a6'][c])}ray(540,850,60*k,120+160*k,16,.1,'rgba(255,235,190,.5)',5);dot(540,850,40,'#fff6df')})},
ages(p,t,d,s){const u=at(s,1,t),v=at(s,2,t),b=ez(v*1.5);dunes(t,-190);A(1-b,()=>{const a=Math.PI*(1+cl(t/7)),X=540+Math.cos(a)*400,Y=1130+Math.sin(a)*400;A(.4,()=>{g.strokeStyle=GOLD;g.lineWidth=3;g.setLineDash([4,16]);g.beginPath();g.arc(540,1130,400,Math.PI,2*Math.PI);g.stroke();g.setLineDash([])});glowC(X,Y,170,'rgba(255,200,110,.95)');dot(X,Y,44,'#ffe9b0');
  T1('1 day',430,170,t*1.8);const n=Math.round(mix(1,1000,ez((u-1.6)/2)));A(ez(u*2),()=>{txt('=',540,900,90,{c:IV});txt(n.toLocaleString('en-US')+(n>1?' years':' year'),540,1040,120,{f:'S',w:400,c:BL})})});
 A(b,()=>{T1('Six ages',430,170,v*1.6);for(let i=0;i<6;i++){const k=ez(v*1.4-i*.3),y=590+i*98,W2=[620,820,700,900,760,860][i]*k,q=g.createLinearGradient(90,0,90+W2,0);q.addColorStop(0,['#8a5421','#a56d30','#b98a4a','#3f5fa8','#5f86d0','#7fa8e6'][i]);q.addColorStop(1,'rgba(245,238,220,.12)');rr(90,y,W2,74,37,q);A(k,()=>txt(String(i+1),134,y+53,46,{c:IV}))}})},
poll(p,t,d,s){const u=at(s,1,t),v=at(s,2,t);T1('37%',450,210,v*2);A(1-ez(v*2),()=>T1('6 ordinary days',430,110,t*1.7));
 for(const i of DOTS){const x=252+(i%10)*64,y=570+Math.floor(i/10)*58,on=i<37?ez(v*1.6-i*.03):0;A(ez(t*2-i*.012),()=>{if(on>.1)glowC(x,y,40,'rgba(255,190,100,.6)',on);dot(x,y,20,'#34406f');if(on>0){A(on,()=>dot(x,y,20,GOLD))}})}
 A(ez(u*1.5),()=>txt('of Americans · Gallup, 2024',540,1205,48,{c:BL}))},
glow(p,t,d,s){const u=at(s,1,t),v=at(s,2,t);A(1-ez(v*2),()=>T1('The oldest light',430,120,t*1.6));T1('13+ billion years',430,112,v*2-.6);
 g.save();g.beginPath();g.ellipse(540,780,440*ez(u*.9+.35),225*ez(u*.9+.35),0,0,7);g.clip();g.fillStyle='#5c6fae';g.fillRect(60,540,980,500);g.drawImage(CMB,40+Math.sin(t*.2)*14,500);g.restore();g.strokeStyle=IV;g.lineWidth=5;g.beginPath();g.ellipse(540,780,440*ez(u*.9+.35),225*ez(u*.9+.35),0,0,7);g.stroke();
 for(let i=0;i<5;i++){const k=((t*.32+i/5)%1);A(ez(u)*Math.sin(k*3.14)*.8,()=>{g.strokeStyle=GOLD;g.lineWidth=5;g.beginPath();const y=mix(1010,1130,k);g.arc(540,y-120,120+k*20,1.1,2.04);g.stroke()})}
 path('M455,1105Q540,1210 625,1105Z','#c9d6f0');path('M540,1158L496,1262H584Z','#7d88b0');path('M540,1130V1075',null,'#c9d6f0',7);dot(540,1072,11,GOLD)},
priest(p,t,d,s){const u=at(s,1,t),v=at(s,2,t),w=at(s,3,t),b=ez(v*1.5);A(1-b,()=>{T1('A beginning',430,150,t*1.7);rr(120,560,840,620,14,'#17332f','#8a5421',22);const k=cl((t-.5)/4.5);g.strokeStyle='#e8efe6';g.lineWidth=6;for(const q of[-1,1]){g.beginPath();for(let i=0;i<=60*k;i++){const x=i/60;g.lineTo(210+x*640,860+q*(14+Math.pow(x,.62)*205))}g.stroke()}
  for(let j=1;j<=4;j++){const x=j/4.2;A(ez(k*6-j*1.2),()=>{g.strokeStyle='#e8efe6';g.lineWidth=3;g.beginPath();g.ellipse(210+x*640,860,26+j*8,14+Math.pow(x,.62)*205,0,0,7);g.stroke();for(let m=0;m<6;m++)dot(210+x*640+Math.cos(m*1.05+j)*(16+j*5),860+Math.sin(m*1.05+j)*Math.pow(x,.62)*150,4+j,'#ffd98c')})}
  glowC(210,860,70,'rgba(255,235,190,.9)');dot(210,860,13,'#fff6df');A(ez(u*1.8),()=>txt('Georges Lemaître',540,1262,58,{f:'S',w:400,c:IV}))});
 A(b,()=>{T1('Two separate things',430,96,v*1.6);const k=ez(w*.9),x=mix(150,235,k);glowC(540-x,850,280,'rgba(127,168,230,.45)');glowC(540+x,850,280,'rgba(227,181,91,.4)');for(const [q,c,l] of[[-1,BL,'Physics'],[1,GOLD,'Faith']]){g.strokeStyle=c;g.lineWidth=8;g.beginPath();g.arc(540+q*x,850,205,0,7);g.stroke();txt(l,540+q*x,1140,64,{f:'S',w:400,c})}
  orbit2(540-x,850,130,t);cross(540+x,850,95,IV)})},
two(p,t,d,s){const u=at(s,1,t),b=ez(u*1.5),h=Math.abs(Math.sin(t*2.6))*(1-b),x=mix(105+h*110,235,b);for(const [q,c,l] of[[-1,BL,'How?'],[1,GOLD,'Why?']]){glowC(540+q*x,850,300,q<0?'rgba(127,168,230,.55)':'rgba(227,181,91,.5)');A(.92,()=>dot(540+q*x,850,185,q<0?'#24407c':'#6b4a1c'));g.strokeStyle=c;g.lineWidth=8;g.beginPath();g.arc(540+q*x,850,185,0,7);g.stroke();A(b,()=>txt(l,540+q*x,880,98,{f:'S',w:400,c:IV}))}
 A((1-b)*ez(1-h*3),()=>ray(540,850,40,130,10,t,IV,7));A(1-b,()=>T1('Rivals?',450,170,t*2));T1('Two questions?',450,130,u*2)},
end(p,t){dunes(t,60);glowC(540,820,620,'rgba(255,190,100,.36)');for(let i=0;i<7;i++){const a=-Math.PI/2+(i-3)*.4;A(ez(t*2-i*.2),()=>{const X=540+Math.cos(a)*420,Y=900+Math.sin(a)*420;glowC(X,Y,60,'rgba(255,220,150,.8)');dot(X,Y,i===3?20:13,i===3?GOLD:IV)})}
 T1('Albert',720,170,t*1.3);T1('& Abraham',880,150,t*1.3-.4);A(ez(t*1.2-1),()=>{david(400,1020,38);cross(540,1020,38);moon(680,1020,38)});A(ez(t-1.5),()=>txt('Follow for the next question',540,1200,50,{c:IV}))}
};
function orbit2(x,y,r,t){for(let i=0;i<3;i++){g.save();g.translate(x,y);g.rotate(i*1.047);g.strokeStyle=IV;g.lineWidth=5;g.beginPath();g.ellipse(0,0,r,r*.36,0,0,7);g.stroke();dot(Math.cos(t*2+i*2)*r,Math.sin(t*2+i*2)*r*.36,10,GOLD);g.restore()}dot(x,y,20,IV)}
