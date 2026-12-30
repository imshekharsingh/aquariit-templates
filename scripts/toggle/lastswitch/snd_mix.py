"""Last switch, sound. Two real recordings, both CC0: 330900 (keys, the click of each rocker), 431840 (a button in a car, the plate touching the floor). 11 s, goes round in a circle."""
import os,subprocess,random,sys,numpy as np
from scipy.signal import butter,sosfiltfilt
H=os.path.dirname(os.path.abspath(__file__)); SR=48000; D=11.; NS=int(SR*D); OFF=2.92; PD=5.5; X=np.zeros((NS,2))
def rd(i): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/snd/{i}.flac','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<f4').astype(float)
def hp(a,f): return sosfiltfilt(butter(2,f,'hp',fs=SR,output='sos'),a)
def lp(a,f): return sosfiltfilt(butter(1,f,'lp',fs=SR,output='sos'),a)
def cut(a,t,l,pre=.006):
    i=int(t*SR); w=a[i-480:i+720]; e=np.convolve(np.abs(w),np.ones(24)/24,'same'); j=i-480+int(np.argmax(e>e.max()*.35)); s=a[max(0,j-int(pre*SR)):j+int(l*SR)].copy(); f=int(.004*SR); g=int(.045*SR); s[:f]*=np.linspace(0,1,f); s[-g:]*=np.linspace(1,0,g)**2; return s/np.sqrt((s**2).sum()/SR)*.03
K=lp(hp(rd(330900),110),6500); B=lp(hp(rd(431840),90),5000)
CL=[cut(K,t,.105) for t in(.46,.83,1.40,1.53,1.72,2.31,2.65,2.86,2.99,3.44,4.13,4.32,4.50,5.27,5.67,6.11)]
LA=[cut(B,t,.14) for t in(.36,.81,1.80,2.06,3.10,3.32,4.38,4.53,5.71,5.92)]
def put(s,t,g,pan):
    j=(int(round(t*SR))-288)%NS; k=(np.arange(len(s))+j)%NS; X[k,0]+=s*g*np.cos((pan+1)*np.pi/4)*1.414; X[k,1]+=s*g*np.sin((pan+1)*np.pi/4)*1.414
def ring(r): return [(x,r) for x in range(-r,r+1)]+[(r,y) for y in range(r-1,-r-1,-1)]+[(x,-r) for x in range(r-1,-r-1,-1)]+[(-r,y) for y in range(-r+1,r)]
ORD=[]
for r in(2,1): c=ring(r); k=len(c)//4; ORD+=[c[(j*k+i)%len(c)] for i in range(k) for j in(0,2,1,3)]
LAND=-1.25+6.3*(np.arange(24)/23.)**.80; R=random.Random(9); q1=[];q2=[]
for cy in(0,1):
    for i,(la,(x,y)) in enumerate(zip(LAND,ORD)):
        if not q1: q1=list(range(len(CL))); R.shuffle(q1)
        if not q2: q2=list(range(len(LA))); R.shuffle(q2)
        X_=x if cy==0 else -y; big=np.clip((la+1.25)/6.3,0,1); g=10**((-7+7*big+R.uniform(-1.2,1.2)+(2.0 if i==23 else 0))/20); pan=X_/2*.75*(.3+.7*big); t=la+cy*PD-OFF
        put(LA[q2.pop()],t,g*.95,pan); put(CL[q1.pop()],t+.22,g,pan)
X/=np.abs(X).max(); a=float(sys.argv[2]) if len(sys.argv)>2 else 2.5; X=np.tanh(X*a)/np.tanh(a); X*=10**(-1.6/20)/np.abs(X).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=X.astype('<f4').tobytes(),check=True)
