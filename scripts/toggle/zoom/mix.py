NAME='zoom'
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

def yy(t):return 370+688*ease((t-.08)/4.5)+1300*np.clip((t-5.7)/1.74,0,1)**2.2
def y2(t):return -420+790*(1-(1-np.clip((t-7.45)/1.75,0,1))**3.2)
v1=np.gradient(yy(t),t);v2=np.gradient(y2(t),t)*(t>7.46);vv=lambda v,p:(np.clip(v,0,None)/v.max())**p
g=even(flt(load('391982'),260,5200),.35,.6);w1=reach(g[int(1*SR):int(9.3*SR)],T);w2=reach(g[int(4*SR):int(9.2*SR)],T)
s1=np.where(t<5.6,vv(np.where(t<5.6,v1,0),.8),0);lay['slide']=w1/rms(w1)*s1[:,None]*db(-32)
s3=np.where(t>=5.6,vv(np.where(t>=5.6,v1,0),.6),0)*(1-ss(7.0,7.5,t));lay['leave']=w2/rms(w2)*s3[:,None]*db(-31)
h=flt(load('399583'),250,5000);h=h[int(.5*SR):int(2.6*SR)].copy();u=np.arange(len(h))/SR;h*=(ss(0,.5,u)*(1-ss(.7,1.5,u)))[:,None];add('leave',h/rms(h)*db(-32),7.45)
# each line it reaches: one small real drop, a little higher every time
a=flt(load('388284'),250,7000);a=a[int(5.42*SR):int(6.3*SR)];a=a/abs(a).max();j=int(np.argmax(abs(a).max(1)));tt=np.arange(0,5.6,.001)
for n,Y in enumerate([370,542,714,886,1058]):
    c=.12 if n==0 else tt[np.argmax(yy(tt)>=min(Y,1057.))];x=pitch(a,[-5,-3,0,2,4][n]).copy();u=np.arange(len(x))/SR;x*=(ss(0,.01,u)*np.exp(-u/.28))[:,None];jj=int(np.argmax(abs(x).max(1)));add('drop',x*db([-6,-8,-7,-7,-3][n]),(c-jj/SR)%T)
x=pitch(a,-7).copy();u=np.arange(len(x))/SR;x*=(ss(0,.01,u)*np.exp(-u/.35))[:,None];jj=int(np.argmax(abs(x).max(1)));add('drop',x*db(-3),8.75-jj/SR)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
