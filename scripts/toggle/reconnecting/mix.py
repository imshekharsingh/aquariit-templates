"""Reconnecting, sound. Real recordings, all CC0 (Freesound by way of FSD50K): 233606 a porcelain plate breaking, 147867 a tile breaking, 418513 a plate pushed along, 214191 214193 214190 214192 214189 214186 ceramic cups touching, 131879 a coffee cup shaking, 280206 a singing bowl rubbed until it sings (the gold), 415138 a singing bowl struck softly."""
import os,subprocess,sys,numpy as np
from scipy.signal import butter,sosfiltfilt
H=os.environ.get('SND','/tmp/fsd'); SR=48000; D=374/30; NS=int(round(SR*D)); X=np.zeros((NS,2)); rng=np.random.default_rng(7)
def rd(i,lo=90,hi=13000):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{i}.flac','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<f4').astype(float)
    x=sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x); return x/np.abs(x).max()
def on(x,k0=.3,pre=.003):
    e=np.convolve(np.abs(x),np.ones(96)/96,'same'); k=int(np.argmax(e>k0*e.max())); return x[max(0,k-int(pre*SR)):]
def sp(s,r): return np.interp(np.arange(0,len(s)-1,r),np.arange(len(s)),s)
def put(s,t,g,p=0,fo=.08):
    s=s.copy(); f=min(len(s)//2,int(fo*SR)); s[-f:]*=np.linspace(1,0,f)**1.5; k=int(round(t*SR)); s=s[:NS-k]; X[k:k+len(s),0]+=s*g*np.cos((p+1)*np.pi/4)*1.414; X[k:k+len(s),1]+=s*g*np.sin((p+1)*np.pi/4)*1.414
C=[on(rd(i,200,9000)) for i in(214191,214193,214190,214192,214189,214186)]
# 1 it breaks
put(on(rd(233606,120,9000))[:int(1.3*SR)],.335,.62,0,.5); put(on(rd(147867,90,6000))[:int(.5*SR)],.335,.42,.1,.3)
for t,c,g,p in((.72,2,.20,-.5),(.79,3,.17,.5),(.86,1,.18,-.3),(.95,4,.15,.3),(1.06,2,.13,.1),(1.16,5,.10,-.5),(1.30,3,.07,.4),(1.42,1,.05,-.1)): put(sp(C[c],rng.uniform(.9,1.15))[:int(.3*SR)],t,g,p)
# 2 it tries alone: pushed along, standing up, shaking, down again
s=rd(418513,150,7000); put(s[int(2.0*SR):int(3.4*SR)],1.50,.34,-.3,.3); put(sp(s[int(1.9*SR):int(3.3*SR)],1.2),2.02,.28,.3,.3)
for i,(t,c,p) in enumerate(((2.45,3,-.4),(2.75,1,.5),(2.90,2,-.5),(3.05,4,.2),(3.20,5,.4))): put(sp(C[c],.92)[:int(.35*SR)],t,.20,p)
r=rd(131879,300,8000); w=r[int(1.38*SR):int(2.14*SR)].copy(); w*=np.linspace(.15,1,len(w))**1.5; put(w,3.02,.30,0,.05)
for t,c,g,p in((3.80,0,.22,-.3),(4.07,2,.30,-.5),(4.13,1,.28,.4),(4.20,3,.28,.1),(4.27,5,.20,.5),(4.35,4,.18,-.1),(4.45,2,.10,.3),(4.53,3,.06,-.4)): put(sp(C[c],rng.uniform(.82,1.0))[:int(.35*SR)],t,g,p)
# 3 the gold: slow, warm, then a click for every piece, each a little higher
b=rd(280206,300,2300); b=b/(np.interp(np.arange(len(b)),np.arange(0,len(b),4800),[np.sqrt((b[max(0,k-9600):k+9600]**2).mean()) for k in range(0,len(b),4800)])+1e-4); h=int(3.9*SR); u=int(1.9*SR); f=int(.7*SR); w=np.sqrt(np.linspace(0,1,f)); b=np.concatenate([b[:h-f],b[h-f:h]*w[::-1]+b[u-f:u]*w,b[u:u+int(2.1*SR)]]); b*=np.interp(np.arange(len(b))/SR,[0,5],[.45,1.1]); b/=np.sqrt((b**2).mean()); T=np.arange(len(b))/SR; b*=np.interp(T,[0,.6,5.1,5.35,5.8],[0,1,1,.8,0]); put(b,4.60,.055,-.1,.2)
for t,r,p in((5.65,.84,-.4),(6.50,.94,-.2),(7.25,1.06,.1),(7.95,1.19,.3),(8.55,1.33,.4)): put(sp(C[1],r)[:int(.5*SR)],t,.42,p,.2); put(sp(C[2],r*.8)[:int(.3*SR)],t,.16,p)
# 4 the small one: tips, hops, sits; then the whole bowl sounds
put(sp(C[4],1.3)[:int(.2*SR)],8.85,.09,-.2); put(sp(C[4],1.5)[:int(.2*SR)],9.13,.10,-.2)
put(sp(C[1],1.5)[:int(.5*SR)],9.80,.46,0,.2); put(sp(C[3],1.0)[:int(.4*SR)],9.80,.20,0)
q=on(rd(415138,110,5000)); q=sp(q,1.28)[:int(2.64*SR)]; put(q,9.82,.50,0,1.0)
X/=np.abs(X).max(); a=1.25; X=np.tanh(X*a)/np.tanh(a); X*=10**(float(sys.argv[2])/20)/np.abs(X).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=X.astype('<f4').tobytes(),check=True)
