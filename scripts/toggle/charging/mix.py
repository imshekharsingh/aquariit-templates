NAME='charging'
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=10.0;N=int(round(T*SR));t=np.arange(N)/SR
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
# the pour: real water into a glass, slowed so it runs thick, its note climbing as the battery fills
p=even(flt(load('414077')[int(2.6*SR):int(8.9*SR)],120,5200),.5,.6);u=np.arange(int(6.3*SR))/SR
fill=np.clip(u/6,0,1);r=2**((-10+7.5*fill)/12);x=warp(p,r)[:len(u)];u=u[:len(x)]
x*=(ss(0,.06,u)*(1-ss(5.55,6.25,u)))[:,None];add('pour',x/rms(x)*db(-25),0)
# the thread arriving just before the loop turns
y=warp(p[2*SR:],np.full(int(.75*SR),2**(-9/12)));u=np.arange(len(y))/SR;y*=(ss(0,.7,u)**2)[:,None];add('pour',y/rms(y)*db(-30),T-len(y)/SR)
g=even(flt(load('391982'),180,3800),.4,.6);x=pitch(g[int(3*SR):int(9.4*SR)],-6);x=reach(x,6.);u=np.arange(len(x))/SR;x*=((.6+.4*np.sin(2*np.pi*u/1.4)**2)*ss(0,.1,u)*(1-ss(5.4,6,u)))[:,None];add('gel',x/rms(x)*db(-30),0)
# full: one clear touch of glass
k=start(flt(load('427389'),300,8000));k/=abs(k).max()
for d,s_,v_ in((6.15,-3,-2),(6.40,2,-8)):
    z=pitch(k,s_)[:int(1.6*SR)].copy();u=np.arange(len(z))/SR;z*=np.exp(-u/.55)[:,None];add('glass',z*db(v_),d)
# and it drains, softly
x=pitch(g[int(1.2*SR):int(5*SR)],-3);x=reach(x,2.3);u=np.arange(len(x))/SR;x*=(np.sin(np.pi*np.clip(u/2.3,0,1))**1.2)[:,None];add('drain',x/rms(x)*db(-31),7.6)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
