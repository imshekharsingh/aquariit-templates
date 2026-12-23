import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
sr=48000; D=140/24; n=int(sr*D); L=np.zeros(n+sr); R=np.zeros(n+sr); rng=np.random.default_rng(3)
def put(x,t,g=1.,pan=0.):
    i=int(t*sr); m=min(len(x),len(L)-i); L[i:i+m]+=x[:m]*g*np.cos((pan+1)*np.pi/4)*1.2; R[i:i+m]+=x[:m]*g*np.sin((pan+1)*np.pi/4)*1.2
def bp(x,a,b): return sg.sosfilt(sg.butter(2,[a,b],'band',fs=sr,output='sos'),x)
def modes(fs,ds,gs,d=.35):
    t=np.arange(int(d*sr))/sr; return sum(g*np.sin(2*np.pi*f*t+rng.uniform(0,6))*np.exp(-t/k) for f,k,g in zip(fs,ds,gs))
def click(b=1.,body=1.):
    t=np.arange(int(.05*sr))/sr; x=modes([2150*b,3380*b,5210*b,7800*b,11200],[.012,.009,.006,.004,.002],[.5,.45,.35,.2,.12])
    y=modes([310*body,640*body,1180*body],[.028,.018,.012],[.7,.4,.3]); x=x+y; x[:len(t)]+=bp(rng.normal(size=len(t)),1500,14000)*np.exp(-t/.0022)*.9; return x
def tick(b=1.): return modes([3900*b,6200*b,9100*b],[.006,.004,.003],[.4,.3,.2],.08)
def noise(d,a,b,env): x=bp(rng.normal(size=int(d*sr)),a,b); return x*np.interp(np.linspace(0,1,len(x)),*env)
def spring(d,f0,f1,g=1.):  # metal coil singing as it is squeezed
    t=np.arange(int(d*sr))/sr; f=np.linspace(f0,f1,len(t)); p=2*np.pi*np.cumsum(f)/sr; e=np.sin(np.pi*np.linspace(0,1,len(t)))**.7
    return g*e*(.35*np.sin(p)+.25*np.sin(2.76*p)+.15*np.sin(5.4*p))*(1+.5*bp(rng.normal(size=len(t)),20,90))
def press(t0,d,out):
    put(noise(d,900,5200,([0,.15,.9,1],[0,.35,1,0])),t0,.05); put(spring(d,520,760),t0,.035)
    for k in range(5): put(tick(1+.06*k),t0+d*(.2+.15*k),.03+.012*k)
    put(click(1.08,1.1),t0+d*.93,.38); put(click(.86,.8),t0+d+.07+.095,.62 if out else .75,.05)
    if not out: put(modes([1240,2010,3420],[.09,.06,.04],[.4,.25,.15],.5),t0+d+.165,.13)
press(.12,.36,True); press(1.50,.22,False); press(2.02,.36,True)
put(noise(.95,180,900,([0,.5,1],[0,1,0])),.70,.17,-.2); put(noise(.7,300,2400,([0,.6,1],[0,1,0])),.80,.045,.2)
put(noise(.5,200,900,([0,.6,1],[0,1,0])),2.5,.07); put(modes([165,420,980],[.03,.02,.01],[.9,.4,.2]),2.985,.42)
# pen on paper: grain follows the speed of the stroke
import hello; XY,_=hello.path(1200); import ast
curv=np.gradient(np.unwrap(np.arctan2(np.gradient(XY[:,1]),np.gradient(XY[:,0])))); sp=1/(1+14*np.abs(curv)); sp=np.convolve(np.pad(sp,20,'edge'),np.ones(41)/41,'valid')[:1200]; ct=np.r_[0,np.cumsum(1/sp)][:1200]; ct/=ct[-1]
W=1.94; m=int(W*sr); u=np.linspace(0,1,m); v=np.interp(np.interp(u,ct,np.linspace(0,1,1200)),np.linspace(0,1,1200),sp/sp.max()); v=np.clip((v-.12)/.88,0,1); v*=np.interp(u,[0,.03,.95,1],[0,1,1,0])
x=rng.normal(size=m); g=bp(x,1800,7500)*.7+bp(x,350,1100)*1.0; g*=(1+.6*bp(rng.normal(size=m),15,120)*3); put(g*v**1.1,2.98,.17,-.1)
put(tick(.8),4.93,.05)
# warm felt-piano notes and a low bed
def note(f,d=3.2):
    t=np.arange(int(d*sr))/sr; return sum(a*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.8*k)) for k,a in((1,1),(2,.38),(3,.14),(4,.05)))*np.minimum(1,t/.008)
for t,f,g in((2.98,146.83,.10),(2.98,220,.07),(3.42,293.66,.07),(3.86,369.99,.075),(4.30,440,.07),(4.74,587.33,.08),(4.92,146.83,.09)): put(note(f),t,g,(f-300)/900)
t=np.arange(n)/sr; bed=sum(np.sin(2*np.pi*f*t+p)*a for f,p,a in((73.4,0,1),(110.2,1,.6),(146.6,2,.35))); put(bed*np.interp(t,[0,.2,1.2,3,5.2,D],[.4,.5,.55,.9,1,0]),0,.022)
put(bp(rng.normal(size=n),120,1800),0,.0035,-.3); put(bp(rng.normal(size=n),120,1800),0,.0035,.3)
# small wooden room
ir=rng.normal(size=(2,int(.55*sr)))*np.exp(-np.arange(int(.55*sr))/sr/.11); 
for q in ir: q[:int(.006*sr)]=0
S=np.stack([L,R]); wet=np.stack([sg.fftconvolve(S[i],bp(ir[i],250,6000))[:len(L)] for i in(0,1)]); S=(S+wet*.022)[:,:n]
S*=np.interp(np.arange(n)/sr,[0,D-.35,D],[1,1,0]); S=np.tanh(S*1.6)/1.6; S*=.84/np.abs(S).max()
wf.write('pen.wav',sr,(S.T*32767).astype('int16'))
