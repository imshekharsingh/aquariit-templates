"""In a minute, sound. Real recordings, all CC0 (Freesound by way of FSD50K): 406757 406765 406772 406773 406774 406775 single drops, 406071 406074 a piece of ice, 166971 166963 a slap on water, 402402 something soft landing, 20062 cicadas. The way back is the drops of this film, played backwards."""
import os,subprocess,sys,numpy as np
from scipy.signal import butter,sosfiltfilt,resample_poly
H=os.environ.get('SND','/tmp/fsd'); SR=48000; D=11.0; TM=lambda t: t if t<5.8 else 5.8+(t-5.8)/2 if t<7.8 else t-1; NS=int(SR*D); X=np.zeros((NS,2)); rng=np.random.default_rng(4)
def rd(i,lo=120,hi=14000):
    f=next(f'{H}/{i}{e}' for e in('.wav','.flac') if os.path.exists(f'{H}/{i}{e}')); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<f4').astype(float)
    x=sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x); return x/np.abs(x).max()
def on(x,pre=.004):
    e=np.convolve(np.abs(x),np.ones(96)/96,'same'); k=int(np.argmax(e>.18*e.max())); return x[max(0,k-int(pre*SR)):]
def put(s,t,g,p=0,Y=None):
    Y=X if Y is None else Y; s=s.copy(); f=min(len(s)//3,int(.06*SR)); s[-f:]*=np.linspace(1,0,f)**1.5; k=(np.arange(len(s))+int(round(t*SR)))%NS; np.add.at(Y,(k,0),s*g*np.cos((p+1)*np.pi/4)*1.414); np.add.at(Y,(k,1),s*g*np.sin((p+1)*np.pi/4)*1.414)
DR=[on(rd(i)) for i in(406757,406765,406772,406773,406774,406775)]
d=np.zeros_like(X); hits=[]
for i in range(4):
    f0=1+.13*i
    for k in range(1,30):
        P=(k-i*.29)/f0; 
        if P<.72: continue
        t0=(-.42+np.sqrt(.1764+.22*(P-.72)))/.11; t=t0+1/(7*f0*(.42+.11*t0))
        if t0<9.15: hits.append((TM(t),i))
hits.sort(); print(len(hits),[round(h[0],2) for h in hits])
for n,(t,i) in enumerate(hits):
    s=DR[(n*5+i)%6][:int(.5*SR)]; r=rng.uniform(.92,1.12); s=np.interp(np.arange(0,len(s),r),np.arange(len(s)),s); put(s,t,.34*rng.uniform(.75,1.1),-.25+.17*i,d)
X+=d
put(on(rd(406071,300))[:int(.3*SR)],1.79,.46,.25); put(on(rd(166971,70))[:int(.9*SR)],2.37,.72,.4)
put(on(rd(406074,500))[:int(.22*SR)],5.00,.30,-.1); 
for t,g,r in((5.06,.22,.80),(TM(6.70),.13,1.0),(7.35,.20,.80)):
    a=on(rd(406071 if r<1 else 406074,700))[:int(.14*SR)]; put(np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a),t,g,.1)
put(on(rd(402402,70)),8.42,.75,0); put(on(rd(166963,80))[:int(1.1*SR)],8.66,.60,.05)
# back: the same drops, backwards, over in a second
q=d[int(3.2*SR):int(8.2*SR)]; q=q[::-1]; n=len(q)//5; B=sum(q[k*n:(k+1)*n]*.8 for k in range(5)); m=int(.84*SR); B=B[:m]; B*=np.sin(np.linspace(0,np.pi,len(B)))[:,None]**.5; X[int(10.17*SR):int(10.17*SR)+len(B)]+=B[:NS-int(10.17*SR)]
c=rd(20062,1800,9000); c/=np.sqrt((c**2).mean()); c=c[SR:]; f=int(.8*SR); w=np.sqrt(np.linspace(0,1,f)); a=c[:NS].copy(); a[:f]=a[:f]*w+c[NS:NS+f]*w[::-1]; T=np.arange(NS)/SR; g=np.interp(T,[0,7.5,8.7,9.2,10.1,11.0],[1,1.25,.55,.42,.6,1]); X[:,0]+=a*g*.016; X[:,1]+=np.roll(a,1400)*g*.016
X/=np.abs(X).max(); a=2.4; X=np.tanh(X*a)/np.tanh(a); X*=10**(float(sys.argv[2] if len(sys.argv)>2 else -3.5)/20)/np.abs(X).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=X.astype('<f4').tobytes(),check=True)
