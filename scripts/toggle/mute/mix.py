import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=7.4;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
rms=lambda x:np.sqrt((x**2).mean())+1e-9
ev=[list(map(float,l.split())) for l in open('ev.txt') if l.strip()]
# one harp, lowest string at the top: G1 D2 A2 C3 E3 G3 B3 D4 A4
H='373554 373564 373555 373562 373567 373572 373559 373565 373556'.split();lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
for i,(k,(_,off,on)) in enumerate(zip(H,ev)):
    F0=(49,73,110,131,165,196,247,294,440)[i];a=flt(load(k),F0*.8,min(9000,F0*9));p=abs(a).max(1).argmax();e=uniform_filter1d((a**2).mean(1),int(.02*SR));s=max(0,p-int(.012*SR));a=a[s:]
    dur=off+T-on;n=int((dur+.55)*SR);a=np.pad(a,((0,max(0,n-len(a))),(0,0)))[:n];q=np.arange(n)/SR
    # the harp fades faster than the picture: hold the ring up gently, more for the short high strings, so there is something left to silence
    env=np.sqrt(np.maximum(uniform_filter1d((a**2).mean(1),int(.3*SR)),1e-12));ref=np.sqrt((a[int(.05*SR):int(.5*SR)]**2).mean());want=ref*(.42+.58*np.exp(-q/.7));g=np.clip(want/env,1,(6,6,6,8,8,8,14,18,20)[i]);g=uniform_filter1d(g,int(.3*SR));a=a*g[:,None]
    a/=rms(a[int(.02*SR):int(.6*SR)]);a[:int(.003*SR)]*=np.linspace(0,1,int(.003*SR))[:,None]
    a*=np.where(q<dur,1,np.exp(-(q-dur)/.055))[:,None]*(1-ss(dur+.40,dur+.55,q))[:,None]
    pan=(-.18,.14,-.10,.18,-.05,.10,-.15,.05,.15)[i];a*=np.array([1-pan,1+pan])*10**((-29-(i<1)*2+(i>6)*1.5)/20)
    z=a[int((dur-.5)*SR):int(dur*SR)].mean(1);Z=abs(np.fft.rfft(z*np.hanning(len(z)),SR))**2;tone=sum(Z[int(F0*h-6*h**.5):int(F0*h+6*h**.5)+1].sum() for h in range(1,7));print(k,F0,'level before mute %.0f dB, tone over rest %.0f dB'%(20*np.log10(rms(z)),10*np.log10(tone/max(Z.sum()-tone,1e-9))),'boost',g.max().round(1))
    add('harp',a,on-.012)
s=flt(load('325585'),180,3200);s/=rms(s)
def slide(t0,t1,db):
    n=int((t1-t0)*SR);x=s[int(.35*SR):int(.35*SR)+n];q=np.linspace(0,1,len(x));add('slide',x*(np.sin(np.pi*q)**.8)[:,None]*10**(db/20),t0)
slide(.65,2.45,-43);slide(4.65,5.68,-43)
c=flt(load('414763'),90,3500);c=c[max(0,abs(c).max(1).argmax()-int(.01*SR)):][:int(.3*SR)];c=c/abs(c).max()
add('stop',c*10**(-17/20),2.47);add('stop',c*10**(-24/20),5.67)
r=flt(load('207129'),150,500)[8*SR:];X=int(.6*SR);b=r[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+r[N:N+X]*np.sqrt(1-w);lay['room']=b/rms(b)*10**(-60/20)*(1-ss(2.45,3.1,t)*(1-ss(4.35,4.65,t)))[:,None]
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.78/e),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.82,.82)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,v in[*lay.items(),('all',m)]:print(n,' '.join('%.0f'%(20*np.log10(rms(v[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
