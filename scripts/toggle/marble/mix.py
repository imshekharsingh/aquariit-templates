NAME='marble';TT=9.0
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

# a real coin rolling on wood is the ball; a real toy car on a floor gives it weight; a marimba bar at each bend
c1=load('329033')[int(.6*SR):int(2.05*SR)];c2=load('329032')[int(1.65*SR):int(3.0*SR)]
co=even(flt(c1,350,5200),.10,.8);cb=even(flt(c2,350,5200),.10,.8);car=even(flt(load('420402')[int(1.4*SR):int(4.6*SR)],160,1500),.15,.7)
L=5.25;tb=np.arange(int(L*SR))/SR-.55 # clock of the ball: enters the frame at -.45
x=(reach(co/rms(co),L+.1)[:len(tb)]*.7+np.roll(reach(cb/rms(cb),L+.1)[:len(tb)],SR//3,0)*.5)
bend=np.exp(-((tb-1.2)/.36)**2)+np.exp(-((tb-2.6)/.36)**2)
rate=1.06-.20*bend # heavier and lower as it slows;x=warp(np.concatenate([x,x[:SR]]),rate)[:len(tb)]
y=reach(car/rms(car),L+.1)[:len(tb)]
env=ss(-.45,.05,tb)*(1-ss(3.75,4.55,tb))
pos=np.interp(tb,[-.5,.7,1.2,1.65,2.1,2.6,3.0,4.0],[-1,.4,1,.4,-.4,-1,-.4,1])*.35
pn=np.stack([1-pos,1+pos],1)
add('coin',x*pn*(env*(1-.25*bend))[:,None]*db(-27),-.55);add('weight',y*pn*env[:,None]*db(-24),-.55)
mar=start(flt(load('373577'),110,5000));mar/=abs(mar).max()
def ring(s_,d,v_,p=0):
    x=pitch(mar,s_)[:int(2.4*SR)].copy();u=np.arange(len(x))/SR;x*=(1-ss(1.3,2.4,u))[:,None];add('ring',x*np.array([1-p,1+p])*db(v_),d)
ring(3,1.2,-15,.25);ring(8,2.62,-14,-.25);ring(12,3.98,-13,.3);ring(15,4.03,-18,.3)
# the colour slides away: thick gel, low and slow
g=even(flt(load('391982'),200,4200),.35,.6);x=pitch(reach(g[int(.8*SR):int(8*SR)],5),-3)[:int(3.0*SR)];u=np.arange(len(x))/SR;x*=((np.sin(np.pi*np.clip(u/3,0,1)))**1.2)[:,None];add('slide',x/rms(x)*db(-28),5.25)
dr=start(flt(load('166320'),200,6000));x=pitch(np.pad(dr/abs(dr).max(),((0,9000),(0,0))),-4)[:int(.6*SR)];add('drop',x*db(-15),7.66)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
