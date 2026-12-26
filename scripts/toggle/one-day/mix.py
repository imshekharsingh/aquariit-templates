import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
from scipy.interpolate import PchipInterpolator
SR=48000;T=13.4;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
# the handle, the same path as the picture
KT=[-.4,.12,1.3,2.7,3.75,4.45,5.15,5.85,6.75,8.75,9.75,10.55,11.45,12.3,13.0,13.8];KU=[.335,.335,.385,.452,.505,.62,.90,1.045,1.185,1.20,1.50,1.90,2.045,2.20,2.335,2.335]
u=PchipInterpolator(KT,KU)(t);sp=np.gradient(u,1/SR)
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
X=int(.9*SR)
def loop(a,lo,hi):
    a=flt(a,lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
def even(b,s=2.):
    # keep the swell of the waves, take out the biggest jumps
    e=np.sqrt(uniform_filter1d((b**2).mean(1),int(s*SR),mode='wrap'))[:,None];return b/e**.6
day=(1-ss(3.55,4.35,t)+ss(10.3,11.6,t))[:,None]          # the sea in daylight; it falls quiet as the sun goes under
night=(ss(4.72,5.7,t)*(1-ss(10.1,11.2,t)))[:,None]        # the sea at night
lay['sea']=even(loop(load('77468'),140,9000))*db(-25)*np.maximum(day,db(-26))
lay['night']=even(loop(load('425072')[int(3.2*SR):],160,5000))*db(-30)*night
# gulls: over the afternoon and again at dawn, far away
g=flt(load('331685'),900,7000);g=g/rms(g)
for a,n,t0,d in((2.6,2.6,1.0,-31),(6.6,2.0,11.35,-31)):
    x=g[int(a*SR):int((a+n)*SR)].copy();w=int(.35*SR);x[:w]*=np.linspace(0,1,w)[:,None];x[-w:]*=np.linspace(1,0,w)[:,None];add('gulls',x*db(d),t0)
# the ring turns in small steps, each one the tick of a real mantel clock
c=flt(load('198965'),350,9000);e=uniform_filter1d(abs(c).max(1),int(.003*SR));pk=[];s=e[:int(9*SR)].copy()
for _ in range(10):
    i=int(s.argmax());pk.append(i);s[max(0,i-int(.16*SR)):i+int(.16*SR)]=0
tk=[]
for i in sorted(pk):
    x=c[max(0,i-int(.008*SR)):][:int(.11*SR)].copy();x*=(ss(0,.006,np.arange(len(x))/SR)*np.exp(-np.arange(len(x))/SR/.035))[:,None];tk.append(x/abs(x).max())
st=np.arange(np.ceil(u[0]*28),u[-1]*28+1e-6)/28
for k,q in enumerate(st):
    i=int(np.searchsorted(u,q))
    if i>=N or i==0:continue
    p=(q*2)%2;under=.5<(q%1)<.98;pan=np.cos(np.pi*(1-2*q))*.35
    add('ticks',tk[(k*3)%len(tk)]*db(-15.5-(7 if under else 0)-3*min(1,sp[i]/.5))*np.array([1-max(0,pan),1+min(0,pan)]),i/SR)
# the lamp: one crisp click of a real switch, nothing low under it and no tail
l=load('340520');l=sosfiltfilt(butter(3,320,'hp',fs=SR,output='sos'),l,axis=0)
j=int(abs(l[:int(.15*SR)]).max(1).argmax());x=l[max(0,j-int(.012*SR)):j+int(.10*SR)].copy();n=len(x);o=min(j,int(.012*SR))
x[:int(.003*SR)]*=np.linspace(0,1,int(.003*SR))[:,None];w=int(.05*SR);x[-w:]*=(np.linspace(1,0,w)**1.5)[:,None];add('lamp',x/abs(x).max()*db(-12.5),6.95-o/SR)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.72/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.8,.8)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max(),'ticks',len(st));wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.4)*SR)]))) for a in np.arange(0,T-.1,.4)))
