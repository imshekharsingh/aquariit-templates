"""Sound for paytap.py: voice, the objects' own sounds and a very quiet room; no music bed.
    python snd_paytap.py <narration.wav> <out.flac>"""
import subprocess, sys, numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
sr=48000; D=406/24; n=round(sr*D); L=np.zeros(n+sr); R=np.zeros(n+sr); rng=np.random.default_rng(3)
def put(x,t,g=1.,pan=0.):
    i=max(0,int(t*sr)); m=min(len(x),len(L)-i); L[i:i+m]+=x[:m]*g*np.cos((pan+1)*np.pi/4)*1.2; R[i:i+m]+=x[:m]*g*np.sin((pan+1)*np.pi/4)*1.2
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
def sw(d,a,b,p=.55): return noise(d,a,b,([0,p,1],[0,1,0]))
def clack(b=1.,w=1.): # a thick acrylic tile landing on glass
    x=modes([620*b,1330*b,2480*b,4100*b,6900*b],[.045,.03,.018,.01,.005],[.8*w,.55,.4,.25,.15],.4); x[:900]+=bp(rng.normal(size=900),1500,12000)*np.exp(-np.arange(900)/90)*.8
    return x+modes([140*b,205*b],[.05,.04],[.8*w,.5*w],.4)
def pop(f): 
    q=np.arange(int(.09*sr))/sr; return np.sin(2*np.pi*np.cumsum(f*(1+1.6*q/.09))/sr)*np.exp(-q/.022)
def note(f,d=2.6):
    q=np.arange(int(d*sr))/sr; return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*(1.6+1.1*k)) for k,a in((1,1),(2,.3),(3,.10),(5.4,.05)))*np.minimum(1,q/.004)
def add(*x): return sum(np.pad(q,(0,max(map(len,x))-len(q))) for q in x)
def dull(b=1.): return add(modes([170*b,265*b,410*b],[.035,.025,.015],[1.,.6,.25],.25),.25*tick(.5))          # a tap that nothing answers
def glass(b=1.): return add(modes([1480*b,2790*b,4630*b,6900*b],[.10,.06,.035,.02],[.6,.4,.25,.12],.6),.6*dull(1.5))   # a tap stopped by the banner
# the same moments as in paytap.py
for i,t in enumerate((0,.55,1.12,2.0)): put(dull(1-.03*i),t+.01,.5)
put(noise(.7,2500,9000,([0,.4,1],[0,1,0])),2.68,.045,.2); put(sum(modes([f],[.35],[.3],.9) for f in(1318,1976,2637)),2.76,.07,.2)     # the banner catches the light
put(sw(1.1,220,1500),3.14,.17,-.1); put(sw(.9,1500,6000),3.3,.035,.25)
for q,g in((3.8,.045),(3.9,.035),(4.0,.02)): put(modes([3120,4870,7350],[.05,.035,.02],[.5,.35,.2],.35),q,g,-.3)            # the cup trembles
for i,t in enumerate((7.75,8.4,9.02)): put(glass(1+.05*i),t,.20 if i<2 else .13,.15)
put(sw(.75,300,2200),9.7,.13,-.2); put(clack(.9,.9),10.4,.26,-.1)
put(sw(.42,600,3600),10.65,.08,.4); put(clack(1.3,.7),11.05,.42,.1); put(note(392),11.05,.05)
put(noise(.95,1800,9500,([0,.75,1],[.15,1,0])),12.5,.075); put(sum(modes([f],[.12],[.3],.5) for f in(2093,2637,3136)),13.3,.06,.2)       # the banner goes
put(click(.9,.9),14.43,.2); put(sw(.42,500,3000),14.6,.05); put(clack(1.25,.6),15.18,.24)
for q,f,g in((15.2,392,.07),(15.2,587.3,.09),(15.29,784,.10),(15.2,196,.07)): put(note(f),q,g,(f-500)/900)
put(bp(rng.normal(size=n),150,2500),0,.005,-.3); put(bp(rng.normal(size=n),150,2500),0,.005,.3)
ir=rng.normal(size=(2,int(.5*sr)))*np.exp(-np.arange(int(.5*sr))/sr/.10); ir[:,:int(.006*sr)]=0
S=np.stack([L,R]); S=(S+np.stack([sg.fftconvolve(S[i],bp(ir[i],250,6000))[:len(L)] for i in(0,1)])*.022)[:,:n]
_,v=wf.read(sys.argv[1]); v=v.astype(float).T/32768; v=np.pad(v,((0,0),(0,max(0,n-v.shape[1]))))[:,:n]
env=sg.sosfiltfilt(sg.butter(1,6,fs=sr,output='sos'),np.abs(v).mean(0)); S*=1-.45*np.clip(env/.04,0,1)                      # the objects step back under the words
S=S*1.0+v*(.16/np.sqrt((v[np.abs(v)>.02]**2).mean())); S*=np.interp(np.arange(n)/sr,[0,D-.4,D],[1,1,0]); S=np.tanh(S*1.15)/1.15
S=np.clip(S*.8/np.abs(S).max(),-1,1).T.astype(np.float32)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-af','volume=2dB,alimiter=limit=.72:attack=3:release=60:level=false','-c:a','flac','-sample_fmt','s32',sys.argv[2]],input=S.tobytes(),check=True)
