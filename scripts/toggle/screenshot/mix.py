"""Screenshot, sound. Real recordings, all CC0 (Freesound by way of FSD50K): 412542 a Nikon FM2 shutter, 410559 an old camera flash charging, 104816 a small camera focusing (its eye and its curiosity), 424389 a flatbed scanner (the photo coming out, and backwards when it goes in again), 411846 wind in reeds (the way into the photo), 412550 a deck of cards (the photo landing), 398897 paper."""
import os,subprocess,sys,numpy as np
from scipy.signal import butter,sosfiltfilt
H=os.environ.get('SND','/tmp/fsd'); SR=48000; D=315/30; NS=int(SR*D); X=np.zeros((NS,2))
def rd(i,lo=100,hi=12000):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{i}.flac','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<f4').astype(float)
    x=sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x); return x/np.abs(x).max()
def sp(s,r): return np.interp(np.arange(0,len(s)-1,r),np.arange(len(s)),s)
DROP=[4,5,6,11,12,25,26,27,28,112,113,114,115,116,117]   # pictures left out in film.c, as well as 309 to 314
def film(t):
    t=film0(t); return t-sum(d<t*30 for d in DROP)/30
def film0(t): return t/1.75 if t<1.05 else t-.45 if t<6.30 else 5.85+(t-6.30)*2 if t<6.75 else t   # story time to film time, as in film.c
def put(s,t,g,p=0,fi=.006,fo=.10):
    t=film(t)
    s=s/np.abs(s).max(); f=int(fi*SR); s[:f]*=np.linspace(0,1,f); f=min(len(s)//2,int(fo*SR)); s[-f:]*=np.linspace(1,0,f); k=int(round(t*SR)); s=s[:NS-k]; X[k:k+len(s),0]+=s*g*np.cos((p+1)*np.pi/4)*1.414; X[k:k+len(s),1]+=s*g*np.sin((p+1)*np.pi/4)*1.414
cut=lambda x,a,b: x[int(a*SR):int(b*SR)].copy()
wi=rd(411846,400,2600); fo=rd(104816,300,3800); sh=rd(412542,90,9000); ca=rd(412550,120,7000); pa=rd(398897,200,7000); mo=rd(424389,90,1300); fl=rd(410559,300,7000)
# 1 it looks left, looks right, blinks, takes the picture
put(cut(fo,.33,.52),.10,.16,-.4); put(sp(cut(fo,4.72,4.95),1.1),.40,.13,.4,.01,.2); put(sp(cut(fo,10.06,10.12),1.0),.78,.10,0)
put(cut(sh,2.42,2.75),1.01,.50,0,.002,.12); put(sp(cut(fl,.05,.75),1.35),1.10,.10,-.3,.02,.4)
# 2 the photo comes out and falls
m=cut(mo,12.2,13.45); put(m,1.38,.26,0,.06,.08); put(sp(cut(sh,1.38,1.50),.8),2.55,.20,0)
put(cut(ca,.27,.55),3.02,.55,0,.002,.2); put(cut(pa,.30,.42),3.22,.10,.1); put(cut(pa,.55,.66),3.42,.06,-.1)
# 3 curious: its eye keeps focusing while the picture comes
put(sp(cut(fo,1.90,2.22),1.0),3.86,.08,-.1); put(sp(cut(fo,4.95,5.60),1.0),4.38,.08,.1,.01,.3); put(sp(cut(fo,8.06,8.62),1.15),5.12,.07,0)
put(cut(pa,.28,.55),5.70,.30,0,.01,.1); put(sp(cut(fo,5.70,5.95),1.25),6.05,.07,0)
put(sp(cut(fo,9.32,9.62),1.3),6.20,.20,0,.003,.1); put(sp(cut(fo,.33,.44),1.5),6.48,.08,0)
# the way into the photo: wind in reeds, like air passing
z=sp(cut(wi,2.2,5.0),.9); z*=np.interp(np.arange(len(z))/len(z),[0,.25,.7,1],[.15,.6,1,.3]); put(z,6.80,.07,0,.5,.7)
# 4 into the photo: the small one takes its photo back, nearer and nearer
put(cut(pa,.55,.90)[::-1],8.62,.12,0,.05,.05)
b=sosfiltfilt(butter(2,260,"hp",fs=SR,output="sos"),cut(mo,12.2,13.15))[::-1]; b*=np.linspace(.25,1,len(b)); put(b,9.14,.15,0,.10,.04); put(sp(cut(sh,1.38,1.50),.7),10.02,.26,0); put(sp(cut(fo,10.06,10.12),.9),10.20,.10,0)
# the film begins with the way into the photo (picture 230): a lens motor as it sets off, then the same order as the pictures; pictures 309 to 314, silent, are left out
put(sp(cut(fo,.33,.60),1.0),7.70,.06,0,.03,.2)
c=(230-len(DROP))*SR//30; X=np.concatenate([X[c:(309-len(DROP))*SR//30],X[:c]]); f=int(.012*SR); X[:f]*=np.linspace(0,1,f)[:,None]; f=int(.06*SR); X[-f:]*=np.linspace(1,0,f)[:,None]
X/=np.abs(X).max(); a=2.0; X=np.tanh(X*a)/np.tanh(a); X*=10**(float(sys.argv[2])/20)/np.abs(X).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=X.astype('<f4').tobytes(),check=True)
