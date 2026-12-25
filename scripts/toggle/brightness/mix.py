import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=6.0;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
LV=(.60*ss(.26,1.26,t)+.40*ss(1.06,2.06,t))*(1-ss(3.30,4.75,t));L=LV[:,None]  # the level, the same as the picture
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
wide=lambda x,d:np.stack([x[:,0],np.roll(x[:,0],int(d*SR))],1)
X=int(.7*SR)
def loop(a,lo,hi):
    a=flt(a,lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
# morning outside: a hum behind the wall at first, clear birds as the light comes up
b=wide(load('182503')[int(3.0*SR):][:N+SR],.012)
lay['behind']=loop(b,250,1500)*db(-43)*(1-L)
lay['birds']=loop(b,600,12000)*db(-23)*L**1.5
lay['room']=loop(load('207129')[8*SR:],150,700)*db(-52)
# the slide: a real glass door gliding, as loud as the level is moving
sp=abs(np.gradient(LV,1/SR));sp=sp/sp.max()
g=flt(load('378866'),160,7000)
for a,t0,n,d in((3.45,.26,1.85,-13),(.85,3.30,1.50,-14)):
    x=g[int(a*SR):int((a+n)*SR)].copy();e=uniform_filter1d(np.sqrt((x**2).mean(1)),int(.12*SR))[:,None];x=x/(e+.15*e.max());i=int(t0*SR);x*=(sp[i:i+len(x)]**.7)[:,None];add('slide',x/abs(x).max()*db(d),t0)
# it meets the top of the glass: one soft tap and the ring of a real wine glass
c=flt(load('427389'),150,7000);c=c[max(0,abs(c).max(1).argmax()-int(.006*SR)):][:int(.3*SR)];c=c/abs(c).max()*np.linspace(1,0,len(c))[:,None]
w=flt(load('255650'),200,5000);w=w[max(0,abs(w).max(1).argmax()-int(.004*SR)):][:int(1.6*SR)];w=w/abs(w).max();w*=np.linspace(1,0,len(w))[:,None]
add('tap',c*db(-15),1.98);add('glass',w*db(-17),1.98);add('tap',c*db(-20),4.62)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.78/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.82,.82)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
