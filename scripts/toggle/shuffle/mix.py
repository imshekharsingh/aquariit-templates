import numpy as np,os
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=228/30;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));np.add.at(b,(int(round(t0*SR))+np.arange(len(x)))%N,x)
# the button: one real click each way, short, nothing low under it
c=flt(load('414763'),280,9000);j=int(np.argmax(abs(c).max(1)));c=c[max(0,j-int(.004*SR)):][:int(.14*SR)];c*=np.exp(-np.arange(len(c))/SR/.04)[:,None];c/=abs(c).max()
add('button',c*db(-9),3.48);add('button',resample_poly(c,9,10,axis=0)*db(-9),7.28)
# single taps cut from sweets rolling and shaken in a plastic tub
A={k:flt(load(k),380,11000).mean(1) for k in('398886','398890')};B=[]
for k,ts in(('398886',(.93,1.24,1.45,2.05,2.44)),('398890',(.37,.49,.62,.73,.98,1.06))):
    for a in ts:
        i=int((a-.01)*SR);x=A[k][i:i+int(.08*SR)].copy();j=int(np.argmax(abs(x)));x=x[max(0,j-int(.0015*SR)):][:int(.055*SR)];q=np.arange(len(x))/SR;x*=np.minimum(1,q/.001)*np.exp(-q/.016)*(1-ss(.035,.05,q));B.append(x/abs(x).max())
# the glide: a toy car really rolling on a wooden floor, its own swell taken out, then made to follow the speed of the rings; sweets rolling in a tub on top for the balls
def even(k,a,n,lo,hi):
    x=flt(load(k),lo,hi)[int(a*SR):int((a+n)*SR)];e=np.sqrt(uniform_filter1d((x**2).mean(1),int(.30*SR)))+1e-5;return x/e[:,None]
q=np.arange(int(3.2*SR))/SR;sp=np.zeros(len(q))
for k in range(10):
    u=np.clip((q-.055*k)/2.6,0,1);sp+=12*u*(1-u)**2/17.8
for t0,k,a in((7.30,'420403',1.0),(3.50,'420402',1.35)):
    x=even(k,a,3.2,230,5200);add('roll',np.tanh(.6*x)/.6*(sp**1.25)[:,None]*db(-17),t0)
    x=even('398886',4.45 if k=='420403' else 5.6,3.2,900,9000);add('beads',np.tanh(.5*x)/.5*(sp**1.6)[:,None]*db(-25),t0)
# each ring settling: one soft tap, from the button outwards
    for r in range(10):
        y=resample_poly(B[(3*r)%len(B)],20,16+r if t0>5 else 25-r);p=.45*(-1)**r;add('settle',np.stack([y*np.sqrt((1-p)/2),y*np.sqrt((1+p)/2)],1)*db(-9-.4*r),t0+2.02+.085*r)
r=flt(load('207129')[8*SR:],150,700);X=int(.6*SR);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20) if os.path.exists('gain') else 1
e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.72/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T-.2,.25)))
S=abs(np.fft.rfft(m[:,0]))**2;fr=np.fft.rfftfreq(N,1/SR);print('share below 250 Hz %.2f, 250 to 1000 %.2f, 1000 to 4000 %.2f, above %.2f'%tuple(S[(fr>=a)&(fr<b)].sum()/S.sum() for a,b in((0,250),(250,1000),(1000,4000),(4000,24000))))
