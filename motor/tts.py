import json,sys,os,warnings,re,numpy as np,soundfile as sf;warnings.filterwarnings('ignore')
from kokoro_onnx import Kokoro
M=os.path.dirname(os.path.abspath(__file__));T=os.environ.get('ROST','/tmp/rost')+'/';O=f'{M}/{sys.argv[1]}/';sr=24000
k=Kokoro(T+'kokoro-v1.0.onnx',T+'voices-v1.0.bin');S=json.load(open(O+'script.json'));SAY=S.get('say',{})
t=.5;au=[np.zeros(int(sr*t),np.float32)];sc=[]
def add(a):
    global t;au.append(a.astype(np.float32));t+=len(a)/sr
for s in S['scenes']:
    st=t;L=[]
    for l in s['lines']:
        x=l
        for a,b in SAY.items():x=x.replace(a,b)
        a,_=k.create(x,voice='bm_george',speed=S.get('speed',1.05),lang='en-gb');n=np.where(abs(a)>.01)[0];a=a[max(0,n[0]-300):n[-1]+900]
        L.append({'t':round(t,2),'e':round(t+len(a)/sr,2),'x':l});add(a);add(np.zeros(int(sr*(.22 if l[-1]==',' else .34))))
    add(np.zeros(int(sr*.35)));sc.append({'key':s['key'],'s':round(st,2),'e':round(t,2),'l':L})
add(np.zeros(int(sr*2.4)));sc[-1]['e']=round(t,2);v=np.concatenate(au);n=len(v);q=np.arange(n)/sr
CH=[(110,[220,261.63,329.63]),(87.31,[174.61,220,261.63]),(65.41,[130.81,164.81,196]),(98,[196,246.94,293.66])];m=np.zeros(n);D=6.
for i in range(int(q[-1]//D)+1):
    a=int(i*D*sr);b=min(n,int((i*D+D+.8)*sr));z=q[a:b]-i*D;e=np.minimum(1,z/.8)*np.clip((D+.8-z)/.8,0,1);r,tr=CH[i%4]
    m[a:b]+=e*(.8*np.sin(2*np.pi*r*z)+sum(np.sin(2*np.pi*f*z)+.18*np.sin(4*np.pi*f*z) for f in tr))
    for j in range(12): # stilla plock
        p=a+int(j*.5*sr);w=np.arange(min(int(.9*sr),max(0,n-p)))/sr;m[p:p+len(w)]+=.55*np.sin(2*np.pi*tr[(j*2)%3]*2*w)*np.exp(-5*w)
ac=np.abs(v)>.02;v*=.13/np.sqrt((v[ac]**2).mean());m*=.02/np.sqrt((m**2).mean());m*=np.minimum(1,q/1.)*np.clip((q[-1]-q)/2,0,1)
x=v+m;x*=min(1,.89/abs(x).max());sf.write(O+'mix.wav',x.astype(np.float32),sr)
open(O+'tl.js','w').write('window.TL='+json.dumps({'total':round(n/sr,2),'sc':sc})+';')
for s in sc:print(s['key'],s['s'],s['e'])
print('total',n/sr)
