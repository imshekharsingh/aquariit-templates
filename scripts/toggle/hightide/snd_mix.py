NAME='tide';TT=12.5
import sys,subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=TT;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'snd/{k}.flac','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True,check=True).stdout,'<f4').astype(float);return a.reshape(-1,2)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
def ease(x):
    x=np.clip(x,0,1);return x*x*x*(x*(6*x-15)+10)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));np.add.at(b,(int(round(t0*SR))+np.arange(len(x)))%N,x)
def even(x,s=.25,p=.7):
    e=np.sqrt(uniform_filter1d((x**2).mean(1),int(s*SR)))+1e-5;return x*((e/np.median(e))**-p)[:,None]
def reach(x,n):
    M=int(n*SR);X=int(.35*SR);y=x.copy()
    while len(y)<M:
        u=np.linspace(0,1,X)[:,None];y=np.concatenate([y[:-X],y[-X:]*np.sqrt(1-u)+x[:X]*np.sqrt(u),x[X:]])
    return y[:M]
def pitch(x,semi):
    r=2**(semi/12);q=np.arange(0,len(x)-1,r);return np.stack([np.interp(q,np.arange(len(x)),x[:,c])for c in(0,1)],1)
def start(x):
    e=abs(x).max(1);return x[max(0,int(np.argmax(e>.25*e.max()))-int(.004*SR)):]

def warp(x,r):
    q=np.cumsum(r);q=q[q<len(x)-1];return np.stack([np.interp(q,np.arange(len(x)),x[:,c])for c in(0,1)],1)


def cut(k,a,b,lo=120,hi=9000,fi=.01,fo=.08):
    y=load(k)[int(a*SR):int(b*SR)]; y=flt(np.concatenate([np.zeros((2000,2)),y,np.zeros((2000,2))]),lo,hi)[2000:-2000]; v=np.arange(len(y))/SR; L=len(y)/SR
    return y*(np.minimum(1,v/fi)*np.minimum(1,(L-v)/fo))[:,None]
nm=lambda x:x/abs(x).max(); nr=lambda x:x/rms(x)
def put(n,x,t0,d,pan=0.): add(n,x*db(d)*np.array([1-pan,1+pan]),t0)
LV=np.interp(t,np.arange(26)/2,[-2.55,-2.53,-2.38,-2.16,-1.9,-1.62,-1.34,-1.09,-0.86,-0.7,-0.59,-0.55,-0.52,-0.04,0.16,0.16,0.07,-0.4,-0.74,-1.14,-1.59,-2.03,-2.34,-2.5,-2.54,-2.55]); hi=(LV+2.55)/2.71; mv=np.abs(np.gradient(LV,1/SR)); mv=mv/mv.max()
# the sea itself: grows as it comes in, thins out as it leaves
S=even(cut('425073',3.,16.5,160,9000,.05,.05),.5,.8); S=reach(S,T+1.); F_=np.linspace(0,1,SR)[:,None]; S[:SR]=S[:SR]*np.sqrt(F_)+S[N:N+SR]*np.sqrt(1-F_); S=S[:N]
sw=.55+.45*np.sin(2*np.pi*(5*t/T-.12))**2; add('sea',nr(S)*(db(-31)*(.30+.75*hi+.80*mv)*sw)[:,None],0)
W1=nm(cut('406761',0,.45,200,9000,.01,.15)); W2=nm(cut('406763',0,.40,200,9000,.01,.15))
for i,(x,p) in enumerate(((.12,-.4),(.9,.2),(1.75,-.1),(2.5,.3),(3.4,-.3),(4.2,.2),(4.85,-.1),(8.15,.2),(8.9,-.2),(9.6,.1),(10.5,-.3),(11.35,.1))): put('lap',pitch((W1,W2)[i%2],[-3,1,-5,-1,-4][i%5]),x,-12,p)
# the moon is let go of its peg and slides
SL=cut('390858',.35,1.5,200,7000,.05,.3); put('moon',nr(pitch(SL,-4)),.02,-31,-.4); put('moon',nr(pitch(SL,-2)),7.5,-29,.3)
put('moon',nr(pitch(SL,2))[:int(.45*SR)]*np.linspace(1,0,int(.45*SR))[:,None],6.13,-27,.2)
# wet feet
put('splash',pitch(W1,1),6.36,-6,-.15); put('splash',pitch(W2,3),6.47,-9,-.05); put('splash',pitch(W1,4),6.84,-10,-.2)
# boats lift off the sand, one after the other, and settle again
K1=nm(start(cut('406275',0,.5,110,6000,.002,.15))); K2=nm(start(cut('406271',0,.5,110,6000,.002,.15))); C1=nm(cut('159645',.5,1.7,150,6000,.04,.25)); C2=nm(cut('159645',3.9,5.0,150,6000,.04,.25))
for x,k,c,p,g in((.77,K1,C1,.45,-9),(2.4,K2,C2,.2,-6),(10.13,K2,C1,.2,-9),(11.47,K1,C2,.45,-10)): put('boat',pitch(k,-3),x+.05,g,p); put('creak',pitch(c,-5),x+.12,g-9,p)
for x in(4.6,6.6,8.7): put('boat',pitch(K2,2),x,-20,.2)
# the buoy stands up and rings
B=nm(start(cut('353233',0,2.6,300,11000,.002,1.6)))
for x,g in((1.25,-11),(1.85,-16),(3.7,-20),(6.52,-14),(8.3,-20),(11.1,-17)): put('bell',pitch(B,3),x,g,-.1)
# lamps, one after another
L_=nm(cut('84526',.24,.95,400,12000,.004,.4))
for i,x in enumerate((3.62,4.17,4.72)): put('lamp',pitch(L_,[-3,0,4][i]),x,-14,.3+.12*i)
for i,x in enumerate((11.0,11.3,11.6)): put('lamp',pitch(L_,[4,0,-3][i]),x,-21,.5-.12*i)
# the crab: a tick for every rung, then two claws in the air
N1=nm(start(cut('378288',1.30,1.42,500,12000,.002,.05))); N2=nm(start(cut('378288',2.82,2.94,500,12000,.002,.05)))
for i,x in enumerate((1.05,1.73,2.33,2.95,3.62,4.6,5.15)): put('crab',pitch(N1,i*.7),x+.02,-7,-.25); put('crab',pitch(N2,2+i*.7),x+.14,-8,-.25)
for i,x in enumerate(7.15+np.arange(8)/9.): put('crab',pitch((N1,N2)[i%2],7),x,-6-(i%2)*2,-.25)
for i in range(12): put('crab',pitch((N1,N2)[i%2],5-i*.4),8.7+i*.27,-16,-.25)
# one gull, high up
G1=cut('174885',14.6,15.9,900,9000,.15,.5); put('gull',nr(G1),5.3,-35,.5); put('gull',nr(cut('174885',4.7,5.8,900,9000,.15,.5)),10.2,-37,-.5)
m=sum(lay.values());G=10**(5.5/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write(sys.argv[1],SR,(m*32767).astype('int16'))
