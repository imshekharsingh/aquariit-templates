import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=300/30;N=int(round(T*SR));t=np.arange(N)/SR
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
gel=even(flt(load('391982'),220,5200),.4,.6);mat=even(flt(load('128331'),160,2400),.3,.6)
el=start(flt(load('173054'),110,3400));el/=abs(el).max();dr=flt(load('388284'),250,6000)
hand=flt(load('399583'),300,6000);hand/=rms(hand)
for c in(0,1):
    b=5.*c;q=np.arange(int(2.45*SR))/SR;v=np.gradient(ease(q/2.25),q);v/=v.max();v=v[:,None];tight=(.35+.65*ease(q/2.25))[:,None]
    x=reach(gel[int((1.0+3.9*c)*SR):int((3.6+3.9*c)*SR)],2.45)[:len(q)];add('gel',x/rms(x)*v**.8*db(-25),b+.12)
    x=reach(mat[int(.25*SR):int(1.95*SR)],2.45)[:len(q)];x=pitch(np.pad(x,((0,SR),(0,0))),1.5*c)[:len(q)];add('stretch',x/rms(x)*v*tight*db(-27),b+.12)
    # it lets go: a soft elastic note, then a small drop as it lands back
    x=pitch(el,-5+3*c)[:int(1.5*SR)].copy();u=np.arange(len(x))/SR;x*=(np.exp(-u/.55)*(1-ss(1.,1.5,u)))[:,None];add('elastic',x*db(-9.5),b+2.86)
    x=dr[int(5.42*SR):int(6.5*SR)].copy();x/=abs(x).max();j=int(np.argmax(abs(x).max(1)));u=np.arange(len(x))/SR;x*=(ss(0,.03,u)*(1-ss(.7,1.05,u)))[:,None];add('drop',x*db(-15+c*-1),b+3.13-j/SR)
    # the wobble, and the colour running out through the jelly
    x=gel[int((7.+c)*SR):int((8.3+c)*SR)].copy();u=np.arange(len(x))/SR;x*=((.5+.5*np.cos(7.6*u))**1.5*np.exp(-u/.38))[:,None];x=np.tanh(x/rms(x)/3)*3;add('gel',x*db(-32),b+2.95)
    x=hand[int((.5+1.4*c)*SR):int((2.3+1.4*c)*SR)].copy();u=np.arange(len(x))/SR;x*=(ss(0,.5,u)*(1-ss(.8,1.75,u)))[:,None];add('colour',x*db(-36),b+3.05)
r=flt(load('207129')[8*SR:],150,900);X=int(.6*SR);r=reach(r,T+.7);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T/2-.2,.25)))
