NAME='clock';TT=14.4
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

# a real clock being wound by its key: one fine click for every five minutes that pass; a real wall clock's tick on every hour
k=flt(load('125320'),260,9000);C=[]
for a in(.23,.42,.66,.86,1.13,1.29,1.57):
    x=k[int((a-.03)*SR):int((a+.12)*SR)];x=start(x)[:int(.075*SR)].copy();u=np.arange(len(x))/SR;x*=np.exp(-u/.028)[:,None]*(1-ss(.05,.074,u))[:,None];C.append(x/abs(x).max())
g=flt(load('150363'),140,8000);G_=[]
for a in(3.42,7.05,8.27,14.33,20.39,25.25):
    x=start(g[int((a-.03)*SR):int((a+.40)*SR)])[:int(.33*SR)].copy();u=np.arange(len(x))/SR;x*=(1-ss(.18,.32,u))[:,None];G_.append(x/abs(x).max())
o=[0,3,5,1,6,2,4]
for i in range(144):
    if i%12==0:x=G_[(i//12)%6];add('hour',x*db(-4 if i==0 else -6)*np.array([[1.08,.92]] if (i//12)%2 else [[.92,1.08]]),i*.1);add('step',C[o[i%7]]*db(-9),i*.1)
    else:add('step',C[o[(i*3)%7]]*db(-12+4*(i%12)/11+1.5*(i%3==0)),i*.1)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
