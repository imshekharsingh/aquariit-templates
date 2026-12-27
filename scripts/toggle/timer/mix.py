import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=231/30;N=int(round(T*SR));OFF=6.95
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
lay={}
def add(n,x,t0):# t0 on the timer's own clock: 0 = five seconds left, 5 = nought, 6 = the fan opens
    b=lay.setdefault(n,np.zeros((N,2)));np.add.at(b,(int(round((t0-OFF)*SR))+np.arange(len(x)))%N,x)
# one real tick for every second that goes, on the change of the number
c=flt(load('417593'),260,9000);k=0
for t0,a in((.70,0),(1.70,1.0),(2.70,2.0),(3.70,3.0),(4.70,4.0)):
    x=c[int(max(0,a-.08)*SR):int((a+.32)*SR)];j=int(np.argmax(abs(x).max(1)));x=x[max(0,j-int(.006*SR)):][:int(.20*SR)].copy();q=np.arange(len(x))/SR;x*=(np.minimum(1,q/.002)*(1-ss(.10,.19,q)))[:,None];x/=abs(x).max();add('tick',x*db(-12),t0)
def even(k,a,n,lo,hi):
    x=flt(load(k),lo,hi)[int(a*SR):int((a+n)*SR)];e=np.sqrt(uniform_filter1d((x**2).mean(1),int(.25*SR)))+1e-5;return x/e[:,None]
# the paper folding: a slow run of cards, very soft
x=even('217503',.35,2.0,420,7000);X=int(.4*SR);L=int(5.0*SR);y=np.zeros((L,2));p=0
while p<L:
    z=x.copy();q=np.arange(len(z));w=np.sqrt(np.minimum(1,q/X)*np.minimum(1,(len(z)-q)/X))[:,None];m=min(len(z),L-p);y[p:p+m]+=(z*w)[:m];p+=len(z)-X
q=np.arange(L)/SR;add('fold',np.tanh(.5*y)/.5*(ss(0,.5,q)*(1-ss(4.3,5.0,q)))[:,None]*db(-36),0)
# the sweep open: one real riffle, following the speed of the fan
q=np.arange(int(1.5*SR))/SR;u=q/1.5;sp=(30*u*u*(1-u)**2)/1.875
x=even('217503',.35,1.5,380,6500);add('open',np.tanh(.55*x)/.55*(sp**1.1)[:,None]*db(-16.5),6.0)
x=even('96130',0,.48,300,5000);q2=np.arange(len(x))/SR;add('open',np.tanh(.5*x)/.5*(ss(0,.18,q2)*(1-ss(.2,.48,q2)))[:,None]*db(-20),6.52)
# nought: the little bell from a reception desk, played lower and softer, left to ring
b=load('434627');b=resample_poly(b,3,2,axis=0);b=flt(b,350,6500);j=int(np.argmax(abs(b).max(1)));b=b[max(0,j-int(.004*SR)):];q=np.arange(len(b))/SR;b=b/abs(b).max()*(np.minimum(1,q/.003)*(1-ss(q[-1]-.4,q[-1],q)))[:,None];add('bell',b*db(-11.5),5.0)
r=flt(load('207129')[8*SR:],150,700);X=int(.6*SR);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.72/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T-.2,.25)))
S=abs(np.fft.rfft(m[:,0]))**2;fr=np.fft.rfftfreq(N,1/SR);print('share below 250 Hz %.2f, 250 to 1000 %.2f, 1000 to 4000 %.2f, above %.2f'%tuple(S[(fr>=a)&(fr<b)].sum()/S.sum() for a,b in((0,250),(250,1000),(1000,4000),(4000,24000))))
