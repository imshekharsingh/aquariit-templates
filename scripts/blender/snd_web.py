import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
sr=48000; D=138/24; n=int(sr*D); L=np.zeros(n+sr); R=np.zeros(n+sr); rng=np.random.default_rng(3)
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

def sw(d,a,b,p=.55): return noise(d,a,b,([0,p,1],[0,1,0]))
def clack(b=1.,w=1.): # a thick acrylic tile landing on glass
    x=modes([620*b,1330*b,2480*b,4100*b,6900*b],[.045,.03,.018,.01,.005],[.8*w,.55,.4,.25,.15],.4); x[:900]+=bp(rng.normal(size=900),1500,12000)*np.exp(-np.arange(900)/90)*.8
    return x+modes([140*b,205*b],[.05,.04],[.8*w,.5*w],.4)
def pop(f): 
    q=np.arange(int(.09*sr))/sr; return np.sin(2*np.pi*np.cumsum(f*(1+1.6*q/.09))/sr)*np.exp(-q/.022)
put(sw(1.25,250,1500),.38,.16,-.2); put(sw(1.1,1500,6000),.5,.035,.25)
for i,(q,f) in enumerate(((.52,420),(.62,520),(.72,640))): put(pop(f),q,.20,-.2+.2*i)
# china trembles on its saucer as the card lifts
for q,g in((.93,.05),(1.02,.035),(1.09,.025),(4.03,.07),(4.09,.035)): put(modes([3120,4870,7350],[.05,.035,.02],[.5,.35,.2],.35),q,g,.15)
put(sw(.75,350,2200),1.92,.12,.3); put(sw(.6,250,1500,.8),2.75,.11)
put(clack(.92,.8),3.26,.34,-.1); put(clack(1.25,.6),3.42,.62,.05); put(tick(1.1),3.45,.12); put(clack(.74,1.1),4.02,.5,0)
put(click(.9,.8),4.45,.42); put(sw(.42,500,3000),4.5,.10); put(clack(1.3,.5),4.95,.3)
def note(f,d=2.6):
    q=np.arange(int(d*sr))/sr; return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*(1.6+1.1*k)) for k,a in((1,1),(2,.3),(3,.10),(5.4,.05)))*np.minimum(1,q/.004)
for q,f,g in((3.42,392,.07),(4.02,493.9,.07),(4.95,587.3,.10),(5.05,784,.10),(4.95,196,.08)): put(note(f),q,g,(f-500)/900)
q=np.arange(n)/sr; bed=sum(np.sin(2*np.pi*f*q+p)*a for f,p,a in((98,0,1),(146.8,1,.6),(196,2,.35))); put(bed*np.interp(q,[0,.3,1.5,3.2,5,D],[.3,.4,.8,.8,.7,0]),0,.02)
put(bp(rng.normal(size=n),150,2500),0,.004,-.3); put(bp(rng.normal(size=n),150,2500),0,.004,.3)
for q0,f in((.15,3300),(.27,3700),(2.55,3500),(2.66,3150)): # a bird outside the window
    q=np.arange(int(.09*sr))/sr; put(np.sin(2*np.pi*np.cumsum(f+500*np.sin(q*70))/sr)*np.sin(np.pi*q/.09),q0,.010,.6)
# small wooden room
ir=rng.normal(size=(2,int(.55*sr)))*np.exp(-np.arange(int(.55*sr))/sr/.11); 
for q in ir: q[:int(.006*sr)]=0
S=np.stack([L,R]); wet=np.stack([sg.fftconvolve(S[i],bp(ir[i],250,6000))[:len(L)] for i in(0,1)]); S=(S+wet*.022)[:,:n]
S*=np.interp(np.arange(n)/sr,[0,D-.35,D],[1,1,0]); S=np.tanh(S*1.6)/1.6; S*=.84/np.abs(S).max()
wf.write('web.wav',sr,(S.T*32767).astype('int16'))
