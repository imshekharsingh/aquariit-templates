import numpy as np,os
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=230/30;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
lv=lambda x:1-ss(1.45,2.45,x)+.34*ss(2.95,3.35,x)+.33*ss(3.80,4.20,x)+.33*ss(4.65,5.05,x)   # the dial, the same as the picture
LV=lv(t);lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
# the drum: one kettledrum, six real strengths from very soft to very loud; its skin and body lifted so a phone can play it
d=load('24822');body=flt(d,55,12000)+1.6*flt(d,170,900)+1.2*flt(d,1200,6000)
on=(.14,3.16,7.53,12.27,17.23,22.44)
def drum(k,t0,g):
    a=int((on[k]-.03)*SR);x=body[a:a+int(1.5*SR)].copy();e=abs(x).max(1);j=int(np.argmax(e>.12*e.max()));x=x[max(0,j-int(.004*SR)):][:int(1.4*SR)];q=np.arange(len(x))/SR
    x*=(np.minimum(1,q/.003)*np.exp(-q/.55)*(1-ss(1.0,1.4,q)))[:len(x),None];add('drum',x/abs(x).max()*db(g),t0-.004)
for t0,k,g in((.35,4,-7),(1.20,3,-9),(2.05,1,-20),(3.75,1,-15),(4.60,2,-10.5),(5.45,5,-5),(6.30,4,-7),(7.15,4,-7)):drum(k,t0,g)
# the liquid: a hand moving in a bathtub, a short run of it after each hit, longer while it sinks and rises
w=flt(load('399583'),350,8000);w=w/abs(w).max()
def slosh(a,n,t0,g):
    x=w[int(a*SR):int((a+n)*SR)].copy();q=np.arange(len(x))/SR;x*=(ss(0,.05,q)*(1-ss(n*.45,n,q)))[:,None];add('liquid',x/rms(x)*db(g-3),t0)
for t0,a,g in((.36,.32,-31),(1.21,.62,-33),(3.76,3.4,-34),(4.61,3.3,-32),(5.46,.32,-30),(6.31,.62,-32),(7.16,.45,-32)):slosh(a,.62,t0,g)
slosh(1.35,1.1,1.50,-31)
r=flt(load('207129')[8*SR:],150,700);X=int(.6*SR);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-52)
m=sum(lay.values());G=10**(float(open('gain').read())/20) if os.path.exists('gain') else 1
e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.72/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T-.2,.25)))
S=abs(np.fft.rfft(m[:,0]))**2;fr=np.fft.rfftfreq(N,1/SR);print('share below 150 Hz %.2f, 150 to 1000 %.2f, above %.2f'%tuple(S[(fr>=a)&(fr<b)].sum()/S.sum() for a,b in((0,150),(150,1000),(1000,24000))))
