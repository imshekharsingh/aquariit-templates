import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=240/30;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
def ease(x):
    x=np.clip(x,0,1);return x*x*x*(x*(6*x-15)+10)
knob=lambda x:ease((x%T-.10)/2.4)-ease((x%T-4.45)/2.6)          # the same clock as the picture
shut=lambda x:sum(knob(x-.15-d)*w for d,w in((0,.45),(.12,.35),(.25,.20)))   # the cloth, a moment behind the knob
pace=lambda x:np.clip(abs(shut(x+.01)-shut(x-.01))/.02/.72,0,1)   # 0 at rest, 1 at the fastest moment
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));np.add.at(b,(int(round(t0*SR))+np.arange(len(x)))%N,x)
def even(x,s=.25,p=.7):   # hold a recording level so only the curtain's own pace shapes it
    e=np.sqrt(uniform_filter1d((x**2).mean(1),int(s*SR)))+1e-5;return x*((e/np.median(e))**-p)[:,None]
def cut(k,a,b,lo,hi):
    x=even(flt(load(k),lo,hi)[int(a*SR):int(b*SR)]);return x/rms(x)
def reach(x,n):   # overlap a recording with itself until it is n seconds long
    M=int(n*SR);X=int(.35*SR);y=x.copy()
    while len(y)<M:
        u=np.linspace(0,1,X)[:,None];y=np.concatenate([y[:-X],y[-X:]*np.sqrt(1-u)+x[:X]*np.sqrt(u),x[X:]])
    return y[:M]
# the curtain: a door gliding on its rail, cloth brushing past, and a few rings, all as loud as the cloth is fast
for t0,n,a,b in((.10,2.95,.95,2.95),(4.45,3.15,5.75,7.45)):
    q=t0+np.arange(int(n*SR))/SR;p=pace(q)[:,None]
    x=reach(cut('413028',a,b,190,3600),n)[:len(q)];add('rail',x*p**1.1*db(-25),t0)
    x=reach(cut('14186',.95,3.05,320,7000),n)[:len(q)];add('cloth',x*p**.8*db(-23),t0)
    x=reach(cut('345102',.82,1.52,1400,6500),n)[:len(q)];add('rings',x*p**1.8*db(-38),t0)
# the switch: a small click as it lets go and as it lands
k=flt(load('340520'),320,7000);k=k[:int(.16*SR)]/abs(k).max();k[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None];j=int(np.argmax(abs(k).max(1)))/SR
for t0,g in((.22,-19),(2.22,-12),(4.60,-18),(6.76,-12.5)):add('switch',k*db(g),t0-j)
# the sea through the open window; the closed curtain takes the brightness off it
s=load('425072');s=flt(s,130,9000)[int(5.0*SR):];s=even(s[:int(9.3*SR)],1.2,.75);X=int(1.2*SR);b=s[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+s[N:N+X]*np.sqrt(1-u);b=b/rms(b)
lo=sosfiltfilt(butter(2,520,'lp',fs=SR,output='sos'),np.concatenate([b,b,b]),axis=0)[N:2*N];c=shut(t)[:,None];lay['sea']=(b*(1-c)+lo*c*.55)*db(-25)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%8s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T-.2,.25)))
