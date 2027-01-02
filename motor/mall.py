"""Omslagsmall för Albert & Abraham. Ny bild: lägg till en rad i AVSNITT och kör
     python mall.py            alla        python mall.py abraham   bara en
Titel: högst ca 14 tecken per rad, dela med |. Underrad: högst ca 26 tecken.
Allt viktigt ligger i den säkra zonen y 270-1536, utanför appens knappar och text."""
import base64,random,math,asyncio,glob,html,sys
b=lambda p:base64.b64encode(open(glob.glob(p)[0],'rb').read()).decode()
GOLD,IVORY,BLUE='#E3B55B','#F5EEDC','#7fa8e6'
def stars():
    o=''
    for _ in range(620):
        x,y=random.uniform(0,1080),random.uniform(0,1330)
        o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.choice([.7,.9,1.1,1.5,2])}" fill="#f5eedc" opacity="{random.uniform(.12,.75)*(1-y/2200):.2f}"/>'
    for _ in range(900):
        t=random.uniform(-.1,1.1);x=1080*t+random.gauss(0,75);y=1250-900*t+random.gauss(0,95)
        if y<1300:o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.choice([.6,.8,1])}" fill="#dfe6ff" opacity="{random.uniform(.08,.4):.2f}"/>'
    return o
DEFS=f'''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b20"/><stop offset=".45" stop-color="#0B1330"/><stop offset=".78" stop-color="#1b2a55"/><stop offset="1" stop-color="#3a3a58"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6dc9c"/><stop offset=".55" stop-color="#E3B55B"/><stop offset="1" stop-color="#c8923a"/></linearGradient>
<linearGradient id="d1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2546"/><stop offset="1" stop-color="#0d1430"/></linearGradient>
<linearGradient id="d2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#252a48"/><stop offset="1" stop-color="#0c122b"/></linearGradient>
<linearGradient id="d3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2b42"/><stop offset=".5" stop-color="#171a34"/><stop offset="1" stop-color="#080c20"/></linearGradient>
<radialGradient id="pool" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".75"/><stop offset=".45" stop-color="#d9923c" stop-opacity=".28"/><stop offset="1" stop-color="#d9923c" stop-opacity="0"/></radialGradient>
<linearGradient id="tl" x1=".2" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#b9782d"/><stop offset=".6" stop-color="#eab259"/><stop offset="1" stop-color="#ffd98c"/></linearGradient>
<linearGradient id="tr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8a5421"/><stop offset="1" stop-color="#c0823a"/></linearGradient>
<linearGradient id="door" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd98c"/><stop offset="1" stop-color="#fffaf0"/></linearGradient>
{''.join(f'<linearGradient id="r{i}" gradientUnits="userSpaceOnUse" x1="540" y1="1500" x2="{x}" y2="1900"><stop offset="0" stop-color="#fff3d0" stop-opacity=".95"/><stop offset=".3" stop-color="{c}" stop-opacity=".95"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>' for i,(x,c) in enumerate([(120,'#E3B55B'),(540,'#F5EEDC'),(960,'#7fa8e6')]))}
<filter id="b8" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter><filter id="b60" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="60"/></filter><filter id="b120" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="95"/></filter>
<filter id="ts" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="16" flood-color="#04071a" flood-opacity=".9"/></filter>
<filter id="gr"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 -.2"/></filter></defs>'''
DUNES='''<ellipse cx="540" cy="1420" rx="560" ry="130" fill="#b98a5a" opacity=".28" filter="url(#b60)"/>
<path d="M0,1420C160,1390 300,1290 420,1262C520,1300 700,1410 1080,1392V2200H0Z" fill="url(#d1)"/><path d="M420,1262C450,1330 380,1390 250,1430C500,1420 640,1410 760,1398C640,1370 520,1310 420,1262Z" fill="#0a102a" opacity=".7"/>
<path d="M0,1500C220,1450 400,1420 620,1450S920,1420 1080,1380V2200H0Z" fill="url(#d2)"/>
<path d="M0,1600C260,1520 520,1500 760,1530S1000,1560 1080,1590V2200H0Z" fill="url(#d3)"/>
'''
TENT='''<circle cx="540" cy="1360" r="250" fill="#ffb95a" opacity=".5" filter="url(#b120)"/>
<ellipse cx="540" cy="1560" rx="520" ry="150" fill="url(#pool)"/>
<g filter="url(#b8)" opacity=".75"><path d="M470,1530C430,1650 250,1790 0,1900V1960H190C380,1840 490,1680 512,1530Z" fill="url(#r0)"/><path d="M522,1530H558L618,1930H462Z" fill="url(#r1)"/><path d="M610,1530C650,1650 830,1790 1080,1900V1960H890C700,1840 590,1680 568,1530Z" fill="url(#r2)"/></g>
<g><path d="M476,1530C440,1650 270,1790 -70,1960L110,1960C330,1820 480,1670 508,1530Z" fill="url(#r0)" opacity=".8"/><path d="M526,1530H554L596,1920H484Z" fill="url(#r1)" opacity=".8"/><path d="M604,1530C640,1650 810,1790 1150,1960L970,1960C750,1820 600,1670 572,1530Z" fill="url(#r2)" opacity=".8"/></g>
<path d="M540,1150L300,1545H620Z" fill="url(#tl)"/><path d="M540,1150L780,1535L620,1545Z" fill="url(#tr)"/>
<path d="M540,1150C500,1290 440,1440 392,1545M540,1150L620,1545" stroke="#7a4a1c" stroke-width="3" fill="none" opacity=".55"/>
<path d="M540,1255C520,1370 490,1470 462,1545H592C582,1450 562,1350 540,1255Z" fill="url(#door)"/><path d="M540,1255C520,1370 490,1470 462,1545L440,1545C478,1450 512,1350 540,1255Z" fill="#8a5421" opacity=".8"/>
<path d="M300,1545L232,1572M780,1535L852,1560M540,1150L526,1122M540,1150L554,1122" stroke="#b98a4a" stroke-width="4" stroke-linecap="round"/>
'''

def glow(x,y,r,c='#ffb95a',o=.5):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}" filter="url(#b120)"/>'
def lamp(x,y,w,h,r=4):return f'<rect x="{x-10}" y="{y-10}" width="{w+20}" height="{h+20}" rx="12" fill="#ffb95a" opacity=".7" filter="url(#b8)"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#door)"/>'
def desert(m):return f'<g transform="translate(0,-145)">{DUNES}{m}</g>'
def ark():
    sea=''.join(f'<path d="M0,{1385+k*62}C180,{1360+k*62} 330,{1408+k*62} 540,{1385+k*62}S900,{1362+k*62} 1080,{1388+k*62}V1920H0Z" fill="{c}"/>' for k,c in enumerate(['#1d2b58','#17234a','#111b3d','#0c1430','#080e24']))
    refl=''.join(f'<ellipse cx="{540+random.gauss(0,60+k*9):.0f}" cy="{1425+k*17}" rx="{random.uniform(40,130):.0f}" ry="4" fill="#ffd98c" opacity="{.75-k*.045:.2f}"/>' for k in range(16))
    return glow(540,1230,260)+'<path d="M330,1190H750V1300H330Z" fill="#6b4420"/><path d="M330,1190H540V1300H330Z" fill="#a56d30"/><path d="M296,1200L540,1070L784,1200Z" fill="url(#tl)"/><path d="M540,1070L784,1200H600Z" fill="#8a5421"/>'+''.join(lamp(x,1222,40,50) for x in (380,466,574,660))+'<path d="M170,1285C330,1312 750,1312 910,1285C890,1390 830,1450 720,1450H360C250,1450 190,1390 170,1285Z" fill="url(#hull)"/><path d="M182,1330C360,1354 720,1354 898,1330M204,1378C380,1398 700,1398 876,1378" stroke="#4d2f14" stroke-width="5" fill="none" opacity=".8"/>'+sea.replace('M0,1385','M0,1405',1)+refl
def city():
    wall=''.join(f'<rect x="{x}" y="1372" width="42" height="34" fill="#5b4a48"/>' for x in range(60,1020,72))
    return DUNES_SHIFT+glow(540,1210,330,'#ffb95a',.55)+'<path d="M0,1480C200,1400 380,1370 540,1370S900,1400 1080,1470V1920H0Z" fill="#141a36"/>'+'<g fill="#3a3550"><rect x="205" y="1210" width="150" height="200"/><rect x="372" y="1270" width="80" height="140"/><rect x="765" y="1240" width="90" height="170"/></g><path d="M205,1210C215,1130 250,1105 280,1100C310,1105 345,1130 355,1210Z" fill="#7d8bb0"/><path d="M280,1100V1050M260,1070H300" stroke="#F5EEDC" stroke-width="6"/><rect x="455" y="1240" width="250" height="170" fill="#33456f"/><path d="M455,1240H705" stroke="#E3B55B" stroke-width="8"/><path d="M476,1236C470,1130 520,1080 580,1064C640,1080 690,1130 684,1236Z" fill="url(#tl)"/><path d="M580,1064C640,1080 690,1130 684,1236H610C625,1150 610,1090 580,1064Z" fill="#a66a2a" opacity=".75"/><path d="M580,1064V1034" stroke="#E3B55B" stroke-width="6"/><path d="M590,1002a18,18 0 1 0 0,30a14,14 0 1 1 0,-30Z" fill="#E3B55B"/><rect x="884" y="1120" width="46" height="290" fill="#6d5a50"/><path d="M876,1120L907,1050L938,1120Z" fill="#7fa8e6"/>'+''.join(lamp(x,y,w,h,14) for x,y,w,h in [(258,1262,44,70),(484,1290,34,60),(563,1284,34,76),(642,1290,34,60),(398,1310,24,36),(796,1290,26,42),(899,1160,16,34)])+wall+'<rect x="60" y="1400" width="978" height="120" fill="#4a3e42"/><path d="M60,1430H1038M60,1460H1038M60,1490H1038" stroke="#2b2636" stroke-width="4"/>'+''.join(f'<path d="M{x},{1400+k*30}v30" stroke="#2b2636" stroke-width="4"/>' for k in range(4) for x in range(100+(k%2)*36,1030,72))+'<path d="M0,1510C300,1480 760,1490 1080,1515V1920H0Z" fill="#090e24"/>'
def die(x,y,z,top,left,right):
    """Tärning i isometri: z är kantlängden."""
    a,h=z*.866,z*.5
    def face(o,u,v,n):
        spots={1:[(.5,.5)],2:[(.28,.28),(.72,.72)],3:[(.25,.25),(.5,.5),(.75,.75)],5:[(.25,.25),(.75,.25),(.5,.5),(.25,.75),(.75,.75)],6:[(.28,.22),(.28,.5),(.28,.78),(.72,.22),(.72,.5),(.72,.78)]}[n]
        return ''.join(f'<circle cx="0" cy="0" r="{z*.085:.1f}" fill="#0B1330" transform="matrix({u[0]/z:.3f},{u[1]/z:.3f},{v[0]/z:.3f},{v[1]/z:.3f},{o[0]+u[0]*p+v[0]*q:.1f},{o[1]+u[1]*p+v[1]*q:.1f})"/>' for p,q in spots)
    J='stroke-width="14" stroke-linejoin="round"'
    return f'<g transform="translate({x},{y})"><path d="M0,{-z}L{a},{-h}L0,0L{-a},{-h}Z" fill="#fff6df" stroke="#fff6df" {J}/><path d="M{-a},{-h}L0,0V{z}L{-a},{h}Z" fill="#E3B55B" stroke="#E3B55B" {J}/><path d="M{a},{-h}L0,0V{z}L{a},{h}Z" fill="#9c6a2c" stroke="#9c6a2c" {J}/>'+face((0,-z),(a,h),(-a,h),top)+face((-a,-h),(a,h),(0,z),left)+face((0,0),(a,-h),(0,z),right)+'</g>'
def dice():
    grid=''.join(f'<path d="M{540+(x-540)*3.4:.0f},1920L{x},1330" stroke="{BLUE}" stroke-width="2" opacity=".28"/>' for x in range(90,1000,75))+''.join(f'<path d="M0,{1330+k*k*9}Q540,{1370+k*k*11} 1080,{1330+k*k*9}" stroke="{BLUE}" stroke-width="2" fill="none" opacity="{.12+k*.03:.2f}"/>' for k in range(9))
    dust=''.join(f'<circle cx="{540+random.gauss(0,230):.0f}" cy="{1210+random.gauss(0,130):.0f}" r="{random.choice([2,3,4])}" fill="{random.choice([BLUE,IVORY,GOLD])}" opacity="{random.uniform(.25,.9):.2f}"/>' for _ in range(170))
    return grid+glow(540,1230,320,'#4f7fe0',.55)+'<ellipse cx="540" cy="1420" rx="400" ry="60" fill="#050818" opacity=".7" filter="url(#b60)"/>'+dust+f'<ellipse cx="540" cy="1235" rx="450" ry="120" fill="none" stroke="{GOLD}" stroke-width="3" opacity=".55" transform="rotate(-14 540 1235)"/><circle cx="968" cy="1105" r="13" fill="{IVORY}"/>'+die(395,1240,150,5,3,1)+die(705,1285,125,2,6,3)
DUNES_SHIFT=f'<g transform="translate(0,-145)">{DUNES}</g>'
DEFS=DEFS.replace('</defs>','<linearGradient id="hull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c0823a"/><stop offset="1" stop-color="#5a3617"/></linearGradient></defs>')

C=lambda x,y,r,f,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {e}/>'
P=lambda d,f='none',e='':f'<path d="{d}" fill="{f}" {e}/>'
R=lambda x,y,w,h,f,r=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {e}/>'
L=lambda d,c,w,e='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def david(x,y,r,c=GOLD):
    t=lambda q:'M'+'L'.join(f'{x+r*math.sin(q+a*2.0944):.1f},{y-r*math.cos(q+a*2.0944):.1f}' for a in range(3))+'Z'
    return L(t(0),c,r*.17)+L(t(math.pi),c,r*.17)
def cross(x,y,r,c=IVORY):return R(x-r*.13,y-r,r*.26,r*2,c,r*.05)+R(x-r*.62,y-r*.5,r*1.24,r*.26,c,r*.05)
def moon(x,y,r,c=BLUE):
    x-=r*.12;return P(f'M{x+r*.42},{y-r*.9}A{r},{r} 0 1 0 {x+r*.42},{y+r*.9}A{r*.8},{r*.8} 0 1 1 {x+r*.42},{y-r*.9}Z',c)
def spark(x,y,r,c=IVORY,n=4,k=.2):return P('M'+'L'.join(f'{x+math.sin(a*math.pi/n)*(r if a%2==0 else r*k):.1f},{y-math.cos(a*math.pi/n)*(r if a%2==0 else r*k):.1f}' for a in range(2*n))+'Z',c)
SYM=[('Judaism',david,GOLD),('Christianity',cross,IVORY),('Islam',moon,BLUE),('Mandaeism',lambda x,y,r,c:P(f'M{x},{y-r}C{x+r*.7},{y-r*.1} {x+r*.75},{y+r*.95} {x},{y+r}C{x-r*.75},{y+r*.95} {x-r*.7},{y-r*.1} {x},{y-r}Z',c),'#9cc8ff')]
def faiths(y,which):
    from PIL import ImageFont
    f=ImageFont.truetype('o.ttf',42);it=[SYM[w] for w in which];ws=[74+f.getlength(n) for n,_,_ in it];x=540-(sum(ws)+56*(len(it)-1))/2;o=''
    for (n,fn,c),w in zip(it,ws):o+=fn(x+27,y,27,c)+f'<text x="{x+68:.0f}" y="{y+14}" font-family="O" font-size="42" fill="{c}" filter="url(#ts)">{n}</text>';x+=w+56
    return o
def pool(y=1420,c='#ffcf7a'):return f'<ellipse cx="540" cy="{y}" rx="470" ry="95" fill="url(#pool)"/>'
def flat(m,g=1):return DUNES_SHIFT+(glow(540,1220,280)+pool() if g else '')+m
def space(m,c='#4f7fe0'):
    return ''.join(L(f'M{540+(x-540)*3.4:.0f},1920L{x},1330',BLUE,2,'opacity=".28"') for x in range(90,1000,75))+''.join(L(f'M0,{1330+q*q*9}Q540,{1370+q*q*11} 1080,{1330+q*q*9}',BLUE,2,f'opacity="{.12+q*.03:.2f}"') for q in range(9))+glow(540,1230,320,c,.55)+m
def card(x,y,a,z,m):return f'<g transform="translate({x},{y}) rotate({a}) scale({z})">'+R(-108,-138,216,276,'#04071a',14,'opacity=".6" filter="url(#b8)"')+R(-105,-135,210,270,'url(#gold)',12)+R(-92,-122,184,244,'url(#d1)',6)+m+'</g>'
def album():return flat(card(275,1260,-9,1.15,david(0,0,60))+card(805,1260,9,1.15,moon(0,0,62))+card(540,1225,0,1.3,cross(0,0,66)))
def garden():
    fr=[(395,1150),(470,1085),(560,1055),(655,1100),(705,1180),(610,1175),(500,1185),(425,1235),(660,1245)]
    return flat(P('M500,1480C520,1400 515,1330 470,1270L520,1290L540,1230L565,1290L620,1262C575,1330 565,1400 590,1480Z','url(#hull)')+''.join(C(x,y,r,c) for x,y,r,c in [(420,1190,115,'#14244a'),(660,1190,118,'#101d40'),(540,1110,135,'#1a2d58'),(500,1215,95,'#1a2d58'),(610,1220,90,'#14244a')])+''.join(C(x,y,34,'#ffb95a','opacity=".55" filter="url(#b8)"')+C(x,y,20,'url(#tl)') for x,y in fr)+L('M470,1475C640,1470 640,1400 545,1392C450,1384 455,1320 560,1318C610,1316 632,1300 640,1276',BLUE,24)+C(642,1272,20,BLUE)+C(648,1266,4,'#0B1330'))
def moses():
    w=lambda d,c:P(d,c)
    left=w('M0,1040C160,1050 330,1090 400,1180C450,1260 420,1400 330,1560L0,1700Z','#1c3568')+w('M0,1120C150,1130 280,1170 340,1240C385,1310 360,1420 280,1560L0,1690Z','#244a8c')+w('M0,1230C110,1240 220,1270 265,1330C300,1390 270,1480 210,1570L0,1680Z','#17305f')+L('M0,1040C160,1050 330,1090 400,1180C450,1260 420,1400 330,1560','#a9c6f5',7)+''.join(L(f'M0,{1090+q*48}C140,{1100+q*48} 260,{1130+q*46} {330-q*16},{1200+q*44}','#7fa8e6',3,'opacity=".45"') for q in range(7))
    return glow(540,1230,260)+P('M0,1480H1080V1920H0Z','#0c1430')+P('M500,1290H580L820,1920H260Z','url(#path)')+left+f'<g transform="translate(1080,0) scale(-1,1)">{left}</g>'+C(540,1275,70,'#fff3d0','filter="url(#b8)"')
def crown(x,y,z):return f'<g transform="translate({x},{y}) scale({z})">'+P('M-170,-110L-85,0L0,-190L85,0L170,-110L140,120H-140Z','url(#tl)')+P('M0,-190L85,0L170,-110L140,120H0Z','#8a5421','opacity=".55"')+R(-148,110,296,44,'url(#gold)',8)+''.join(C(q,132,11,c) for q,c in [(-90,BLUE),(0,IVORY),(90,BLUE)])+C(-170,-118,15,IVORY)+C(0,-200,18,IVORY)+C(170,-118,15,IVORY)+'</g>'
def kings():return flat(crown(350,1290,1.1)+crown(745,1330,.88))
def recap():return flat(''.join(card(x,y,0,.82,f'<text x="0" y="46" text-anchor="middle" font-family="S" font-size="140" fill="url(#gold)">{n}</text>') for n,(x,y) in enumerate([(320,1110),(540,1110),(760,1110),(320,1360),(540,1360),(760,1360)],1)))
def manger():return flat(P('M540,1080L720,1400H360Z','#fff3d0','opacity=".22" filter="url(#b8)"')+glow(540,1075,80,'#ffe9b0',.8)+spark(540,1075,110,IVORY,8,.18)+L('M380,1360L690,1500M700,1360L390,1500','#6b4420',26)+P('M320,1330H760L700,1440H380Z','url(#hull)')+P('M390,1330C430,1262 650,1262 690,1330Z','#fff3d0')+''.join(L(f'M{x},1335l{random.randint(-30,30)},-52',GOLD,7) for x in range(335,760,28)),0)
def cave():return glow(560,1330,200)+P('M0,1480L220,1260L370,1350L590,1000L800,1300L900,1230L1080,1400V1920H0Z','#1a2347')+P('M590,1000L800,1300L720,1480L540,1220Z','#27315c')+C(560,1420,170,'#ffb95a','opacity=".6" filter="url(#b8)"')+P('M440,1500Q440,1290 555,1290Q675,1290 675,1500Z','url(#door)')+P('M0,1495C300,1470 760,1470 1080,1500V1920H0Z','#0a1028')+pool(1510)+moon(250,1080,58)
def hour():return flat(P('M420,1070H660C660,1190 580,1220 560,1250C580,1280 660,1310 660,1430H420C420,1310 500,1280 520,1250C500,1220 420,1190 420,1070Z','#7fa8e6','opacity=".2"')+P('M446,1140H634C620,1200 565,1220 540,1246C515,1220 460,1200 446,1140Z','url(#tl)')+L('M540,1246V1370',GOLD,7)+P('M430,1430C440,1370 500,1345 540,1340C580,1345 640,1370 650,1430Z','url(#tl)')+L('M420,1070C420,1190 500,1220 520,1250C500,1280 420,1310 420,1430M660,1070C660,1190 580,1220 560,1250C580,1280 660,1310 660,1430',IVORY,8)+R(385,1040,310,34,'url(#gold)',10)+R(385,1428,310,34,'url(#gold)',10))
def arches():return flat(''.join(C(x,1340,110,'#ffb95a','opacity=".45" filter="url(#b8)"')+P(f'M{x-105},1480V1180Q{x-105},1050 {x},1040Q{x+105},1050 {x+105},1180V1480Z','#2a3560')+P(f'M{x-80},1480V1190Q{x-80},1078 {x},1068Q{x+80},1078 {x+80},1190V1480Z','url(#door)')+fn(x,1200,44,c) for x,fn,c in [(290,david,'#9c6a2c'),(540,cross,'#5a3617'),(790,moon,'#2f56a0')]))
def plate():return flat(f'<ellipse cx="540" cy="1310" rx="290" ry="150" fill="#0a1028" opacity=".6" filter="url(#b8)"/><ellipse cx="540" cy="1280" rx="290" ry="150" fill="url(#gold)"/><ellipse cx="540" cy="1272" rx="272" ry="138" fill="{IVORY}"/><ellipse cx="540" cy="1280" rx="190" ry="92" fill="#d9cfb8"/><ellipse cx="540" cy="1284" rx="182" ry="86" fill="#efe6d0"/>'+L('M150,1150V1215Q150,1255 178,1255Q206,1255 206,1215V1150M178,1150V1420',GOLD,11)+P('M905,1150Q950,1210 925,1300H898V1150Z',GOLD)+L('M903,1150V1420',GOLD,11))
def wings():
    w=''.join(P(f'M50,{-40+q*48}C{170-q*8},{-190+q*50} {300-q*30},{-210+q*66} {390-q*52},{-170+q*84}C{310-q*34},{0+q*44} 190,{20+q*40} 50,{30+q*44}Z',c) for q,c in enumerate(['#fff6df','#e6d9bb','#c7b68f','#9d8a63']))
    return flat(f'<g transform="translate(540,1230)">{w}<g transform="scale(-1,1)">{w}</g></g>'+C(540,1290,120,'#ff8a3a','opacity=".6" filter="url(#b8)"')+P('M540,1050C680,1220 640,1330 625,1380Q600,1450 540,1455Q470,1450 455,1370Q450,1290 500,1220Q506,1290 530,1290Q520,1150 540,1050Z','url(#fire)')+P('M543,1240C610,1330 590,1390 580,1410Q562,1436 540,1436Q500,1430 500,1375Q508,1335 530,1310Q538,1345 552,1340Q544,1290 543,1240Z','#fff3d0'))
def lamps4():return flat(''.join(C(x,y-95,60,'#ffb95a','opacity=".7" filter="url(#b8)"')+P(f'M{x},{y-160}C{x+42},{y-100} {x+28},{y-60} {x},{y-56}C{x-28},{y-60} {x-42},{y-100} {x},{y-160}Z','url(#door)')+P(f'M{x-80},{y-40}Q{x-60},{y+42} {x},{y+42}Q{x+60},{y+42} {x+80},{y-40}Q{x},{y-66} {x-80},{y-40}Z','url(#hull)')+P(f'M{x-34},{y+36}H{x+34}L{x+50},{y+64}H{x-50}Z','#6b4420') for x,y in [(210,1330),(430,1390),(650,1390),(870,1330)]))
def food():return flat(P('M600,1060H810C815,1190 775,1250 715,1262V1400C770,1406 795,1420 800,1440H610C615,1420 640,1406 695,1400V1262C635,1250 595,1190 600,1060Z','url(#tl)')+P('M612,1100H798C795,1185 765,1232 705,1240C645,1232 615,1185 612,1100Z','#6e2436')+'<ellipse cx="370" cy="1370" rx="225" ry="92" fill="url(#hull)"/><ellipse cx="362" cy="1345" rx="205" ry="80" fill="url(#tl)"/>'+''.join(L(f'M{x},1290q30,45 10,100','#8a5421',10) for x in (270,350,430)))
def roads():
    r=''.join(P(d,f'url(#q{n})') for n,d in enumerate(['M505,1270L525,1270C500,1420 330,1620 90,1920H-160C260,1610 460,1420 505,1270Z','M530,1270H550L640,1920H440Z','M555,1270L575,1270C620,1420 820,1610 1240,1920H990C750,1620 580,1420 555,1270Z']))
    return DUNES_SHIFT+glow(540,1200,300)+C(540,1200,115,'#fff3d0','filter="url(#b8)"')+P('M0,1275C300,1258 780,1258 1080,1275V1920H0Z','#0f1735')+r
def fir(x,y,z):return f'<g transform="translate({x},{y}) scale({z})">'+R(-12,-20,24,50,'#2b1c14')+P('M0,-190L130,0H-130ZM0,-290L105,-110H-105ZM0,-380L75,-215H-75Z','#132a3c')+P('M0,-380L38,-296L14,-312L0,-290L-14,-312L-38,-296ZM-105,-110L-60,-187L-30,-150L-50,-128ZM-130,0L-80,-73L-40,-30L-70,-14Z','#dfe8fa')+'</g>'
def xmas():return P('M0,1400C300,1350 700,1350 1080,1395V1920H0Z','#2a3a68')+glow(540,1290,260)+fir(120,1450,1.0)+fir(270,1420,.7)+fir(955,1450,1.1)+fir(820,1415,.65)+R(650,1070,62,130,'#4d2f14')+P('M540,1070L770,1250V1450H310V1250Z','url(#wood)')+''.join(L(f'M{x},1260V1445','#4a1f18',4,'opacity=".7"') for x in range(342,760,34))+R(500,1320,80,130,'#1d3a3a',4)+''.join(lamp(x,1290,88,88)+L(f'M{x+44},1290V1378M{x},1334H{x+88}','#6b3a26',6) for x in (365,627))+L('M285,1262L540,1062L795,1262',IVORY,26)+P('M0,1450C300,1420 780,1425 1080,1455V1920H0Z','#c9d6f0')+P('M0,1520C400,1470 700,1530 1080,1490V1920H0Z','#8ea4d0')+f'<ellipse cx="540" cy="1462" rx="330" ry="34" fill="#ffd98c" opacity=".55" filter="url(#b8)"/>'+''.join(C(random.randint(0,1080),random.randint(950,1700),random.choice([2,3,4,5]),IVORY,'opacity=".8"') for _ in range(110))
def eyeg(x,y,z):return f'<g transform="translate({x},{y}) scale({z})">'+L('M-300,-130Q-20,-262 310,-104','url(#gold)',36)+P('M-300,0Q-20,-170 300,10Q0,136 -300,0Z',IVORY)+C(0,-10,80,'#0B1330')+C(0,-10,80,'none',f'stroke="{BLUE}" stroke-width="10"')+C(24,-34,18,IVORY)+L('M-300,0Q-20,-170 300,10Q0,136 -300,0Z',GOLD,24)+L('M-55,92V262',GOLD,32)+L('M55,92Q74,236 212,272Q304,280 296,198Q278,146 228,176',GOLD,27)+'</g>'
def horus():return flat(eyeg(540,1210,1.02))
def pyramid():return DUNES_SHIFT+C(800,1080,60,IVORY)+glow(800,1080,110,'#cfdcff',.5)+glow(480,1250,240)+P('M80,1440L470,1010L600,1440Z','url(#tl)')+P('M470,1010L880,1440H600Z','#6b4420')+P('M700,1440L880,1240L960,1440Z','url(#hull)')+P('M880,1240L1060,1440H960Z','#4d2f14')+''.join(L(f'M{470-(y-1010)*.905:.0f},{y}L{470+(y-1010)*.302:.0f},{y}','#8a5421',2,'opacity=".6"') for y in range(1060,1440,42))+eyeg(400,1335,.33)+P('M0,1435C300,1420 780,1425 1080,1440V1920H0Z','#141a36')+pool(1450)
def tr(x,y,c,z):
    d=[('M0,0C6,-90 -4,-150 0,-215',40),('M0,-205C-20,-270 -70,-300 -120,-370M0,-205C20,-270 70,-300 120,-370M0,-200V-400',26),('M-120,-370C-170,-390 -210,-400 -245,-430M-120,-370C-120,-430 -130,-460 -150,-500M120,-370C170,-390 210,-400 245,-430M120,-370C120,-430 130,-460 150,-500M0,-400C-20,-440 -40,-470 -50,-520M0,-400C20,-440 40,-470 50,-520',14)]
    e=[(-245,-430),(-150,-500),(-50,-520),(50,-520),(150,-500),(245,-430)]
    return f'<g transform="translate({x},{y}) scale({z})">'+'<g filter="url(#b8)" opacity=".7">'+''.join(L(a,c,w+10) for a,w in d)+'</g>'+''.join(L(a,c,w) for a,w in d)+''.join(C(a,b,26,c,'opacity=".6" filter="url(#b8)"')+C(a,b,13,IVORY) for a,b in e)+'</g>'
def tree1(c):return lambda:DUNES_SHIFT+glow(540,1220,280,c,.35)+tr(540,1470,c,.86)+f'<ellipse cx="540" cy="1470" rx="240" ry="26" fill="{c}" opacity=".4" filter="url(#b8)"/>'
def tree3():return DUNES_SHIFT+glow(540,1300,260,'#ffb95a',.35)+L('M215,1400C230,1480 420,1500 540,1510C660,1500 850,1480 865,1400M540,1400V1510',IVORY,12)+tr(200,1410,GOLD,.54)+tr(540,1410,IVORY,.54)+tr(880,1410,BLUE,.54)+C(540,1510,44,'#ffd98c','filter="url(#b8)"')+C(540,1510,18,IVORY)
def quarrel():
    bb=lambda x,y,w,h,c,t:P(f'M{x-w+46},{y-h}H{x+w-46}Q{x+w},{y-h} {x+w},{y-h+46}V{y+h-46}Q{x+w},{y+h} {x+w-46},{y+h}H{x+t+44}L{x+t-22},{y+h+72}L{x+t-38},{y+h}H{x-w+46}Q{x-w},{y+h} {x-w},{y+h-46}V{y-h+46}Q{x-w},{y-h} {x-w+46},{y-h}Z',c)
    return flat(bb(310,1130,180,108,'url(#gold)',-40)+bb(770,1150,180,108,BLUE,60)+bb(540,1345,180,100,IVORY,0)+david(310,1130,56,'#0B1330')+moon(770,1150,56,'#0B1330')+cross(540,1345,58,'#0B1330'))
def ball(x,y,r,c):return C(x,y,r*1.5,c,'opacity=".6" filter="url(#b60)"')+C(x,y,r,c)+C(x-r*.3,y-r*.32,r*.3,'#fff','opacity=".55" filter="url(#b8)"')
def entangle():return space(''.join(L(f'M245,1235Q{318},{1235+a} 392,1235T540,1235T688,1235T835,1235',c,w,f'opacity="{o}"') for a,c,w,o in [(-190,IVORY,6,.9),(190,GOLD,6,.7),(-100,BLUE,4,.6)])+ball(245,1235,100,'#5f8fe8')+ball(835,1235,100,GOLD))
def cloud(n=420,sx=120,sy=100):return ''.join(C(round(random.gauss(540,sx)),round(random.gauss(1225,sy)),random.choice([2,3,4,5]),random.choice([BLUE,IVORY,GOLD,BLUE]),f'opacity="{random.uniform(.4,1):.2f}"') for _ in range(n))
def lens():return space(cloud()+C(540,1220,175,'#7fa8e6','opacity=".12"')+C(540,1220,175,'none','stroke="url(#gold)" stroke-width="24"')+L('M668,1348L790,1470','url(#gold)',44)+L('M668,1348L790,1470','#c8923a',30))
def chip():return space(''.join(L(f'M{x},1010V1450',GOLD,12) for x in range(385,720,62))+''.join(L(f'M320,{y}H760',GOLD,12) for y in range(1075,1410,62))+R(360,1050,360,360,'url(#d1)',28,'stroke="url(#gold)" stroke-width="10"')+C(540,1230,120,'#4f7fe0','opacity=".45" filter="url(#b8)"')+C(540,1230,120,'none',f'stroke="{IVORY}" stroke-width="7"')+f'<ellipse cx="540" cy="1230" rx="120" ry="36" fill="none" stroke="{BLUE}" stroke-width="5"/>'+L('M540,1230L612,1146',GOLD,11)+C(612,1146,17,'url(#gold)')+C(540,1230,10,IVORY))
def atm(x,y,r,w=7,n=3):return ''.join(f'<g transform="rotate({a*180/n} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.36}" fill="none" stroke="{GOLD}" stroke-width="{w}"/>'+C(x+r*.8,y+r*.216,r*.075,IVORY)+'</g>' for a in range(n))+C(x,y,r*.4,'#ffb95a','opacity=".7" filter="url(#b8)"')+C(x,y,r*.2,'url(#door)')
def look():return space(P('M170,1235Q540,930 910,1235Q540,1540 170,1235Z',IVORY)+L('M170,1235Q540,930 910,1235Q540,1540 170,1235Z','url(#gold)',16)+C(540,1235,152,'#13224d')+C(540,1235,152,'none',f'stroke="{BLUE}" stroke-width="9"')+atm(540,1235,125,6))
def leaf():return space(P('M250,1440C270,1130 500,1010 830,1010C850,1330 660,1470 420,1460C350,1458 290,1452 250,1440Z','url(#leaf)')+L('M200,1490C400,1360 600,1200 780,1055','#e9fbe9',9)+''.join(L(d,'#d6f5dc',5,'opacity=".8"') for d in ['M400,1350L385,1215','M400,1350L540,1390','M505,1262L500,1130','M505,1262L650,1290','M615,1170L620,1060','M615,1170L750,1185'])+cloud(120,230,140),'#3fae7a')
def light():return space(glow(540,1180,170,'#ffd98c',.9)+''.join(L('M540,985V935',GOLD,9,f'transform="rotate({a} 540 1180)"') for a in range(0,360,30))+C(540,1180,130,'url(#door)')+''.join(L(f'M-60,{1395+q*26}'+''.join('q45,-60 90,0t90,0' for _ in range(7)),c,8,'opacity=".9"') for q,c in enumerate(['#d9604a','#E3B55B','#6fbf8f','#7fa8e6'])))
def wall():return space('')+''.join(R(-40+q*150-(75 if r%2 else 0),1010+r*72,142,64,['#33283a','#3d2f3e','#2b2434'][(q*2+r)%3],4) for r in range(8) for q in range(9))+P('M0,1000H1080V1600H0Z','url(#wsh)')+C(540,1260,235,'#0a1028')+glow(540,1260,190,'#4f7fe0',.7)+C(540,1260,235,'none',f'stroke="{GOLD}" stroke-width="5" opacity=".7"')+atm(540,1260,205,8)
_g=lambda i,*st:f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in st)+'</linearGradient>'
DEFS=DEFS.replace('</defs>',_g('path',(0,'#fff3d0',1),(.35,'#d9a45a',.9),(1,'#4d2f14',0))+_g('fire',(0,'#ffd98c',1),(.5,'#f0813a',1),(1,'#b8431f',1))+_g('wood',(0,'#a5402c',1),(1,'#6e2a1f',1))+_g('leaf',(0,'#7fd9a0',1),(1,'#1f6b4c',1))+_g('wsh',(0,'#0B1330',.75),(.4,'#0B1330',0),(.7,'#0B1330',0),(1,'#1d2850',1))+''.join(_g(f'q{n}',(0,'#fff3d0',1),(.2,c,.85),(.75,c,0)) for n,c in enumerate([GOLD,IVORY,BLUE]))+'</defs>')
ALL=(0,1,2)
def einstein():return DUNES_SHIFT+glow(540,1190,330,'#4f7fe0',.7)+f'<g transform="rotate(-18 540 1190)">'+''.join(f'<ellipse cx="540" cy="1190" rx="{r}" ry="{r*.42:.0f}" fill="none" stroke="{c}" stroke-width="6"/>'+C(540+r*math.cos(a),1190+r*.42*math.sin(a),z,IVORY) for r,c,a,z in [(150,GOLD,2.4,13),(250,IVORY,.5,17),(350,BLUE,3.6,20),(445,GOLD,1.1,24)])+'</g>'+C(540,1190,110,'#ffd98c','opacity=".8" filter="url(#b8)"')+C(540,1190,58,'#fff6df')
def skapelse():
    r2=random;dots=''
    for i in range(1100):
        q=14+(r2.random()**.7)*400;a=(i%2)*math.pi+math.log(q)*2.3+r2.gauss(0,.2);x,y=math.cos(a)*q,math.sin(a)*q*.5
        dots+=C(round(540+x*.96+y*.3),round(1210-x*.3+y*.96),r2.choice([2,3,3,5]),r2.choice([IVORY,BLUE,GOLD]),f'opacity="{1-q/620:.2f}"')
    return DUNES_SHIFT+glow(540,1200,330,'#4f7fe0',.6)+dots+glow(540,1210,70,'#ffe9b0',.9)+C(540,1210,34,'#fff6df','filter="url(#b8)"')+''.join(C(x,y,44,'#ffb95a','opacity=".5" filter="url(#b8)"')+C(x,y,30,'url(#gold)')+f'<text x="{x}" y="{y+14}" text-anchor="middle" font-family="S" font-size="40" fill="#0B1330">{n}</text>' for n,(x,y) in enumerate([(150+q*130,round(1490-math.sin((q+.5)/7*math.pi)*70)) for q in range(7)],1))
def syndaflod():
    w=lambda y,a,p:f'M0,{y}'+''.join(f'L{x},{y+a*math.sin(x/95+p)+a*.35*math.sin(x/41-p):.0f}' for x in range(0,1100,15))
    lag=''.join(P(w(1255+i*62,9,i)+'V1920H0Z',c) for i,c in enumerate(['#8a6a45','#5a6a86','#a5804a','#3f5270','#7a4a3a','#4a3f5c','#2a2745']))
    spir=lambda x,y:L('M'+'L'.join(f'{x+math.cos(a/6)*a*.42:.1f},{y+math.sin(a/6)*a*.42:.1f}' for a in range(2,84,2)),'#f0dcae',7)
    fisk=lambda x,y:L(f'M{x-50},{y}Q{x},{y-32} {x+34},{y}L{x+58},{y-18}V{y+18}L{x+34},{y}Q{x},{y+32} {x-50},{y}Z','#f0dcae',6)
    return glow(540,1120,280,'#4f7fe0',.6)+P(w(1080,26,1)+'V1920H0Z','#2b57b0')+P(w(1130,22,3)+'V1920H0Z','#21458f')+P(w(1185,18,5)+'V1920H0Z','#19356f')+L(w(1080,26,1),'#a9c6f5',7)+lag+spir(250,1410)+fisk(780,1352)+spir(880,1478)+fisk(470,1480)+R(0,1500,1080,420,'url(#d3)',0,'opacity=".55"')
def forbund():
    b=''.join(C(x,y,z*1.6,'#ffb95a','opacity=".6" filter="url(#b8)"')+C(x,y,z,'url(#gold)')+f'<text x="{x}" y="{y+z*.42:.0f}" text-anchor="middle" font-family="S" font-size="{z*1.2:.0f}" fill="#0B1330">{n}</text>' for n,(x,y,z) in enumerate([(130+q*112,1480,30) for q in range(7)]+[(925,1470,48)],1))
    ring=lambda x,c:C(x,1215,150,'none',f'stroke="{c}" stroke-width="34"')
    return DUNES_SHIFT+glow(540,1215,300)+ring(440,'url(#gold)')+ring(640,BLUE)+f'<path d="M{440+150*math.cos(-.95):.0f},{1215+150*math.sin(-.95):.0f}A150,150 0 0 1 {440+150*math.cos(-.5):.0f},{1215+150*math.sin(-.5):.0f}" fill="none" stroke="{GOLD}" stroke-width="34"/>'+b
def kalendrar():
    rad=lambda y,s,fn,c:fn(200,y+75,48,c)+''.join(R(290+i*152,y,138,150,'#0d1638',16,'stroke="#5a6fb0" stroke-width="3"')+R(290+i*152,y,138,74,'#1b2a5c',16)+f'<text x="{359+i*152}" y="{y+116}" text-anchor="middle" font-family="S" font-size="124" fill="{c}">{d}</text>'+R(290+i*152,y+73,138,4,'#070b20') for i,d in enumerate(s))
    return DUNES_SHIFT+glow(540,1240,330,'#4f7fe0',.5)+rad(1000,'5787',david,GOLD)+rad(1172,'2026',cross,IVORY)+rad(1344,'1448',moon,BLUE)
def ljushus():
    st=lambda z,f,e='':''.join(R(540-z,1295-z,2*z,2*z,f,6,f'transform="rotate({a} 540 1295)" {e}') for a in (0,45))
    return DUNES_SHIFT+glow(540,1295,330)+''.join(L(f'M540,{1295-262}V{1295-262-(60 if q%2 else 34)}',GOLD,8,f'transform="rotate({q*22.5} 540 1295)" opacity=".85"') for q in range(16))+st(178,'url(#gold)')+st(158,'#1d2b5e')+st(120,'none',f'stroke="{BLUE}" stroke-width="7"')+C(540,1295,118,'#ffb95a','opacity=".7" filter="url(#b8)"')+C(540,1295,92,'url(#door)')+L('M540,1203V1387M448,1295H632M475,1230L605,1360M605,1230L475,1360','#c8923a',6)+C(540,1295,26,'#fffaf0')
def teleskop():
    sky=C(745,1040,86,'#e9c48f')+''.join(R(745-w,y,2*w,h,c,h/2) for y,h,w,c in [(990,14,66,'#c9935a'),(1022,20,82,'#b57a48'),(1060,16,80,'#d3a26c'),(1088,12,64,'#a86d40')])+C(775,1068,12,'#a5402c')+''.join(C(x,y,10,IVORY)+C(x,y,22,'#fff3d0','opacity=".5" filter="url(#b8)"') for x,y in [(560,1090),(630,1070),(880,1002),(950,984)])
    return DUNES_SHIFT+glow(745,1040,230,'#4f7fe0',.6)+glow(400,1290,230)+sky+L('M400,1275L290,1530M400,1275L510,1530M400,1275V1530','#8a5421',22)+'<g transform="translate(400,1270) rotate(-33)">'+R(-250,-44,280,88,'url(#hull)',10)+R(20,-58,230,116,'url(#gold)',10)+R(240,-70,38,140,GOLD,10)+R(-285,-34,44,68,GOLD,8)+R(6,-62,30,124,'#f6dc9c',8)+'</g>'+C(400,1272,26,GOLD)
def sidor():
    ink=lambda x,y,w,n,c,o=0:''.join(L(f'M{x+i*w/n:.0f},{y+(i*5+o)%3*4}h{w/n*.5:.0f}v{14 if (i+o)%3 else 6}'+('h-8' if (i+o)%4==0 else ''),c,5) for i in range(n))
    silver='<g transform="translate(290,1130) rotate(-8)">'+R(-150,-80,300,160,'#aab4c5',6)+''.join(ink(-118,-56+i*30,236,9,'#4b5468',i) for i in range(4))+R(-172,-92,36,184,'#dfe5ee',16)+R(136,-92,36,184,'#dfe5ee',16)+'</g>'
    leaf='<g transform="translate(790,1180) rotate(7)">'+R(-150,-200,300,400,'#ecd9ad',8,'stroke="#a5804a" stroke-width="6"')+''.join(L(f'M118,{-155+i*46}'+''.join(f'q-8,{12 if (j+i)%2 else -14} -26,0' for j in range(9)),'#5a3617',7) for i in range(8))+'</g>'
    pap='<g transform="translate(500,1330) rotate(-4) scale(1.05)">'+P('M-120,-175L-60,-168L-22,-182L48,-172L118,-178L124,-120L108,-60L116,10L88,62L92,120L40,150L22,185L-34,168L-58,120L-92,96L-86,30L-122,-20L-112,-90Z','#c9a566','stroke="#8a6a34" stroke-width="5"')+''.join(ink(-78,-140+i*40,150,6,'#3f2b14',i+1) for i in range(6))+'</g>'
    return flat('<g transform="translate(0,45)">'+silver+leaf+pap+'</g>')
HJARNA='M-205,40C-240,-55 -190,-150 -90,-178C0,-208 110,-192 172,-130C228,-76 232,12 188,62C166,92 122,98 92,92C60,122 -20,112 -62,96C-112,112 -186,102 -205,40Z'
def bon():
    gy=['M-170,20C-150,-20 -110,-10 -100,-50S-140,-110 -90,-130','M-60,80C-70,30 -20,30 -30,-20S-80,-70 -40,-110S10,-150 0,-180','M40,100C20,60 60,40 50,0S0,-40 30,-80S80,-120 60,-170','M110,80C90,40 140,30 130,-10S90,-60 120,-90S160,-110 150,-140','M-190,60C-150,70 -130,50 -110,60']
    sp=[(-150,-20),(-80,-120),(-20,30),(70,-60),(140,-10),(100,-140),(20,-140)]
    return space('<g transform="translate(540,1255) scale(1.35)">'+P('M58,92C70,140 78,170 74,215H112C112,170 120,130 128,96Z','#8a6f8f')+'<ellipse cx="140" cy="108" rx="68" ry="40" fill="#a5809f"/>'+P(HJARNA,'#d3a3b2','stroke="#f3d9d6" stroke-width="5"')+''.join(L(d,'#8a5f80',7) for d in gy)+''.join(C(x,y,30,'#ffe07a','opacity=".85" filter="url(#b8)"')+C(x,y,7,'#fffaf0') for x,y in sp)+'</g>','#ffb27a')
def portar():
    o=''
    for x,c,f in [(230,GOLD,david),(540,IVORY,cross),(850,BLUE,moon)]:
        a=lambda w,h,y:f'M{x-w},{y}V{y-h}Q{x-w},{y-h-w*1.3} {x},{y-h-w*1.45}Q{x+w},{y-h-w*1.3} {x+w},{y-h}V{y}Z'
        o+=C(x,1300,120,c,'opacity=".45" filter="url(#b8)"')+P(a(118,290,1480),'#131c40',f'stroke="{c}" stroke-width="9"')+P(a(88,282,1476),'url(#door)')+f(x,1250,48,'#0B1330')
    return flat(o)
def fore():
    k='';
    for s,c in ((1,GOLD),(-1,BLUE)):
        for i in range(9):
            q=i/8;w=22+math.sqrt(q)*290;k+=f'<ellipse cx="540" cy="{1285-s*q*230:.0f}" rx="{w:.0f}" ry="{w*.19:.0f}" fill="none" stroke="{c}" stroke-width="5" opacity="{.95-.5*q:.2f}"/>'
        for j in range(12):
            a=j*.5236;k+=L('M'+'L'.join(f'{540+math.cos(a)*(22+math.sqrt(z/20)*290):.0f},{1285-s*(z/20*230)+math.sin(a)*(22+math.sqrt(z/20)*290)*.19:.0f}' for z in range(21)),c,2.5,'opacity=".5"')
    return glow(540,1285,330,'#4f7fe0',.55)+k+C(540,1285,90,'#fff3d0','filter="url(#b8)" opacity=".9"')+C(540,1285,24,'#fffaf0')
def urljus():
    w=lambda a,c:f'<g transform="rotate({a} 540 1235)">'+L('M760,1235'+''.join('q14,-34 28,0t28,0' for _ in range(5)),c,10,'opacity=".9"')+'</g>'
    m=random.Random(28);b=''.join(f'<circle cx="{540+math.cos(a)*r*170:.0f}" cy="{1235+math.sin(a)*r*170:.0f}" r="{m.randint(14,36)}" fill="{m.choice(["#ffb45a","#4f8fe0","#ffdf9a","#1f4a94","#f0813a"])}" opacity=".6"/>' for a,r in ((m.random()*6.283,math.sqrt(m.random())) for _ in range(170)))
    return DUNES_SHIFT+glow(540,1235,330,'#ffd98c',.8)+'<clipPath id="uk"><circle cx="540" cy="1235" r="178"/></clipPath>'+C(540,1235,178,'#2f5fae')+f'<g clip-path="url(#uk)">{b}</g>'+C(540,1235,178,'none',f'stroke="{GOLD}" stroke-width="10"')+''.join(w(a,c) for a,c in [(0,'#ffe3a0'),(28,'#ffb27a'),(152,'#ffb27a'),(180,'#ffe3a0'),(208,'#ffe3a0'),(332,'#ffe3a0')])
def stoft():
    m=random.Random(29);o=''
    for i in range(620):
        k=i/620;a=k*15+m.gauss(0,.16);r=40+k*330;x,y=540+math.cos(a)*r,1240+math.sin(a)*r*.52;o+=C(round(x+m.gauss(0,8)),round(y+m.gauss(0,8)),m.choice([3,4,5,7]),m.choice(['#e0b070','#ffe3a0',IVORY,BLUE]) if k<.6 else m.choice(['#e0b070','#b9824a','#8a5f38']),f'opacity="{m.uniform(.5,1):.2f}"')
    return DUNES_SHIFT+glow(540,1240,300,'#ffb95a',.6)+o+glow(540,1240,60,'#fff3d0',.9)+spark(540,1240,130,'#fffaf0',4,.16)+C(540,1240,30,'#fffaf0')
def varfor():
    m=random.Random(30);k=''.join(C(m.randint(545,810),m.randint(985,1485),m.choice([2,3,4,6]),m.choice([IVORY,GOLD,BLUE]),f'opacity="{m.uniform(.5,1):.2f}"') for _ in range(170))
    arm=''.join(C(round(660+math.cos(a+(i%2)*3.14)*r),round(1225+math.sin(a+(i%2)*3.14)*r*.7),4 if i%3 else 6,IVORY if i%3 else GOLD) for i,(a,r) in enumerate((j*.045,8+j*.75) for j in range(120)))
    return DUNES_SHIFT+glow(640,1235,260,'#4f7fe0',.7)+'<clipPath id="vk"><circle cx="540" cy="1235" r="250"/></clipPath><g clip-path="url(#vk)">'+R(280,975,260,520,'#04060f')+R(540,975,260,520,'#1b2f6b')+k+glow(660,1225,60,'#ffd98c',.9)+arm+'</g>'+C(540,1235,250,'none','stroke="url(#gold)" stroke-width="14"')+L('M540,985V1485',GOLD,6)
def rattar():
    d=lambda x,y,r,v,c:C(x,y,r*1.45,c,'opacity=".28" filter="url(#b8)"')+C(x,y,r,'#1d2b5e',f'stroke="{c}" stroke-width="9"')+''.join(L(f'M{x+math.cos(q)*r*1.14:.0f},{y+math.sin(q)*r*1.14:.0f}L{x+math.cos(q)*r*1.28:.0f},{y+math.sin(q)*r*1.28:.0f}',c if i/10<=v else '#5a6fb0',7) for i in range(11) for q in [-1.571-2.36+4.72*i/10])+L(f'M{x},{y}L{x+math.cos(-3.931+4.72*v)*r*.78:.0f},{y+math.sin(-3.931+4.72*v)*r*.78:.0f}',IVORY,14)+C(x,y,14,IVORY)
    return flat(d(260,1250,108,.3,GOLD)+d(540,1200,140,.5,IVORY)+d(820,1250,108,.7,BLUE))
def jordalder():
    c='<clipPath id="jk"><circle cx="540" cy="1235" r="235"/></clipPath>';S=[('#4f9a6c',300),('#b9824a',250),('#8a5421',210),('#a5402c',168),('#d9604a',122),('#f7a14e',78),('#ffe3a0',38)]
    k=''.join(C(540,1235,round(r*.78),q) for q,r in S)
    return DUNES_SHIFT+glow(540,1235,300,'#4f7fe0',.7)+C(540,1235,235,'#2f6fc0')+f'<g clip-path="url(#jk)"><ellipse cx="430" cy="1130" rx="120" ry="70" fill="#4f9a6c"/><ellipse cx="400" cy="1330" rx="95" ry="80" fill="#4f9a6c"/><ellipse cx="620" cy="1080" rx="80" ry="40" fill="#4f9a6c"/></g>'+f'<clipPath id="jq"><path d="M540,1235V980H800V1235Z"/></clipPath><g clip-path="url(#jq)">{k}</g>'+L('M540,1003V1235H772','#f6dc9c',7)+C(540,1235,235,'none',f'stroke="{BLUE}" stroke-width="8"')+''.join(L(f'M540,{1235-262}V{1235-262-(38 if q%3==0 else 22)}',GOLD,9 if q%3==0 else 6,f'transform="rotate({q*30} 540 1235)"') for q in range(1,12))
def forstacell():
    w=lambda r,n=0:'M'+'L'.join(f'{540+math.cos(i*.0873)*r*(1+.025*math.sin(i*.262)+.018*math.sin(i*.436)):.1f},{1235+math.sin(i*.0873)*r*(1+.025*math.sin(i*.262)+.018*math.sin(i*.436)):.1f}' for i in range(72))+'Z'
    dna=lambda o,c:L('M'+'L'.join(f'{540+math.cos(i*.0524)*(95+13*math.sin(i*.4712+o)):.1f},{1235+math.sin(i*.0524)*(95+13*math.sin(i*.4712+o))*.85:.1f}' for i in range(121)),c,10)
    m=random.Random(33);d=''.join(C(round(540+math.cos(a)*r),round(1235+math.sin(a)*r),m.choice([4,6,8]),m.choice([IVORY,GOLD,BLUE]),f'opacity="{m.uniform(.4,1):.2f}"') for a,r in ((m.random()*6.283,m.uniform(270,400)) for _ in range(190)) if math.sin(a)*r>-215)
    k=''.join(C(x,y,r,c) for x,y,r,c in [(410,1130,18,GOLD),(660,1140,22,'#f0a56a'),(690,1300,17,BLUE),(400,1330,22,'#f0a56a'),(560,1395,18,GOLD),(530,1070,16,BLUE)])
    return DUNES_SHIFT+glow(540,1235,320,'#5fd0a0',.6)+d+P(w(235),'#2a7f78',f'stroke="#e9d9a8" stroke-width="16"')+P(w(212),'none','stroke="#f5eedc" stroke-width="6" opacity=".6"')+dna(0,GOLD)+dna(math.pi,BLUE)+k
def darwin():
    lf=lambda x,y,z,r,c:f'<g transform="translate({x},{y}) rotate({r}) scale({z})">'+P('M0,0C-70,-60 -80,-170 0,-260C80,-170 70,-60 0,0Z',c,'stroke="#e9fbe9" stroke-opacity=".4" stroke-width="4"')+L('M0,30V-235M0,-60L-42,-105M0,-60L42,-105M0,-120L-42,-165M0,-120L42,-165','#e9fbe9',5,'opacity=".6"')+'</g>'
    ben=''.join(L(f'M{540+s*46},{1185+i*48}l{s*54},{-28+i*24}l{s*24},30','#1c1426',11) for s in (-1,1) for i in range(3))
    return DUNES_SHIFT+glow(540,1235,300,'#5fd0a0',.6)+lf(410,1490,1.6,-30,'#4f9a6c')+lf(680,1490,1.6,31,'#3f8060')+lf(540,1520,2.05,0,'#5aa878')+ben+L('M526,1092q-34,-44 -64,-48M554,1092q34,-44 64,-48','#1c1426',9)+C(540,1120,38,'#2b1c3a')+f'<ellipse cx="540" cy="1238" rx="70" ry="100" fill="#2f7f6c" stroke="#7fd0a0" stroke-width="5"/>'+L('M540,1142V1334','#0f2f33',7)+L('M672,1372L805,1505','#8a5421',46)+C(540,1220,196,'#cfe0ff','opacity=".12"')+C(540,1220,196,'none','stroke="url(#gold)" stroke-width="24"')
def mito():
    o='';rows=[[540]]+[[540+(i-(n-1)/2)*(760/n) for i in range(n)] for n in (2,4,8,16)];PC=[GOLD,IVORY,BLUE,'#e08a6a','#8fd6a6','#c79ae0']
    for r in range(4):
        for i,x in enumerate(rows[r+1]):o+=L(f'M{rows[r][i//2]:.0f},{1030+r*110}L{x:.0f},{1140+r*110}',GOLD,7,'opacity=".8"')
    for r in range(1,5):
        for i,x in enumerate(rows[r]):o+=C(round(x),1030+r*110,[0,22,19,17,15][r],PC[(i+r)%6])
    return DUNES_SHIFT+glow(540,1200,320,'#4f7fe0',.55)+glow(540,1030,90,'#ffd98c',.9)+o+C(540,1030,46,'#fff6df')+C(540,1030,66,'none','stroke="url(#gold)" stroke-width="8"')
def myter():
    z=''.join(P(f'M{-w},{-i*72}L{-w+16},{-i*72-72}H{w-16}L{w},{-i*72}Z',['#a5563c','#b5633f','#c0714a','#d58a55'][i],'stroke="#ffd9a0" stroke-width="4"') for i in range(4) for w in [250-i*58])+P('M-34,0L-20,-288H20L34,0Z','#e0a868')+R(-46,-340,92,54,BLUE,4)
    t=R(-240,-24,480,24,'#c4cfe6')+R(-215,-46,430,22,'#dfe6f5')+''.join(R(-200+i*72,-220,40,174,IVORY) for i in range(6))+R(-222,-246,444,28,'#dfe6f5')+P('M-240,-248L0,-338L240,-248Z',IVORY)
    g=lambda x,y,k,m:f'<g transform="translate({x},{y}) scale({k})">{m}</g>'
    return flat(glow(540,1180,200,'#ffd98c',.7)+P('M540,1010L330,1420H600Z','url(#tl)')+P('M540,1010L760,1420H600Z','#6b4420')+g(260,1470,.8,z)+g(815,1470,.8,t))
def broder():
    st=lambda x:''.join(R(x+a,b,w,h,c,20,'stroke="#f5eedc" stroke-opacity=".3" stroke-width="4"') for a,b,w,h,c in [(-165,1410,115,78,'#5b6684'),(-46,1406,100,82,'#6b7696'),(58,1412,110,76,'#566180'),(-140,1338,130,70,'#76819f'),(-4,1340,142,68,'#626d8c')])+R(x-176,1300,352,40,'#8a94b0',12)
    ax=''.join(f'<g transform="translate(290,1262) rotate({i*7.5})">'+L('M0,40V-170','#c8923a',8)+''.join(f'<ellipse cx="{s*10}" cy="{-165-j*19}" rx="8" ry="14" fill="{GOLD if j%2 else "#f3cf7f"}"/>' for j in range(5) for s in (-1,1))+'</g>' for i in range(-4,5))+R(254,1222,72,28,'#a5402c',10)
    la=''.join(R(780+a,1240,17,64,'#6f658f',6) for a in (-66,-32,40,70))+''.join(C(780+a,1212+b,r,IVORY) for a,b,r in [(-66,0,48),(-22,-26,55),(33,-24,55),(72,6,46),(0,18,61),(-46,26,42),(48,30,42)])+f'<ellipse cx="902" cy="1186" rx="32" ry="44" fill="#4a4260" transform="rotate(28 902 1186)"/>'+C(890,1146,22,IVORY)
    return flat(st(290)+st(790)+ax+la+L('M556,1010L520,1160L566,1260L516,1370L552,1500','#d9604a',13))
def tvasoner():
    sp=lambda pts,c:''.join(f'<ellipse cx="{x}" cy="{y}" rx="20" ry="11" fill="{c}" transform="rotate({a} {x} {y})"/>' for x,y,a in pts)
    l=[(455-i*34+(i%2)*26,1290+i*30+(i%2)*14,135) for i in range(6)]
    return flat(P('M540,985L345,1275H620Z','url(#tl)')+P('M540,985L735,1265L620,1275Z','url(#tr)')+P('M540,1080C526,1150 505,1220 482,1275H592C582,1210 562,1130 540,1080Z','url(#door)')+sp(l,'#ffd98c')+sp([(1080-x,y,180-a) for x,y,a in l],'#9cc0ff')+glow(225,1450,90,'#ffb95a',.9)+glow(855,1450,90,'#7fa8e6',.9)+''.join(P(f'M{x},1385C{x+34},1435 {x+26},1475 {x},1478C{x-26},1475 {x-34},1435 {x},1385Z',c) for x,c in ((225,'#ffd98c'),(855,'#b9d2ff'))))
def kallan():
    st=''.join(L(f'M{540+i*84+(42 if r else 0)},{1322+r*62-abs(i)*8}v52','#4a5472',6) for r in range(2) for i in range(-2,3) if abs(i*84+(42 if r else 0))<205)
    return DUNES_SHIFT+glow(540,1200,300,'#4f8fdc',.75)+P('M530,1010H550L680,1262H400Z','#fff3d0','opacity=".35"')+spark(540,1010,80,'#fffaf0',4,.2)+P('M320,1262V1400A220,66 0 0 0 760,1400V1262Z','#6b7696')+'<ellipse cx="540" cy="1262" rx="220" ry="66" fill="#8a94b0"/>'+st+L('M322,1330A220,66 0 0 0 758,1330','#4a5472',6)+'<ellipse cx="540" cy="1262" rx="168" ry="46" fill="#0d1734"/><ellipse cx="540" cy="1270" rx="150" ry="37" fill="#4f8fdc"/><ellipse cx="540" cy="1270" rx="80" ry="18" fill="none" stroke="#eaf2ff" stroke-width="5"/>'
def drommare():
    k=''.join(spark(round(540+math.cos(-2.75+i*.236)*290),round(1330+math.sin(-2.75+i*.236)*290),30,'#fffaf0',4,.24) for i in range(11))
    ax=''.join(f'<g transform="translate(540,1420) rotate({i*8})">'+L('M0,40V-170','#c8923a',8)+''.join(f'<ellipse cx="{s*10}" cy="{-165-j*19}" rx="8" ry="14" fill="{GOLD if j%2 else "#f3cf7f"}"/>' for j in range(5) for s in (-1,1))+'</g>' for i in range(-4,5))+R(500,1376,80,32,'#a5402c',10)
    return flat(glow(225,1120,110,'#ffb95a',.9)+C(225,1120,66,'#ffd98c')+''.join(L('M225,1032V1002','#ffd98c',9,f'transform="rotate({a} 225 1120)"') for a in range(0,360,30))+moon(860,1120,72,'#dfe6ff')+k+ax)
def hiob():
    m=random.Random(41);lo=''.join(f'<ellipse cx="{x}" cy="{y}" rx="19" ry="10" fill="{m.choice(["#5aa878","#8fd6a6",GOLD])}" transform="rotate({m.randint(0,180)} {x} {y})"/>' for x,y in ((m.randint(600,930),m.randint(1030,1440)) for _ in range(46)))
    return DUNES_SHIFT+glow(540,1200,320,'#4f7fe0',.7)+L('M520,1490C530,1390 512,1320 522,1230M528,1320C480,1250 420,1215 372,1130M522,1260C560,1180 640,1160 690,1070M430,1200C392,1180 345,1190 305,1170M610,1165C665,1165 715,1155 765,1165M522,1235C516,1160 540,1090 530,1010','#8a6a50',26)+lo
def jona():
    sc=''.join(L(f'M{600+i*50+(j%2)*24},{1150+j*56}a22,22 0 0 1 0,40','#a0c3f5',5,'opacity=".6"') for i in range(4) for j in range(3))
    return DUNES_SHIFT+glow(540,1220,330,'#4f7fe0',.7)+P('M800,1225C860,1185 895,1110 945,1095C925,1180 925,1270 945,1355C895,1340 860,1265 800,1225Z','#28508c','stroke="#7fa8e6" stroke-width="7"')+P('M470,1066C520,990 610,995 640,1090Z','#28508c','stroke="#7fa8e6" stroke-width="7"')+P('M140,1235C205,1085 400,1035 575,1062C710,1085 790,1165 835,1225C780,1290 690,1370 560,1392C390,1415 205,1370 140,1235Z','#28508c','stroke="#7fa8e6" stroke-width="8"')+L('M150,1262C205,1276 262,1276 306,1256','#0d1734',10)+C(262,1180,23,IVORY)+C(258,1182,12,'#0d1734')+L('M340,1120C378,1190 378,1280 340,1345','#7fa8e6',7)+sc+glow(490,1235,95,'#ffcf7a',1)+P('M490,1165C526,1215 518,1262 490,1266C462,1262 454,1215 490,1165Z','#fffaf0')
def elia():
    kr=lambda x,y:R(x-13,y,26,150,IVORY,5)+glow(x,y-40,60,'#ffb95a',.9)+P(f'M{x},{y-82}C{x+26},{y-36} {x+20},{y-6} {x},{y-4}C{x-20},{y-6} {x-26},{y-36} {x},{y-82}Z','#ffcf7a')
    return flat(glow(720,1200,260,'#ffb95a',.8)+R(598,960,244,460,'#5a3617',8)+R(620,982,200,438,'url(#door)')+P('M620,982L676,966V1452L620,1420Z','#8a5421','stroke="#4d2f14" stroke-width="6"')+C(664,1212,9,GOLD)+P('M620,1420H820L930,1530H540Z','#ffd98c','opacity=".35"')+P('M255,1120H425C430,1240 385,1290 354,1300V1408C402,1412 420,1426 424,1444H256C260,1426 278,1412 326,1408V1300C295,1290 250,1240 255,1120Z','url(#tl)')+'<ellipse cx="340" cy="1120" rx="85" ry="21" fill="#6e2436" stroke="#f3cf7f" stroke-width="8"/>'+kr(170,1294)+kr(505,1294))
def dopare():
    v=''.join(f'<ellipse cx="540" cy="1375" rx="{r}" ry="{r*.26:.0f}" fill="none" stroke="#eaf2ff" stroke-width="{w}" opacity="{o}"/>' for r,w,o in ((90,7,.95),(190,6,.7),(300,5,.5),(410,4,.3)))
    return DUNES_SHIFT+glow(540,1200,330,'#4f8fdc',.8)+P('M0,1300C200,1270 380,1320 540,1300S880,1275 1080,1305V1920H0Z','#2f5fae')+P('M0,1470C250,1440 420,1500 640,1470S960,1450 1080,1475V1920H0Z','#17305f')+v+P('M540,985C605,1090 640,1130 640,1185A100,100 0 0 1 440,1185C440,1130 475,1090 540,985Z','#9cc8ff')+P('M482,1180C482,1215 505,1240 535,1246','none','stroke="#fff" stroke-width="13" stroke-linecap="round"')
def trappa():
    return DUNES_SHIFT+glow(540,1150,230,'#ffb95a',.7)+''.join(R(540-(330-i*27),1480-i*43,660-i*54,39,'#ffe3a0' if i%2 else 'url(#gold)',5) for i in range(10))+spark(540,1030,56,'#fffaf0',4,.22)
def karavan():
    k='<g transform="translate(500,1290) scale(1.75)">'+''.join(L(f'M{a},10L{a+q*7},70L{a+q*12-4},138','#7a4f1c',15) for a,q in ((-78,1),(-52,-1),(58,-1),(84,1)))+P('M-110,-20C-108,-70 -60,-80 -34,-84C-16,-140 34,-140 50,-84C84,-80 104,-66 112,-40C150,-30 156,-90 164,-140C172,-160 204,-164 226,-148C238,-138 232,-124 214,-122L190,-118C186,-60 176,16 112,22C60,34 -60,36 -96,18C-108,10 -112,0 -110,-20Z','#c8923a')+P('M172,-154l-4,-20l16,12z','#c8923a')+L('M-108,-30q-22,20 -14,52','#7a4f1c',8)+P('M-48,-92C-24,-108 40,-108 64,-92L74,0H-58Z','#a5402c','stroke="#5a1f14" stroke-width="5"')+L('M-54,-40H70',GOLD,9)+L('M-56,-16H72',IVORY,5)+'</g>'
    return flat(glow(250,1040,120,'#ffd98c',.8)+spark(250,1040,80,'#fffaf0',4,.22)+k)
def spar():
    o=''
    for i in range(11):
        q=i/10;x=(1-q)**2*180+2*q*(1-q)*420+q*q*800;y=(1-q)**2*1500+2*q*(1-q)*1290+q*q*1110;a=-42+8*q;z=1.9-1.15*q;m=(1 if i%2 else -1)*20*z
        o+=f'<g transform="translate({x+m*.6:.0f},{y+m*.75:.0f}) rotate({a:.0f}) scale({z:.2f})"><ellipse cx="8" cy="0" rx="21" ry="11" fill="#ffd98c"/><circle cx="-24" cy="0" r="9" fill="#ffd98c"/></g>'
    return DUNES_SHIFT+glow(820,1080,280,'#ffb95a',.8)+C(840,1070,64,'#fff0c8')+P('M0,1500C250,1330 520,1180 1080,1150V1920H0Z','#2a2f55')+P('M110,1290L240,1110L300,1290Z','url(#tl)')+P('M240,1110L380,1290H300Z','#6b4420')+P('M0,1500C250,1330 520,1180 1080,1150V1920H0Z','#232a50','opacity=".9"')+o
def mur():
    o=''
    for r in range(5):
        for c in range(9):
            if 2+(4-r)*.55<c<6.6-(4-r)*.55+1 and r<4 or (r==4 and c==4):continue
            x=108+c*98-(r%2)*40;y=1190+r*58;a=random.uniform(-3,3)
            o+=f'<g transform="rotate({a:.1f} {x+45} {y+26})">'+R(x,y,90,52,['#b87f4c','#9a683e','#c8925c'][(r*5+c*3)%3],6,'stroke="#4d2f14" stroke-width="5"')+'</g>'
    for i in range(16):
        x=random.uniform(330,730);y=random.uniform(1400,1500);o+=f'<g transform="translate({x:.0f},{y:.0f}) rotate({random.uniform(-60,60):.0f})">'+R(-42,-24,84,48,['#b87f4c','#9a683e','#c8925c'][i%3],6,'stroke="#4d2f14" stroke-width="5"')+'</g>'
    return flat(glow(540,1240,240,'#ffd98c',.9)+o)
def davidsten():
    rows=''.join(''.join([f'<path d="M{x},{y}v28M{x},{y}q24,4 0,17" ',f'<path d="M{x},{y+26}l13,-26l13,26z" ',f'<path d="M{x},{y}l24,26M{x+24},{y}l-24,26" ',f'<path d="M{x},{y+4}h24M{x+12},{y+4}v23" ',f'<path d="M{x},{y}l9,26l8,-19l9,19" '][(r*7+c*3)%5]+f'fill="none" stroke="{"#fff0c8" if r==4 else "#c3cce2"}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' for c,x in enumerate(range(330,690-(r%3)*24,52))) for r,y in enumerate(range(1120,1460,54)))
    return flat(P('M290,1060L690,1030L770,1190L725,1330L790,1440L640,1530L320,1500L250,1300Z','#4c5470','stroke="#9aa6c6" stroke-width="10" stroke-linejoin="round"')+R(306,1325,410,48,'#ffcf7a',10,'opacity=".35"')+rows+f'<g transform="translate(850,1130) scale(.55)">'+crown(0,0,1)+'</g>')
def arken():
    return flat(glow(540,1230,320,'#ffd98c',.8)+L('M190,1405H890','#a56d30',26)+R(320,1270,440,190,'url(#gold)',6,'stroke="#8a5421" stroke-width="8"')+''.join(R(345+i*82,1305,62,96,'none',6,'stroke="#a5783c" stroke-width="6"') for i in range(5))+R(298,1232,484,42,'#f8e2a8',8,'stroke="#8a5421" stroke-width="7"')+''.join(P(f'M{540+m*190},1230C{540+m*205},1120 {540+m*115},1065 {540+m*8},1082C{540+m*52},1115 {540+m*64},1165 {540+m*114},1230Z','url(#tl)','stroke="#8a5421" stroke-width="7"')+L(f'M{540+m*158},1226C{540+m*158},1150 {540+m*105},1112 {540+m*50},1104','#8a5421',6) for m in (-1,1))+R(345,1460,44,30,'#a56d30')+R(691,1460,44,30,'#a56d30')+spark(540,1150,44,'#fffaf0',4,.2))
def babel():
    z=''.join(R(540-w,1500-(i+1)*66,2*w,66,c,3,'stroke="#4d2f14" stroke-width="6"')+''.join(R(x,1500-(i+1)*66+14,15,50,'#3a2212',2,'opacity=".3"') for x in range(int(540-w)+28,int(540+w)-24,46)) for i,(w,c) in enumerate(zip([400,340,280,222,166,112,62],['#8a5a34','#a56d3c','#b98048','#c89255','#d6a564','#e3b974','#6f97d8'])))
    return flat(glow(540,1080,220,'#ffd98c',.8)+z+P('M508,1500L520,1368H560L572,1500Z','#ffe3a0','stroke="#4d2f14" stroke-width="6"')+''.join(R(x-w/2,y,w,58,c,24)+f'<text x="{x}" y="{y+42}" text-anchor="middle" font-family="O" font-size="38" fill="#0B1330">{t}</text>' for x,y,w,c,t in [(190,1120,150,BLUE,'agua'),(330,1030,130,IVORY,'eau'),(770,1035,130,'#8fd0a8','maji'),(890,1130,150,GOLD,'water')]))
def sodom():
    f=''.join(L(f'M{x},{y}l70,-190','#ffb95a',12,'opacity=".55"')+C(x,y,40,'#ffb95a','opacity=".7" filter="url(#b8)"')+C(x,y,13,'#fffaf0') for x,y in [(150,1190),(300,1120),(420,1200),(560,1105),(690,1180),(840,1110),(960,1215)])
    w=''.join(R(a,1500-h,b,h,'#33294a',2)+''.join(R(a+j,1500-h-24,26,26,'#33294a') for j in range(0,b-20,52)) for a,b,h in [(120,130,250),(250,110,170),(360,170,300),(530,110,180),(640,120,240)])
    return flat(glow(420,1260,330,'#ff6a30',.75)+f+w+''.join(lamp(x,y,24,40) for x,y in [(170,1310),(295,1380),(575,1380),(690,1320)])+lamp(415,1390,60,110,26)+glow(890,1370,90,'#ffffff',.5)+P('M825,1510C812,1430 845,1380 832,1300C826,1240 858,1205 892,1204C930,1206 948,1248 938,1306C930,1380 968,1430 955,1510Z','#f3efe6','stroke="#a9a596" stroke-width="8"')+''.join(L(f'M842,{1270+i*40}q48,{12 if i%2 else -12} 96,4','#b5b0a0',6) for i in range(6)))
def pilatus():
    st=''.join(R(540-w/2,1508-(i+1)*62,w,62,'#6b6880' if i%2 else '#76738c',4,'stroke="#3a3850" stroke-width="6"') for i,w in enumerate([900,840]))
    T=lambda x,y,z,t,c:f'<text x="{x}" y="{y}" font-family="O" font-size="{z}" fill="{c}">{t}</text>'
    return flat(glow(540,1190,330,'#ffd98c',.75)+st+P('M190,985L880,970L918,1170C872,1212 872,1270 920,1326L905,1384H215L178,1290L200,1120Z','#8d8a92','stroke="#4e4c5c" stroke-width="9" stroke-linejoin="round"')+''.join(C(x,y,r,'#46425a','opacity=".25"') for x,y,r in [(265,1070,55),(250,1215,66),(300,1335,42),(810,1345,36)])+T(355,1090,72,'S TIBERIEVM','#2d2a38')+T(236,1212,76,'PO','#5d596b')+T(338,1212,76,'NTIVS PILATVS','#fff0c0')+T(236,1328,62,'PRAEF','#5d596b')+T(420,1328,62,'ECTVS IVDAEAE','#2d2a38'))
def svepning():
    w=''.join(L(f'M{x},{1010+(x%80)/8:.0f}V1420','#cdbf9c',3,'opacity=".55"') for x in range(330,760,20))
    return flat(glow(540,1210,320,'#ffd98c',.8)+P('M300,1000C420,1030 660,980 790,1010V1430C660,1400 440,1450 300,1420Z','#efe5cc','stroke="#b9a77c" stroke-width="8"')+w+P('M300,1240C420,1270 660,1220 790,1250V1290C660,1262 440,1310 300,1280Z','#b9a77c','opacity=".4"')+''.join(P(f'M{x-20},{y}L{x},{y-34}L{x+20},{y}L{x},{y+34}Z','#8a6238','opacity=".75"') for x,y in [(370,1110),(370,1190),(720,1110),(720,1190),(370,1350),(720,1350)])+C(545,1185,130,'#dfeaff','opacity=".5"')+C(545,1185,130,'none','stroke="url(#gold)" stroke-width="22"')+L('M640,1282L760,1420','#8a5421',34)+f'<text x="545" y="1218" text-anchor="middle" font-family="O" font-size="92" fill="#0B1330">14C</text>'.replace('14C','<tspan font-size="54" dy="-34">14</tspan><tspan dy="34">C</tspan>'))
def letaark():
    return flat(glow(470,1080,260,'#7fa8e6',.7)+P('M40,1510L330,1180L420,1080L480,1020L560,1075L700,1230L790,1300L850,1255L1060,1510Z','#4a5488')+P('M480,1020L560,1075L700,1230L790,1300L850,1255L1060,1510H600Z','#2e3768')+P('M330,1180L420,1080L480,1020L560,1075L650,1175L590,1155L545,1200L490,1150L430,1205L390,1160Z','#f3f7ff')+P('M806,1290L850,1255L905,1322L870,1312L845,1335Z','#f3f7ff')+'<g transform="translate(500,1370)">'+P('M-190,-20C-100,14 100,14 190,-20C170,60 130,90 80,92H-80C-130,90 -170,60 -190,-20ZM-110,-6V-80L0,-130L110,-80V-6','rgba(10,16,42,.45)','stroke="#ffd98c" stroke-width="10" stroke-dasharray="24 18" stroke-linejoin="round"')+f'<text x="0" y="62" text-anchor="middle" font-family="S" font-size="120" fill="#ffe9b8">?</text></g>'+P('M900,1080m-60,0a60,60 0 1 0 120,0a60,60 0 1 0 -120,0','#e8ecf8')+C(880,1064,12,'#c3cce2')+C(920,1096,16,'#c3cce2')+C(912,1050,8,'#c3cce2'))
def kartor():
    return flat(R(120,1000,840,500,'#cdb07a',22,'stroke="#8a5421" stroke-width="10"')+P('M120,1010H330C350,1090 300,1130 330,1200C380,1290 420,1370 520,1500H440C340,1400 270,1300 250,1210C200,1200 160,1160 120,1170Z','#4f8fc0','opacity=".85"')+L('M830,1170L446,1122','#a5402c',9,'stroke-dasharray="22 18"')+L('M830,1170L604,1312','#1b3a7a',9,'stroke-dasharray="22 18"')+C(425,1120,24,'#a5402c','stroke="#fff0c8" stroke-width="7"')+C(585,1322,24,'#1b3a7a','stroke="#fff0c8" stroke-width="7"')+''.join(f'<text x="{x}" y="{y}" font-family="O" font-size="60" fill="{c}">{t}</text>' for x,y,c,t in [(440,1088,'#7a2a1c','Petra')])+'<text x="560" y="1412" font-family="O" font-size="60" fill="#16305f">Mecca</text>'+'<g transform="translate(850,1160)">'+C(0,0,64,'#f5eedc','stroke="#8a5421" stroke-width="9"')+P('M0,-50L15,0H-15Z','#a5402c')+P('M0,50L15,0H-15Z','#4a5472')+'</g>')
def newton():
    return flat(glow(540,1230,330,'#ffd98c',.8)+R(330,1230,420,270,'#8a5421',18,'stroke="#4d2f14" stroke-width="9"')+P('M330,1230C330,1120 420,1090 540,1090S750,1120 750,1230Z','#a56d30','stroke="#4d2f14" stroke-width="9"')+''.join(R(x,1150,34,350,'#d9a445',4,'stroke="#8a5421" stroke-width="5"') for x in (385,661))+R(330,1216,420,34,'#d9a445',4,'stroke="#8a5421" stroke-width="5"')+R(485,1240,110,130,'#f3cf7f',14,'stroke="#8a5421" stroke-width="6"')+C(540,1288,20,'#2b1c14')+P('M530,1290H550L558,1342H522Z','#2b1c14')+P('M540,1085C500,1070 462,1020 480,972C494,936 524,944 540,956C556,944 586,936 600,972C618,1020 580,1070 540,1085Z','#c8402f','stroke="#6e1f16" stroke-width="7"')+L('M540,956C540,930 548,915 560,902','#5a3617',9)+P('M548,930C570,900 604,900 620,912C600,938 572,942 548,930Z','#5aa878')+''.join(f'<g transform="translate({x},{y}) rotate({a})">'+R(-80,-105,160,210,'#efe3c6',6,'stroke="#c9b27a" stroke-width="5"')+''.join(R(-58,-76+i*32,w,9,'#a08a5e') for i,w in enumerate([110,96,114,90,104,60]))+'</g>' for x,y,a in [(205,1370,-12),(880,1370,11)]))
def genadam():
    pp=lambda x,y,z,c:f'<g transform="translate({x},{y}) scale({z})">'+C(0,-92,27,c)+P('M-44,40V-14C-44,-68 44,-68 44,-14V40Z',c)+'</g>'
    y='M540,1330V1190L446,1010M540,1190L634,1010'
    return flat(glow(540,1150,300,'#4f7fe0',.8)+L(y,'#4d2f14',96)+L(y,'url(#gold)',76)+''.join(f'<g transform="translate({a},{b}) rotate({r})">'+R(-34,-9,68,18,'#5a3214',4,'opacity=".6"')+'</g>' for a,b,r in [(540,1318,0),(540,1270,0),(540,1222,0),(499,1112,-28),(581,1112,28),(458,1034,-28),(622,1034,28)])+L('M540,1370V1400M230,1440V1400H850V1440M437,1400V1440M643,1400V1440',IVORY,9,'opacity=".7"')+''.join(pp(x,1530,.86,c) for x,c in [(230,GOLD),(437,IVORY),(643,BLUE),(850,'#8fd0a8')]))
def labyrint():
    gaps=[-1.2,.6,2.4,-.6,1.57];o=''
    for i,a in enumerate(gaps):
        r=62+i*46;h=20/r+.12;x0,y0,x1,y1=540+r*math.cos(a+h),1230+r*math.sin(a+h),540+r*math.cos(a-h),1230+r*math.sin(a-h)
        o+=L(f'M{x0:.1f},{y0:.1f}A{r},{r} 0 1 1 {x1:.1f},{y1:.1f}','#c9a566' if i%2 else '#a9b2d0',18)
    return flat(glow(540,1230,330,'#ffd98c',.7)+C(540,1230,285,'#0d1434','opacity=".75"')+o+C(540,1230,46,'#ffe9b8','filter="url(#b8)"')+david(540,1230,26,'#8a5421')+''.join(f'<g transform="translate({x},1400) rotate({a})">'+R(-70,-100,140,200,c,10,'stroke="#1c1420" stroke-width="7"')+R(-56,-86,112,172,'none',5,'stroke="#E3B55B" stroke-width="5"')+f(0,0,36)+'</g>' for x,a,c,f in [(160,-8,'#2a4a7a',moon),(920,8,'#5a2a3a',cross)]))
def kanon():
    return flat(glow(540,1230,330,'#ffd98c',.8)+R(345,1290,420,200,'#e6d8b4',12,'stroke="#a08a5e" stroke-width="6"')+R(315,1290,440,92,'#2f5f5a',12,'stroke="#173330" stroke-width="8"')+R(345,1398,430,92,'#7a2f2a',12,'stroke="#3a1712" stroke-width="8"')+''.join(R(x,y,18,92,GOLD) for x,y in [(350,1290),(700,1290),(380,1398),(720,1398)])+'<g transform="translate(540,1150)"><g transform="translate(40,-100) rotate(24)">'+R(-18,-150,36,220,'#c9b27a',18,'stroke="#6a4f2c" stroke-width="7"')+'</g>'+P('M-150,-76H150C150,30 100,84 52,96V116H96V140H-96V116H-52V96C-100,84 -150,30 -150,-76Z','#8a93b8','stroke="#3a4270" stroke-width="9"')+R(-166,-96,332,36,'#a9b2d0',14,'stroke="#3a4270" stroke-width="8"')+moon(0,10,42,'#f8e2a8')+'</g>'+''.join(L(f'M{x},1490Q{x+s*10},1400 {x+s*4},1290','#4f9a5c',10)+''.join(f'<ellipse cx="{x+q*34}" cy="{1450-i*46}" rx="34" ry="15" fill="#5fae68" transform="rotate({-q*28} {x+q*34} {1450-i*46})"/>' for i in range(4) for q in (-1,1)) for x,s in [(190,1),(890,-1)]))
def tvaljus():
    ln=''.join(R(-150+q*170,-60+i*34,[126,108,120,96][i],8,'#a08a5e') for q in (0,1) for i in range(4))
    fl=lambda x,c1,c2:C(x,1085,90,c1,'opacity=".6" filter="url(#b8)"')+P(f'M{x},{1000}C{x+52},{1070} {x+44},{1138} {x},{1142}C{x-44},{1138} {x-52},{1070} {x},{1000}Z',c1)+P(f'M{x},{1062}C{x+24},{1100} {x+20},{1134} {x},{1136}C{x-20},{1134} {x-24},{1100} {x},{1062}Z',c2)
    return flat(glow(540,1200,330,'#ffd98c',.6)+L('M330,1165V1240Q330,1330 540,1350Q750,1330 750,1240V1165','url(#gold)',26)+L('M540,1350V1420','url(#gold)',30)+R(276,1146,108,26,'#f3cf7f',10)+R(696,1146,108,26,'#f3cf7f',10)+fl(330,'#ffcf7a','#fffaf0')+fl(750,'#7fa8e6','#eef4ff')+'<g transform="translate(540,1450)">'+P('M0,-84C-60,-118 -150,-122 -205,-102V72C-150,56 -60,60 0,92C60,60 150,56 205,72V-102C150,-122 60,-118 0,-84Z','#f5eedc','stroke="#E3B55B" stroke-width="9"')+L('M0,-84V90','#c9b78e',4)+ln+'</g>')
def artskida():
    pe=lambda x,c,d:C(x,0,56,c,f'stroke="{d}" stroke-width="6"')+C(x-19,-21,10,'#fff','opacity=".75"')
    return flat(glow(540,1230,330,'#8fd0a8',.7)+'<g transform="translate(540,1200) rotate(-12)">'+P('M-400,0C-270,-140 270,-140 400,0C270,140 -270,140 -400,0Z','#3f8a48','stroke="#235a30" stroke-width="12"')+P('M-346,0C-230,-92 230,-92 346,0C230,92 -230,92 -346,0Z','#8fce84')+''.join(pe(-228+i*114,*(('#f0cf4a','#a87f1c') if c else ('#5fae58','#2f6e38'))) for i,c in enumerate([1,1,0,1,1]))+L('M400,0Q450,-14 474,-70','#3f8a48',20)+'</g>'+''.join(L(f'M{x},1500V{1500-h}','#4f9a5c',9)+''.join(f'<ellipse cx="{x+q*26}" cy="{1480-i*36}" rx="26" ry="12" fill="#5fae68" transform="rotate({-q*28} {x+q*26} {1480-i*36})"/>' for i in range(2) for q in (-1,1))+C(x,1500-h,17,c) for x,h,c in [(200,110,IVORY),(330,96,'#d9a0e8'),(540,100,IVORY),(750,110,'#d9a0e8'),(880,96,IVORY)]))
def polyeder(k,x,y,R,a,b,c,w):
    f=(1+5**.5)/2;S=(-1,1)
    V={'ico':[q for u in S for v in S for q in ((0,u,v*f),(u,v*f,0),(v*f,0,u))],'dod':[(u,v,q) for u in S for v in S for q in S]+[q for u in S for v in S for q in ((0,u/f,v*f),(u/f,v*f,0),(v*f,0,u/f))]}[k]
    V=[tuple(z/math.hypot(*q) for z in q) for q in V];m=min(math.dist(p,q) for p in V for q in V if p!=q);T=[]
    for X,Y,Z in V:
        x1=X*math.cos(a)+Z*math.sin(a);z1=-X*math.sin(a)+Z*math.cos(a);T.append((x+R*x1,y+R*(Y*math.cos(b)-z1*math.sin(b)),Y*math.sin(b)+z1*math.cos(b)))
    return ''.join(L(f'M{p[0]:.0f},{p[1]:.0f}L{q[0]:.0f},{q[1]:.0f}',c,w,f'opacity="{.45+.55*(p[2]+q[2]>0):.2f}"') for i,p in enumerate(T) for j,q in enumerate(T) if i<j and math.dist(V[i],V[j])<m*1.05)+''.join(C(f'{p[0]:.0f}',f'{p[1]:.0f}',w*1.4,IVORY) for p in T)
def mynt(x,y,r,s,k=1):return f'<g transform="translate({x},{y}) scale({k},1)">'+C(0,r*.06,r,'#8a5421')+C(0,0,r*.97,'url(#gold)')+C(0,0,r*.78,'none',f'stroke="#8a5421" stroke-width="{r*.05:.0f}"')+f'<text x="0" y="{r*.38:.0f}" text-anchor="middle" font-family="S" font-size="{r*1.1:.0f}" fill="#5a3617">{s}</text></g>'
def soliden():
    return space(glow(540,1250,250,'#ffb95a',.45)+f'<ellipse cx="540" cy="1250" rx="420" ry="110" fill="none" stroke="{BLUE}" stroke-width="5" opacity=".7" transform="rotate(-14 540 1250)"/>'+C(948,1150,20,'#e0704a')+polyeder('dod',540,1250,235,.5,.5,GOLD,9)+polyeder('ico',540,1250,110,.3,.4,BLUE,6)+C(540,1250,26,'#fff3d0'))
def algoritm():
    rad=''.join(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="S" font-size="74" fill="{BLUE}" opacity=".5">{n}</text>' for n,(x,y) in enumerate([(215,1110),(300,1290),(190,1440),(130,1240),(865,1120),(790,1290),(890,1440),(950,1260),(300,1440),(790,1450)]))
    return space(rad+R(385,1000,310,520,'#1a2142',46,f'stroke="#a9b5d0" stroke-width="10"')+R(408,1026,264,468,'#0a1233',28)+R(500,1040,80,16,'#a9b5d0',8)+glow(540,1260,110,'#ffb95a',.55)+'<text x="540" y="1335" text-anchor="middle" font-family="S" font-size="250" fill="url(#gold)">x</text>'+''.join(R(438+i*36,1420,24,14,BLUE,5,f'opacity="{.4+(i%3)*.25:.2f}"') for i in range(6)))
def insats():return flat(''.join(L(f'M{540+290*math.cos(a):.0f},{1230+260*math.sin(a):.0f}L{540+365*math.cos(a):.0f},{1230+325*math.sin(a):.0f}','#ffe2a0',7,'opacity=".6"') for a in [i*math.pi/9 for i in range(18)])+mynt(540,1230,225,'?')+die(215,1420,62,5,3,1)+die(875,1420,62,2,6,3))
def astrolab():
    x,y=540,1270;o=C(x,y-292,27,'none',f'stroke="{GOLD}" stroke-width="10"')+P(f'M{x-76},{y-205}C{x-56},{y-258} {x-28},{y-246} {x},{y-272}C{x+28},{y-246} {x+56},{y-258} {x+76},{y-205}Z','url(#gold)')+C(x,y,226,'#8a5421')+C(x,y,219,'url(#gold)')+C(x,y,184,'#3d2b1a')
    o+=''.join(L(f'M{x+214*math.cos(a):.0f},{y+214*math.sin(a):.0f}L{x+(196 if i%5 else 190)*math.cos(a):.0f},{y+(196 if i%5 else 190)*math.sin(a):.0f}','#5a3617',3) for i,a in enumerate([i*math.pi/30 for i in range(60)]))
    r=C(0,0,176,'none','stroke="#f0c66e" stroke-width="11"')+C(0,-58,112,'none','stroke="#f0c66e" stroke-width="12"')+L('M-176,0H176M0,-176V176','#f0c66e',7)
    for i in range(11):
        a=i*.571+.3;q=[152,112,140,84,130][i%5];X,Y=math.cos(a)*q,math.sin(a)*q;r+=L(f'M{X*.7:.0f},{Y*.7:.0f}Q{X*.8-Y*.2:.0f},{Y*.8+X*.2:.0f} {X:.0f},{Y:.0f}','#f0c66e',6)+C(f'{X:.0f}',f'{Y:.0f}',7,IVORY)
    return flat(o+f'<g transform="translate({x},{y}) rotate(24)">{r}</g><g transform="translate({x},{y}) rotate(-35)">'+R(-202,-9,404,18,'#fbe3a6',7,'stroke="#8a5421" stroke-width="3"')+'</g>'+C(x,y,15,'#fff3d0')+''.join(spark(a,b,q) for a,b,q in [(205,1120,30),(880,1090,36),(250,1400,22),(850,1370,24)]))
def krafter():
    v=lambda j,c:L('M'+'L'.join(f'{q},{1250+j*150*max(0,min(1,(560-q)/420))**1.3+math.sin(q/34+(1.6 if j>0 else 0)*max(0,(560-q)/420))*36:.0f}' for q in range(40,562,8)),c,13)
    return space(glow(560,1250,150,'#fff3d0',.7)+v(-1,GOLD)+v(1,BLUE)+L('M'+'L'.join(f'{q},{1250+math.sin(q/34)*36:.0f}' for q in range(560,1044,8)),IVORY,20)+C(560,1236,60,'#fff3d0','filter="url(#b8)"')+C(560,1236,34,'#ffffff'))
def someone():
    P0=[(540,1055),(540,1125),(470,1150),(415,1240),(610,1150),(665,1240),(540,1275),(480,1395),(600,1395)]
    o=''.join(L(f'M{P0[a][0]},{P0[a][1]}L{P0[b][0]},{P0[b][1]}',GOLD,5) for a,b in [(0,1),(1,2),(2,3),(1,4),(4,5),(1,6),(6,7),(6,8)])+''.join(C(x,y,26,'#ffe2a0','opacity=".6" filter="url(#b8)"')+spark(x,y,34 if i==0 else 20) for i,(x,y) in enumerate(P0))
    gr=lambda y,h,c,n:''.join(P(f'M{x-9},{y}Q{x},{y-H*.6:.0f} {x+b:.0f},{y-H:.0f}Q{x+12},{y-H*.5:.0f} {x+11},{y}Z',c) for x,H,b in [(i*1100/n-10,h*random.uniform(.55,1),random.uniform(-30,46)) for i in range(n)])
    return space(glow(540,1210,200,'#7fa8e6',.5)+o+gr(1560,230,'#1d4a4a',64)+gr(1600,190,'#0f2c34',64)+R(0,1590,1080,330,'#0b1f29'),'#4f7fe0')
def elefant():
    c,d='#7d86a6','#5d6685'
    e=''.join(R(x,20,46,150,d if k else c,12) for x,k in [(-88,1),(24,1),(-140,0),(74,0)])+P('M-150,40C-180,-60 -130,-130 -20,-136C60,-140 130,-120 140,-40V60C60,90 -90,90 -150,40Z',c)+L('M-158,-20q-26,40 -18,90',c,10)+L('M196,-40C240,0 232,60 244,128',c,40)+P('M110,-130C170,-170 240,-130 232,-60C226,-10 170,10 130,-10Z',c)+L('M196,-8Q226,30 262,22',IVORY,13)+P('M120,-120C60,-130 44,-50 70,0C100,30 140,0 150,-50C152,-90 140,-116 120,-120Z','#939cbc',f'stroke="{d}" stroke-width="5"')+C(196,-78,7,'#0B1330')
    return flat(C(770,1085,62,'#dfe5f4')+glow(770,1085,110,'#cfdcff',.5)+f'<g transform="translate(480,1270) scale(1.25)">{e}</g>'+P('M700,1485C740,1400 880,1395 930,1485Z','#8a6a4a')+''.join(C(x,y,9,IVORY) for x,y in [(770,1432),(812,1418),(856,1434)]))
def tunnel():
    return space(''.join(f'<circle cx="540" cy="1250" r="{r}" fill="none" stroke="{[BLUE,GOLD][i%2]}" stroke-width="{6+i*5}" opacity="{.95-i*.12:.2f}"/>' for i,r in enumerate([70,108,156,214,284]))+glow(540,1250,120,'#fff3d0',.95)+C(540,1250,62,'#fff8e4','filter="url(#b8)"')+C(540,1250,38,'#ffffff'))
def drom():
    m=''.join(C(x,y,r,'#dfe5f4') for x,y,r in [(560,1120,62),(620,1070,76),(706,1064,80),(780,1114,64),(670,1146,86),(520,1232,20),(492,1272,12)])+R(590,1060,160,106,'url(#gold)',10,'stroke="#8a5421" stroke-width="5"')+L('M594,1064L670,1126L746,1064','#8a5421',6)
    b=L('M230,1270V1510M850,1360V1510','#8a5421',24)+R(230,1400,620,58,'#8a5421',10)+R(244,1356,592,56,IVORY,24)+R(262,1308,180,66,'#dfe5f4',28)+P('M440,1360C470,1276 680,1276 836,1346V1412H440Z','#3f5fa8','stroke="#2c4480" stroke-width="5"')+C(412,1312,38,'#c9b27a')
    return flat(C(260,1120,58,'#dfe5f4')+glow(260,1120,100,'#cfdcff',.5)+b+m)
def vordnad():
    o=''
    for i in range(520):
        r=24+i*.72;a=(i%3)*2.094+math.log(r)*2.3+random.uniform(-.45,.45);o+=C(round(540+math.cos(a)*r,1),round(1190+math.sin(a)*r*.5,1),5 if i%9==0 else 2.8,[IVORY,GOLD,BLUE][i%3],f'opacity="{.95-r/560:.2f}"')
    return space(o+glow(540,1190,80,'#fff3d0',.9)+P('M0,1530C300,1420 780,1420 1080,1530V1920H0Z','#0c1230')+C(540,1388,15,IVORY)+P('M515,1462V1432C515,1400 565,1400 565,1432V1462Z',IVORY))
def korsang():
    N=lambda x,y,z,c:f'<g transform="translate({x},{y}) scale({z})">'+L('M0,0V-110C30,-96 52,-80 44,-46',c,10)+f'<ellipse cx="-18" cy="4" rx="24" ry="17" fill="{c}" transform="rotate(-20 -18 4)"/></g>'
    Y=lambda x:1185+math.sin(x/170)*34
    o=''.join(L('M'+'L'.join(f'{x},{Y(x)+l*30:.0f}' for x in range(-40,1130,20)),IVORY,4,'opacity=".5"') for l in range(-2,3))
    o+=''.join(N(x,round(Y(x)+d),1.25,c) for x,d,c in [(150,0,GOLD),(300,-30,IVORY),(450,30,BLUE),(600,-15,GOLD),(750,15,IVORY),(900,-40,BLUE)])
    return flat(o+''.join(C(x,1350,42,c)+P(f'M{x-66},1510V1470C{x-66},1385 {x+66},1385 {x+66},1470V1510Z',c) for x,c in [(240,GOLD),(390,IVORY),(540,BLUE),(690,'#d98a7a'),(840,'#7fd0a0')]))
def vagskal():
    v=''.join(L(d,c,w,e) for d,c,w,e in [('M540,1560V1330','#c9b27a',88,''),('M540,1340C540,1200 320,1230 230,1060','#c9b27a',66,''),('M540,1340C540,1200 760,1230 850,1060','#c9b27a',66,''),('M540,1560V1330C540,1200 320,1230 230,1060M540,1330C540,1200 760,1230 850,1060','#7a5a2c',6,'stroke-dasharray="26 26"')])
    return flat(glow(230,1040,120,'#ffb95a',.6)+glow(850,1040,120,'#7fa8e6',.7)+v+''.join(C(x,1040,62,c,'stroke="#0B1330" stroke-width="6"')+f'<text x="{x}" y="1066" text-anchor="middle" font-family="S" font-size="80" fill="#0B1330">?</text>' for x,c in [(230,GOLD),(850,BLUE)])+C(540,1392,30,IVORY)+P('M492,1510V1470C492,1412 588,1412 588,1470V1510Z',IVORY))
def medvetande():
    return space(glow(540,1230,260,'#ffb95a',.55)+''.join(f'<circle cx="540" cy="1265" r="{r}" fill="none" stroke="{c}" stroke-width="5" opacity="{o}"/>' for r,c,o in [(262,GOLD,.7),(294,IVORY,.45),(326,BLUE,.35)])+P('M400,1460V1200C400,1010 680,1010 680,1200V1460Z','url(#door)','stroke="#8a5421" stroke-width="18"')+C(540,1278,40,'#5a3617')+P('M474,1452V1400C474,1306 606,1306 606,1400V1452Z','#5a3617')+''.join(spark(x,y,r) for x,y,r in [(200,1080,26),(880,1070,32),(170,1400,20),(905,1400,22)]))
def placebo():
    k='transform="translate(540,1240) rotate(-20)"'
    return flat(f'<g {k}>'+P('M-90,-110H-270A110,110 0 0 0 -270,110H-90Z','#d9705e','stroke="#7a3026" stroke-width="8"')+L('M-270,-66H-130','#ffffff',18,'opacity=".5"')+P('M90,-110H270A110,110 0 0 1 270,110H90Z',IVORY,'stroke="#a99f88" stroke-width="8"')+'</g>'+glow(540,1240,90,'#ffe2a0',.9)+P('M540,1300C430,1215 470,1150 540,1195C610,1150 650,1215 540,1300Z','#e88a78')+''.join(spark(x,y,r,'#fff3d0') for x,y,r in [(520,1090,24),(590,1040,18),(480,1010,14)]))
def husansikte():
    w=lambda x:R(x,1190,120,104,'#ffd98c',8,'stroke="#5a3617" stroke-width="12"')+L(f'M{x+60},1190V1294M{x},1242H{x+120}','#5a3617',8)
    return flat(glow(540,1240,200)+R(690,1000,64,170,'#6a4f5a',4)+R(330,1130,420,350,'#c98a5a',4,'stroke="#5a3617" stroke-width="10"')+P('M270,1140L540,950L810,1140Z','#7a3f34','stroke="#4a221c" stroke-width="10"')+w(380)+w(580)+P('M490,1480V1395C490,1330 590,1330 590,1395V1480Z','#5a2f1c','stroke="#3a1c10" stroke-width="8"')+C(570,1420,7,GOLD)+''.join(C(x,y,r,'#dfe5f4','opacity=".85"') for x,y,r in [(170,1080,36),(215,1055,46),(265,1080,36),(850,1040,30),(892,1018,40),(936,1040,30)]))
def trebord():
    t=lambda x,y,m,r=135:C(x,y,r,'#dfe5f4')+C(x,y,r-7,'none','stroke="#8f9cc4" stroke-width="5"')+C(x,y,r*.74,'none','stroke="#aab4d4" stroke-width="4"')+m
    mz=f'<g transform="translate(215,1290) rotate(8)">'+R(-76,-76,152,152,'#ecd9a8',12,'stroke="#b98a4a" stroke-width="6"')+''.join(C(-57+i*23,-57+j*23,3,'#8a5a2a') for i in range(6) for j in range(6))+''.join(C(a,b,q,'#a8672c','opacity=".55"') for a,b,q in [(-38,-30,14),(24,-46,10),(42,18,14),(-16,36,15)])+'</g>'
    eg=''.join(f'<g transform="translate({x},{y}) rotate({r}) scale(.68)">'+P('M0,-90C50,-90 72,-10 70,22C66,70 30,86 0,86C-30,86 -66,70 -70,22C-72,-10 -50,-90 0,-90Z',c,'stroke="#3a2040" stroke-width="5"')+L('M-66,0Q-33,-26 0,0T66,0M-70,30Q-35,4 0,30T70,30','#f8e2a8',7)+'</g>' for x,y,r,c in [(503,1225,-14,'#c8553f'),(577,1230,14,'#4f7fb0')])
    da=''.join(f'<ellipse cx="{865+a}" cy="{1292+b}" rx="36" ry="21" fill="#7a3f1e" stroke="#4a220e" stroke-width="4" transform="rotate({r} {865+a} {1292+b})"/>' for a,b,r in [(-44,20,22),(2,32,-12),(46,16,18),(-24,-18,-16),(28,-20,12),(0,-50,6)])
    return flat(t(215,1290,mz)+t(540,1225,eg)+t(865,1290,da)+''.join(glow(x,1455,45,'#ffb95a',.8)+R(x-10,1470,20,54,IVORY,4)+P(f'M{x},1410C{x+20},1440 {x+15},1466 {x},1468C{x-15},1466 {x-20},1440 {x},1410Z','#ffd98c') for x in (378,702)))
def hanukia():
    o=''
    for i in range(1,5):
        o+=L(f'M{540-i*82},1190V1225C{540-i*82},{1270+i*26} {540-i*42},{1275+i*36} 540,{1275+i*36}C{540+i*42},{1275+i*36} {540+i*82},{1270+i*26} {540+i*82},1225V1190',GOLD,18)
    o+=L('M540,1160V1490',GOLD,24)+P('M400,1520H680L640,1478H440Z','url(#gold)')
    for i in range(-4,5):
        x,y=540+i*82,1150 if i==0 else 1184
        o+=R(x-26,y,52,18,'#f3cf7f',6)+R(x-11,y-84,22,82,IVORY if i%2 else '#9cc0f0',4)+C(x,y-120,44,'#ffb95a','opacity=".6" filter="url(#b8)"')+P(f'M{x},{y-158}C{x+24},{y-122} {x+17},{y-88} {x},{y-86}C{x-17},{y-88} {x-24},{y-122} {x},{y-158}Z','#ffd98c')+P(f'M{x},{y-130}C{x+11},{y-112} {x+8},{y-92} {x},{y-91}C{x-8},{y-92} {x-11},{y-112} {x},{y-130}Z','#fffaf0')
    return flat(o)
def tomvag():
    w=lambda y:2+(y-1250)/55
    bk=lambda x,y,z,c,k:f'<g transform="translate({x},{y}) scale({z})">'+''.join(C(a,0,52,'none',f'stroke="{IVORY}" stroke-width="9"') for a in (-78,78))+L('M-78,0L-34,-82L48,-86L0,0ZM-34,-82L0,0M78,0L44,-112H74',c,11)+L('M-56,-98H-14','#8a5421',14)+L('M-32,-118L18,-56L10,10',k,18)+L('M-34,-112L0,-186',k,40)+L('M4,-176L62,-118',k,15)+C(14,-236,31,k)+P('M-18,-242A32,32 0 0 1 46,-242Z',c)+'</g>'
    return glow(540,1210,330)+''.join(R(i*96-30,1120-((i*53)%90),84,260,'#141c42',3) for i in range(12))+P('M-20,1250H1100V1920H-20Z','#161e40')+P('M505,1250H575L1180,1920H-100Z','#2b3561')+L('M505,1250L-100,1920M575,1250L1180,1920','#cfd8ee',7)+''.join(P(f'M{540-w(a):.0f},{a:.0f}H{540+w(a):.0f}L{540+w(b):.0f},{b:.0f}H{540-w(b):.0f}Z',IVORY,'opacity=".85"') for a,b in [(1250+(i/7)**2*670,1250+((i+.55)/7)**2*670) for i in range(7)])+bk(330,1470,1.2,GOLD,IVORY)+bk(760,1410,.9,BLUE,'#f0cfa0')
def fanus():
    return flat(moon(250,1150,88,'#fff0c8')+spark(330,1080,30)+spark(850,1120,36,'#ffe2a0')+spark(770,1040,20)+glow(590,1290,220,'#ffb95a',.8)+f'<g transform="translate(590,1310) scale(1.35)">'+C(0,-158,16,'none',f'stroke="{GOLD}" stroke-width="7"')+P('M-44,-88C-40,-126 -14,-132 0,-146C14,-132 40,-126 44,-88Z','url(#gold)')+P('M-52,-86H52L78,40L48,96H-48L-78,40Z','#ffe3a0','stroke="#8a5421" stroke-width="7"')+P('M-52,-86H-26L-39,40L-44,96H-48L-78,40Z','#4f8f9c')+P('M52,-86H26L39,40L44,96H48L78,40Z','#4f8f9c')+L('M-26,-86L-39,40L-23,96M26,-86L39,40L23,96M-66,-20H66M-78,40H78','#8a5421',6)+P('M0,-40C24,-4 17,28 0,30C-17,28 -24,-4 0,-40Z','#ff9a3c')+R(-60,94,120,20,GOLD,6,'stroke="#8a5421" stroke-width="5"')+'</g>')
def hangmatta():
    tr=lambda x:L(f'M{x},1500C{x-10},1380 {x+10},1260 {x},1130','#6b4420',40)+''.join(C(x+a,b,r,c) for a,b,r,c in [(-72,1120,82,'#2f6a50'),(72,1120,84,'#2f6a50'),(0,1060,104,'#3f8a62')])
    return flat(tr(170)+tr(910)+L('M172,1290Q350,1390 540,1400T908,1290M172,1290Q350,1460 540,1482T908,1290','#c9b27a',7)+P('M300,1352Q540,1470 780,1352Q680,1512 540,1516T300,1352Z','#d9705e','stroke="#8a3a2c" stroke-width="7"')+''.join(L(f'M{540+a},{1412-abs(a)*.14}L{540+a*.9},{1502-abs(a)*.26}',IVORY,9) for a in (-105,-35,35,105))+moon(540,1180,70,'#fff0c8')+spark(650,1120,22))
AVSNITT={
 '01':('One Family','3 religions, 1 album',album,ALL),'02':('Adam & Eve','1 garden, 3 readings',garden,ALL),'03':('Noah','1 flood, 3 books',ark,ALL),
 '04':('Abraham','1 man, 3 religions',lambda:desert(TENT),ALL),'05':('Moses','Same sea, same law',moses,ALL),'06':('David &|Solomon','2 kings, 3 books',kings,ALL),
 '07':('The Recap','6 stories in one',recap,ALL),'08':('Mary &|Jesus','Who is he?',manger,ALL),'09':('Muhammad','The last prophet?',cave,ALL),
 '10':('The End|of Days','How does it end?',hour,ALL),'11':('Prayer','3 ways, 1 last word',arches,ALL),'12':('Fasting','Why 40 days?',plate,ALL),
 '13':('Jerusalem','1 hill, 3 stories',city,ALL),'14':('Angels &|Demons','Who is Satan?',wings,ALL),'15':('Women of|the Book','4 women, 3 traditions',lamps4,ALL),
 '16':('Food','Kosher, halal or anything?',food,ALL),'17':('Pilgrimage','3 faiths, 3 journeys',roads,ALL),'18':('Christmas|Eve','Why the 24th?',xmas,ALL),
 '19':('A Copy|of Horus?','Checking the claim',horus,ALL),'20':('Horus','Older than Moses',pyramid,ALL),
 '21':('Judaism','The family tree',tree1(GOLD),(0,)),'22':('Christianity','The family tree',tree1(IVORY),(1,)),'23':('Islam','The family tree',tree1(BLUE),(2,)),
 '24':('Three Trees','1 shared root',tree3,ALL),'25':('The Family|Quarrel','A theory',quarrel,ALL),
 'E18':('Einstein’s|God','Did Albert believe?',einstein,ALL),
 'E17':('Creation','6 days or 13.8 billion years?',skapelse,ALL),'E19':('The Flood','What do the rocks say?',syndaflod,ALL),'E20':('The|Covenant','Why circumcision?',forbund,ALL),
 'E21':('3 Calendars','What year is it?',kalendrar,ALL),'E22':('The House|of Light','Islam’s golden age of science',ljushus,ALL),
 'E23':('Galileo','Faith against science?',teleskop,ALL),'E24':('The Oldest|Pages','How old are the books?',sidor,ALL),'E25':('The Praying|Brain','What happens inside?',bon,ALL),
 'E26':('After Death','3 answers and 1 question',portar,ALL),'E27':('Before the|Big Bang','Is there a before?',fore,ALL),
 'E28':('Let There|Be Light','The first light in the universe',urljus,ALL),'E29':('Stardust','Are we made of dust?',stoft,ALL),
 'E30':('Something|or Nothing?','The oldest question',varfor,ALL),'E31':('Fine-Tuned','Luck, law or design?',rattar,ALL),
 'E32':('The Age|of the Earth','From 6,000 to 4.5 billion',jordalder,ALL),
 'E33':('The First|Cell','How did life start?',forstacell,ALL),'E34':('Darwin','Did he kill God?',darwin,ALL),
 'E35':('Mitochondrial|Eve','Not the Eve you think',mito,ALL),'E36':('Other|Creations','Babylon, Egypt, Greece',myter,ALL),
 'E37':('Cain|and Abel','The first murder',broder,ALL),
 'E38':('Ishmael|and Isaac','2 sons, 1 father',tvasoner,ALL),'E39':('Hagar','The woman in the desert',kallan,ALL),
 'E40':('Joseph','The dreamer in 3 books',drommare,ALL),'E41':('Job','Why do good people suffer?',hiob,ALL),
 'E42':('Jonah','The man and the fish',jona,ALL),
 'E43':('Elijah','The guest who never died',elia,ALL),'E44':('John the|Baptist','1 prophet, 3 faiths',dopare,(1,2,3)),
 'E45':('Enoch|and Idris','The man who vanished',trappa,ALL),'E46':('The Queen|of Sheba','Who was she?',karavan,ALL),
 'E47':('The Exodus','What do we know?',spar,ALL),
 'E48':('The Walls|of Jericho','Did they fall?',mur,ALL),'E49':('King David','The stone with his name',davidsten,ALL),
 'E50':('The Ark of|the Covenant','Where did it go?',arken,ALL),'E51':('The Tower|of Babel','Was there a real one?',babel,ALL),
 'E52':('Sodom','A city under the salt?',sodom,ALL),
 'E53':('Pontius|Pilate','The stone that names him',pilatus,(1,2)),'E54':('The Shroud|of Turin','What did carbon-14 say?',svepning,ALL),
 'E55':('Noah’s Ark','Why do we keep looking?',letaark,ALL),'E56':('Petra|and Mecca','Reading old maps',kartor,ALL),
 'E57':('Newton','The secret theologian',newton,ALL),
 'E58':('Genetic|Adam','The father of us all?',genadam,ALL),'E59':('Maimonides','Doctor, rabbi, philosopher',labyrint,ALL),
 'E60':('Avicenna','The book that taught medicine',kanon,ALL),'E61':('Averroes','Can faith and reason agree?',tvaljus,ALL),
 'E62':('Mendel','The monk who found genetics',artskida,ALL),
 'E63':('Kepler','Reading God’s geometry',soliden,ALL),'E64':('Al-Khwarizmi','The man behind the algorithm',algoritm,ALL),
 'E65':('Pascal','Should you bet on God?',insats,ALL),'E66':('Al-Ijliyya','The astrolabe maker',astrolab,ALL),
 'E67':('Abdus|Salam','Faith and a Nobel Prize',krafter,ALL),
 'E68':('Why Do We|Believe?','The psychology of faith',someone,ALL),'E69':('Do Animals|Mourn?','The roots of ritual',elefant,ALL),
 'E70':('Near-Death','What do people see?',tunnel,ALL),'E71':('Dreams','Messages or memory?',drom,ALL),
 'E72':('Awe','What the stars do to your brain',vordnad,ALL),
 'E73':('Singing|Together','Why it bonds us',korsang,ALL),'E74':('Free Will','Are you choosing this?',vagskal,ALL),
 'E75':('Conscious-|ness','The hard problem',medvetande,ALL),'E76':('Placebo','When belief changes the body',placebo,ALL),
 'E77':('Pareidolia','Faces in the clouds',husansikte,ALL),
 'E78':('Passover,|Easter, Eid','3 feasts of freedom?',trebord,ALL),'E79':('Hanukkah','The light that lasted',hanukia,ALL),
 'E80':('Yom Kippur','The day everything stops',tomvag,ALL),'E81':('Laylat|al-Qadr','The night of power',fanus,ALL),
 'E82':('Sabbath','Who invented the weekend?',hangmatta,ALL),
 'Q1':('The Dice','Is the world decided?',dice,()),'Q2':('Entanglement','Far apart, still one?',entangle,()),'Q3':('Uncertainty','Can we know it all?',lens,()),
 'Q4':('Quantum|Computers','Many things at once',chip,()),'Q5':('The Moment|We Look','The measurement problem',look,()),'Q6':('Quantum|Biology','Does life use it?',leaf,()),
 'Q7':('Light','What is it, really?',light,()),'Q8':('Atoms',"Why can't you walk through walls?",wall,()),
}
def svg(key):
    title,sub,motif,rel=AVSNITT[key];random.seed(key);rows=title.split('|');y0=540 if len(rows)==1 else 442
    t=''.join(f'<text class="t" x="540" y="{y0+i*188}" font-family="S" font-size="{258 if len(rows)==1 else 200}" fill="url(#gold)" filter="url(#ts)">{html.escape(r)}</text>' for i,r in enumerate(rows))
    y=y0+(len(rows)-1)*188+(26 if set(rows[-1])&set('gjpqyQ') else 0)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{DEFS}<rect width="1080" height="1920" fill="url(#sky)"/><path d="M-100,1300L1180,330" stroke="#5a6fb0" stroke-width="190" opacity=".26" filter="url(#b120)"/>{stars()}{motif()}<g text-anchor="middle">{t}<path d="M440,{y+66}H640" stroke="{GOLD}" stroke-width="3" opacity=".8"/><text class="s" x="540" y="{y+162}" font-family="O" font-size="82" fill="{IVORY}" filter="url(#ts)">{html.escape(sub)}</text></g>{faiths(y+252,rel) if rel else ""}<rect width="1080" height="1920" filter="url(#gr)" opacity=".09"/></svg>'
FIT="""()=>{let m=null;const f=(e,w)=>{const l=e.getComputedTextLength();const s=parseFloat(e.getAttribute('font-size'));return l>w?s*w/l:s};
const T=[...document.querySelectorAll('.t')];m=Math.min(...T.map(e=>f(e,920)));T.forEach(e=>e.setAttribute('font-size',m));document.querySelectorAll('.s').forEach(e=>e.setAttribute('font-size',f(e,880)))}"""
async def go(keys):
    import os;os.makedirs('omslag',exist_ok=True)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1080,'height':1920})
        for k in keys:
            await pg.set_content(f"<style>@font-face{{font-family:S;src:url(data:font/woff2;base64,{b('S.woff2')})}}@font-face{{font-family:O;src:url(data:font/woff2;base64,{b('outfit-latin-600-normal.woff2')})}}body{{margin:0}}svg{{display:block}}</style>"+svg(k))
            await pg.evaluate('document.fonts.ready');await pg.evaluate(FIT);await pg.screenshot(path=f'omslag/{k}.jpg',type='jpeg',quality=93)
        await br.close()
if __name__=='__main__':asyncio.run(go(sys.argv[1:] or list(AVSNITT)))
