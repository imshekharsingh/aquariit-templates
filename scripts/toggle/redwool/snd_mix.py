"""Red wool, sound. Every row of the jumper is one short pull of a real zip (its teeth stand for the stitches), the unravelling is one long zip, and the finished jumper lies in silence. All recordings CC0: 388478, 388477, 393457, 393458, 393456, 418220 zips for the rows; 393460 the long one; 128332 a yoga mat pulled tight, the thread going tight. 14 s, goes round in a circle."""
import os,subprocess,random,sys,math,numpy as np
from scipy.signal import butter,sosfiltfilt,resample
H=os.path.dirname(os.path.abspath(__file__)); SR=48000; D=14.; NS=int(SR*D); X=np.zeros((NS,2))
src=open(f'{H}/film.py').read(); exec('import math\n'+src[src.index('DUR=14.'):src.index('def at_s')])       # the same timing as the picture
def rd(i,a,b,lo=180,hi=7000):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/snd/{i}.flac','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<f4').astype(float); x=sosfiltfilt(butter(2,lo,'hp',fs=SR,output='sos'),x); x=sosfiltfilt(butter(2,hi,'lp',fs=SR,output='sos'),x); x=x[int(a*SR):int(b*SR)]; return x/np.sqrt((x**2).mean())*.05
def runs(i,db=17,lo=.25):
    "the separate pulls in one recording"
    x=rd(i,0,99); n=1200; e=20*np.log10(np.sqrt([(x[k:k+n]**2).mean() for k in range(0,len(x)-n,n)])+1e-9); e=np.convolve(e,np.ones(3)/3,'same'); on=np.r_[False,e>e.max()-db,False]; d=np.flatnonzero(np.diff(on.astype(int))); return [x[a*n:b*n]/np.sqrt((x[a*n:b*n]**2).mean())*.05 for a,b in zip(d[::2],d[1::2]) if (b-a)*n/SR>lo]
Z=[z for i in(388478,388477,393457,393458,393456,418220) for z in runs(i)]; print('pulls',[round(len(z)/SR,2) for z in Z])
def put(s,t,g,p0,p1,fa=.02,fb=.08):
    n=len(s); s=s.copy(); a,b=int(fa*SR),int(fb*SR); s[:a]*=np.linspace(0,1,a); s[-b:]*=np.linspace(1,0,b)**1.5; p=np.linspace(p0,p1,n); k=(np.arange(n)+int(t*SR))%NS; X[k,0]+=s*g*np.cos((p+1)*np.pi/4)*1.414; X[k,1]+=s*g*np.sin((p+1)*np.pi/4)*1.414
def fit(s,l):
    r=len(s)/SR/l
    if r>1.5: s=s[:int(1.5*l*SR)]
    return resample(s,int(l*SR)) if len(s)/SR/l>.55 else resample(s,int(len(s)/.55))
g_=np.linspace(0,TF,20000); dn=np.array([done(t) for t in g_]); at=lambda s: float(np.interp(s,dn,g_)); R=random.Random(5); i=0; q=[]
for r in range(NR):
    n=len(cols(r)); a,b=i,i+n; i+=n
    if b<KEY[0][1]+3: continue
    t0,t1=at(max(a,34)),at(b-1); 
    if not q: q=list(range(len(Z))); R.shuffle(q)
    d=1 if r%2==0 else -1; put(fit(Z[q.pop()],max(.16,(t1-t0)*.94)),t0,10**((R.uniform(-1,1)+(2 if r==NR-1 else 0))/20),-.45*d,.45*d)
ym=rd(128332,0,9.,140,6000); e=np.convolve(ym**2,np.ones(2400)/2400,'same'); k=int(np.argmax(e)); s=ym[max(0,k-9600):k+4800]; put(s/np.sqrt((s**2).mean())*.05,UN0-.26,.9,-.4,-.1,.05,.06)
L=rd(393460,0,2.65); put(resample(L,int(2.38*SR)),UN0,1.15,-.35,.35,.02,.25)
X/=np.abs(X).max(); a=float(sys.argv[2]) if len(sys.argv)>2 else 2.2; X=np.tanh(X*a)/np.tanh(a); X*=10**(-7.0/20)/np.abs(X).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=X.astype('<f4').tobytes(),check=True)
