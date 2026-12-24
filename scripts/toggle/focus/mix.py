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
def pull(t):  # the same turn as the picture
    a=ss(.22,1.75,t);b=ss(1.65,2.25,t);return (1+(-.030-1)*a)*(1-b)+ss(4.4,5.9,t)
DF=pull(t);S=1-ss(0,.80,abs(DF))  # how sharp the world is
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
def bed(k,lo,hi,at):
    X=int(.7*SR);a=load(k)[int(at*SR):];a=flt(a[:N+X],lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
wide=lambda x,d:np.stack([x[:,0],np.roll(x[:,0],int(d*SR))],1)  # one microphone spread a little between the ears
db=lambda d:10**(d/20)
# the street heard through a blur (only its low hum), and the same street clear
rain=wide(load('50061')[int(4.8*SR):int(4.8*SR)+N+SR],.011);X=int(.7*SR)
def loop(a,lo,hi):
    a=flt(a,lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
C=S[:,None]
lay['far']=loop(wide(load('396489')[SR:SR+N+SR],.013),130,950)*db(-31)*(1-.35*C)
lay['cars']=loop(wide(load('396488')[SR:SR+N+SR],.017),250,3800)*db(-37)*C**1.5
lay['rain']=loop(rain,350,13000)*db(-27)*C**1.8
lay['drops']=loop(wide(load('396483')[int(.6*SR):int(.6*SR)+N+SR],.007),900,14000)*db(-33)*C**2.5
# the ring: a soft drag of metal, faster turn = louder
v=np.abs(np.gradient(DF,t));v/=v.max();s=flt(load('325585'),160,2600)[int(.35*SR):];s=np.concatenate([s]*(N//len(s)+1))[:N];lay['ring']=s/rms(s)*db(-42)*v[:,None]**.7
# a click each time a distance mark passes the orange line
d=load('412546');D=[.71,.96,1.75,2.03,3.14]
rot=np.degrees(-.05+1.30*DF);k=0
for A in(-54,-37,-20,-4):
    z=rot+A;c=np.where(np.sign(z[:-1])!=np.sign(z[1:]))[0]
    for i in c:
        o=int(D[k%5]*SR);w=d[o-int(.03*SR):o+int(.16*SR)];p=abs(w).max(1).argmax();p0=max(0,p-int(.006*SR));w=flt(w,180,9000)[p0:];w=w/abs(w).max();w*=np.linspace(1,0,len(w))[:,None];sp=min(1,.45+.6*v[i]);add('clicks',w*db(-15)*sp,i/SR-.006);k+=1;print('click',A,round(i/SR,3))
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.78/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.82,.82)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
