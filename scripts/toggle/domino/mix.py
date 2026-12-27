NAME='domino';TT=8.2
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=TT;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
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

# tiles touching: a dry wooden clack for each one, no two in a row the same; the big one lands with a low thud
def one(k,lo,hi,L=.22):
    x=start(flt(load(k),lo,hi));x=x[:int(L*SR)].copy();x/=abs(x).max();u=np.arange(len(x))/SR;x*=(1-ss(L*.4,L,u))[:,None];x=np.tanh(3.2*x)/np.tanh(3.2);return np.pad(x,((0,5000),(0,0)))
K=[one('406272',300,9000),one('406276',240,8000),one('406270',260,8000),one('406273',260,8000)]
low=one('406277',55,2500,.34);lo2=one('406278',60,3000,.32)
T1=[flt(k,180,1500) for k in K]
mar=start(flt(load('373577'),110,5000));mar/=abs(mar).max()
NB=17
for k in range(1,NB):
    d=.10+k*2.80/16;x=K[[0,1,2,0,3,1,0,2][k%8]];p=.38*np.sin(6.28*(.9*k/16-.3));q=k/16
    pn=np.array([1-p,1+p]);add('clack',pitch(x,[3,1,4,0,2,5,1,3][k%8]-3*q)*pn*db(-10+3*q+[0,-1.2,.4,-.8][k%4]),d);[add('table',pitch(T1[k%4],-2)*pn[::-1]*db(-17-4*j+3*q),d+.021+.023*j) for j in range(4)];add('body',pitch(lo2,7-4*q)*pn*db(-17+3*q),d+.002)
    add('settle',pitch(K[(k+2)%4],-5)*pn*db(-19+2*q),d+.26)
d=3.64;[add('thud',pitch(low,-3)*db(-1-3.2*j),d+.024*j) for j in range(5)];add('thud',pitch(lo2,-5)*db(-6),d);add('thud',pitch(K[1],-9)*db(-7),d);add('thud',pitch(K[2],-7)*db(-19),d+.22)
for s_,g in((0,-19),(7,-23)):
    x=pitch(mar,s_)[:int(1.6*SR)].copy();u=np.arange(len(x))/SR;x*=(1-ss(.6,1.6,u))[:,None];add('note',x*db(g),d+.02+.09*(s_>0))
tt=np.linspace(5.2,8.0,20000);S=17*(1-ease((tt-5.2)/2.8))
for k in range(16,0,-1):
    d=tt[np.argmax(S<=k)];p=.38*np.sin(6.28*(.9*k/16-.3));add('stand',pitch(K[[1,0,3,2][k%4]],[5,8,6,9][k%4]-3*k/16)*np.array([1-p,1+p])*db(-14-[0,1.5][k%2]),d)
add('stand',pitch(lo2,2)*db(-15),5.22)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
