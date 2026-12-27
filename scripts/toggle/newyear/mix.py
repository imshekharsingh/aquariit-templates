NAME='newyear';TT=8.0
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


cd=flt(load('96130'),250,9000);rf=flt(load('217503'),300,9000);ck=flt(load('412546'),200,7000);j=int(np.argmax(abs(ck).max(1)));ck=ck[j-int(.004*SR):j+int(.14*SR)].copy();u=np.arange(len(ck))/SR;ck*=np.exp(-u/.03)[:,None];ck/=abs(ck).max()
wd=start(flt(load('166317'),150,3000));wd/=abs(wd).max()
def flip(t0,s_,pan,v_):
    x=rf[int((1.0+.31*s_)*SR):int((1.0+.31*s_+.42)*SR)].copy();u=np.arange(len(x))/SR;x*=((u/.42)**1.5*ss(.42,.36,u))[:,None];pn=np.array([1-pan,1+pan]);add('flap',x/rms(x)*pn*db(-27+v_),t0+.06)
    x=cd[int(.02*SR):int(.16*SR)].copy();u=np.arange(len(x))/SR;x*=np.exp(-u/.035)[:,None];x/=abs(x).max();add('clack',x*pn*db(-12+v_),t0+.50);add('clack',pitch(np.pad(ck,((0,4000),(0,0))),-7+s_)*pn*db(-11+v_),t0+.505)
    x=pitch(np.pad(wd,((0,9000),(0,0))),-14+s_)[:int(.3*SR)];add('thud',x*pn*db(-15+v_),t0+.50)
for k in range(4):flip(.12+.42*k,k,[.25,-.25,.25,-.25][k],k*.8);flip(5.25+.30*k,3-k,[-.25,.25,-.25,.25][k],-2)
b=start(flt(load('434627'),300,9000));b/=abs(b).max();x=pitch(b,-5)[:int(1.4*SR)].copy();add('bell',x*db(-7),1.95)
f=flt(load('394174'),110,3500);f/=abs(f).max()
for d,s_,v_,p_ in((2.35,0,-6,-.3),(3.05,-3,-7,.35),(3.45,2,-8,-.1),(4.15,-1,-9,.2)):
    x=pitch(f,s_)[:int(1.2*SR)];u=np.arange(len(x))/SR;x=x*(1-ss(.8,1.15,u))[:,None];add('fireworks',x*np.array([1-p_,1+p_])*db(v_),d)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
