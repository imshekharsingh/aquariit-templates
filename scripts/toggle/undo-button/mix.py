import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=7.0;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
rms=lambda x:np.sqrt((x**2).mean())+1e-9
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
def bed(k,lo,hi,at):
    X=int(.7*SR);a=load(k)[int(at*SR):];a=flt(a[:N+X],lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
wide=lambda x,d:np.stack([x[:,0],np.roll(x[:,0],int(d*SR))],1)  # one microphone spread a little between the ears
db=lambda d:10**(d/20)
X=int(.7*SR)
def loop(a,lo,hi):
    a=flt(a,lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
# still water in a quiet room
lay['room']=loop(load('207129')[8*SR:],120,650)*db(-50)
W=load('411761')
def cut(n,a,d,t0,g,lo,hi,fi,fo,rev=False,shape=None):
    x=flt(W[int(a*SR):int((a+d)*SR)],lo,hi);q=np.arange(len(x))/SR;x=x*(ss(0,fi,q)*(1-ss(d-fo,d,q)))[:,None]
    if shape is not None:x=x*shape(q/d)[:,None]
    x=wide(x/abs(x).max(),.0009)
    if rev:x=x[::-1]
    add(n,x*db(g),t0)
TP,HOME,TB=.46,2.12,3.55
# undo: real water played backwards, swelling until the last wisp is home
def back(n,g,lo,hi):
    x=flt(W[int(1.28*SR):int(3.78*SR)],lo,hi);q=np.linspace(0,1,len(x));x=x*((1-q)**1.1*ss(0,.012,q))[:,None];x=resample_poly(x,5,8,axis=0)[::-1];add(n,wide(x/abs(x).max(),.0009)*db(g),HOME-len(x)/SR)
back('undo',-15,300,5200)
# the last wisp goes in: one low gulp, then two small rocks of the liquid in the glass
def gulp(t0,g,r):
    x=flt(W[int(5.58*SR):int(5.88*SR)],160,5000);x=resample_poly(x,int(100*r),100,axis=0);q=np.arange(len(x))/SR;x=x*(ss(0,.004,q)*(1-ss(q[-1]-.12,q[-1],q)))[:,None];add('gulp',wide(x/abs(x).max(),.0006)*db(g),t0)
gulp(HOME-.03,-9,1.55);gulp(HOME+.42,-23,1.25);gulp(HOME+.84,-29,1.35)
# the ink slipping out again: the same water forwards, much softer
cut('out',1.28,2.50,TB+.10,-24,300,3000,.05,1.6,shape=lambda p:1-.62*p)
# the cloud itself: one real stream
f=loop(wide(load('394304')[SR:SR+N+SR],.009),260,4200);f2=loop(wide(load('394304')[SR:SR+N+SR],.009),120,900)
e0=.10*(1-ss(.3,.6,t))+.10*ss(5.6,7.0,t);e2=ss(.50,HOME-.05,t)**1.8*(1-ss(HOME-.05,HOME+.04,t));e1=.55*ss(TB+.05,TB+.5,t)*np.exp(-np.maximum(t-TB-.6,0)/.9)
lay['flow']=(f*.8*(e1**1.3+e2+e0)[:,None]+f2*.75*(e1+e2+e0)[:,None])*db(-22)
# the glass button under the thumb
c=flt(load('414763'),90,3500);c=c[max(0,abs(c).max(1).argmax()-int(.008*SR)):][:int(.25*SR)];c=c/abs(c).max()*np.linspace(1,0,len(c))[:,None]
g=flt(load('427389'),200,7000);g=g[max(0,abs(g).max(1).argmax()-int(.006*SR)):][:int(.3*SR)];g=g/abs(g).max()*np.linspace(1,0,len(g))[:,None]
add('press',c*db(-15),TP-.03);add('press',g*db(-22),TP);add('press',c*db(-24),TB-.03)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.78/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.82,.82)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
