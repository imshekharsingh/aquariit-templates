"""What changed? sound. Real recordings, all CC0: 105059 wheels rolling (the ball), 88499 a ball tapped (its valve side coming round), 431448 a hollow plastic pop (the flower), 200336 a cat trilling (the cat), 434570 and 386440 water (the fish). 12.9 s, goes round in a circle."""
import os,subprocess,sys,numpy as np
from scipy.signal import butter,sosfiltfilt
H=os.path.dirname(os.path.abspath(__file__)); SR=48000; D=12.9; NS=int(SR*D); C=(1.7,4.6,7.5,10.7); DIR=(1,-1,1,-1); SP=(34,48,48,48)
def rd(i,lo,hi,a=0,b=99):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/snd/{i}.flac','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<f4').astype(float); return sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x)[int(a*SR):int(b*SR)]
from scipy.interpolate import PchipInterpolator
_K=np.array([(-.95,-60),(-.45,-38),(0,-31.6),(.5,-30.2),(.95,-27.5),(1.35,-14),(1.7,0),(2.05,14.5),(2.5,34),(3.1,60)],float); _P=PchipInterpolator(*_K.T)
def first(t): return _P(np.clip(t,-.95,3.1))
X=np.zeros((NS,2))
def put(x,t,g,pan=0.,fade=.03):
    x=x/np.abs(x).max()*g; n=min(len(x)//2,int(fade*SR)); x[-n:]*=np.linspace(1,0,n); m=min(len(x)//2,96); x[:m]*=np.linspace(0,1,m); i=(int(t*SR)+np.arange(len(x)))%NS; np.add.at(X[:,0],i,x*np.cos((pan+1)*np.pi/4)*1.414); np.add.at(X[:,1],i,x*np.sin((pan+1)*np.pi/4)*1.414)
r=rd(105059,110,2600); r=r[2400:-2400]; c=int(.2*SR); w=np.sqrt(np.linspace(0,1,c)); o=np.zeros(4*SR)
for k in range(0,len(o)-len(r),len(r)-c): q=r.copy(); q[:c]*=w; q[-c:]*=w[::-1]; o[k:k+len(q)]+=q
o/=np.sqrt((o[SR:2*SR]**2).mean())
for c0,d,s in zip(C,DIR,SP):
    T=60/s; T=T if c0>2 else 2.65; u=np.linspace(-T,T,int(2*T*SR)); x=d*s*u if c0>2 else first(c0+u); near=1/(1+(x/15)**2)**1.1; y=np.resize(o,len(u))*near*.065*(1 if c0>2 else np.clip(np.abs(np.gradient(x,u))/34,0,1.2)**.8); i=(((c0+u)*SR).astype(int))%NS; p=np.clip(x/30,-.8,.8); np.add.at(X[:,0],i,y*np.cos((p+1)*np.pi/4)*1.414); np.add.at(X[:,1],i,y*np.sin((p+1)*np.pi/4)*1.414)
def loud(x,a,b):
    e=np.convolve(x**2,np.ones(2400)/2400,'same'); k=int(np.argmax(e)); return x[max(0,k-int(a*SR)):k+int(b*SR)].copy()
tap=loud(rd(88499,90,5000),.02,.16)
for c0 in C: put(tap,c0-.42,.16,0); put(tap,c0+.38,.13,0)
pop=loud(rd(431448,150,7000),.02,.12); put(pop,3.25,.55,-.05); put(pop,3.55,.25,-.05)
put(loud(rd(200336,250,7000),.42,.50),6.10,.42,.35,.08)
put(loud(rd(434570,200,8000),.02,.32),8.95,.50,-.1,.1); put(loud(rd(386440,250,8000),.02,.30),9.28,.34,-.1,.1); put(loud(rd(386440,250,8000,2.9,4),.02,.30),9.75,.2,-.1,.1)
a=2.2; X/=np.abs(X).max(); X=np.tanh(X*a)/np.tanh(a); X*=10**(float(sys.argv[2] if len(sys.argv)>2 else -4.0)/20)/np.abs(X).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=X.astype('<f4').tobytes(),check=True)
