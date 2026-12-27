import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=11.;N=int(round(T*SR));t=np.arange(N)/SR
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
def pos(t):return .26-.96*ease((t-.05)/2.8)-.12*ss(2.0,5.6,t)-4.52*ease((t-3.9)/6.9)
x0=pos(t);D=np.minimum(abs(x0-.26),abs(x0+5.6-.26));TEMP=6*ss(.35,1.,D)
v=abs(np.gradient(x0,t));v/=v.max();v=uniform_filter1d(v,int(.3*SR),mode='wrap')
w=even(flt(load('337692')[int(.3*SR):int(7.6*SR)],170,3200),.6,.6);w2=even(flt(load('180328')[:int(7*SR)],500,5000),.6,.6)
def bed(x):
    X=int(.6*SR);r=reach(x,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);return b/rms(b)
lay['wind']=bed(w)*(.30+.70*v)[:,None]*db(-29);lay['air']=bed(np.roll(w2,2*SR,0))*(.15+.85*v**1.3)[:,None]*db(-32)
sun=ss(.35,1.,D)
b1=flt(load('431748'),900,9000);b2=flt(load('397061'),700,7000);b3=flt(load('414710'),900,9000)
def bird(x,a,b,t0,g,pan):
    y=x[int(a*SR):int(b*SR)].copy();u=np.arange(len(y))/SR;y*=(ss(0,.06,u)*(1-ss(b-a-.15,b-a,u)))[:,None];y/=abs(y).max();d=int(.045*SR);z=np.zeros((len(y)+int(1.2*SR),2));z[:len(y)]=y
    # a little open air behind it: two soft late copies
    for k,q in((.13,.22),(.29,.12),(.47,.06)):n=int(k*SR);z[n:n+len(y)]+=q*y[:,::-1]
    add('birds',z*db(g)*np.array([1-pan,1+pan]),t0)
bird(b3,1.05,1.6,.45,-27,.4);bird(b1,2.55,3.65,1.75,-15,-.25);bird(b2,1.75,2.75,3.05,-13,.2);bird(b1,5.0,5.75,4.35,-17,.35);bird(b3,2.15,2.7,5.35,-18,-.35);bird(b2,1.75,2.75,6.35,-15,-.2);bird(b1,2.55,3.65,7.55,-18,.3);bird(b3,1.05,1.6,9.6,-26,.4)
tk=flt(load('412546'),600,7000);k=int(np.argmax(abs(tk).max(1)));tk=tk[k-int(.004*SR):k+int(.09*SR)].copy();u=np.arange(len(tk))/SR;tk*=np.exp(-u/.02)[:,None];tk/=abs(tk).max()
lv=np.floor(TEMP+.5);ch=np.where(np.diff(lv)!=0)[0];print('degrees',[round(c/SR,2) for c in ch])
for c in ch:add('degree',pitch(np.pad(tk,((0,2000),(0,0))),(lv[c+1]-3)*.7)*db(-21),c/SR)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.5)*SR)]))) for a in np.arange(0,T,.5)))
