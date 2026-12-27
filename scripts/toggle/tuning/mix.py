import numpy as np,os
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=8.0;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
# the dial, the same as the picture
ST=(91.5,97.3,104.9);F=np.full(N,ST[2]);mx=lambda a,b,k:a+(b-a)*k
F=mx(F,ST[1],ss(.20,.95,t));F=mx(F,ST[0],ss(2.25,3.0,t));F=mx(F,ST[2],ss(4.25,5.35,t))
on=np.max([np.exp(-((F-s)/.62)**2) for s in ST],0);NO=1-on
# how much sand is in the air: jumps with the dial, then rains out over about a second
air=np.zeros(N);x=0.0;a_=np.exp(-1/(.05*SR));r_=np.exp(-1/(.42*SR))
for p in range(2):
    for i in range(N):
        k=a_ if NO[i]>x else r_;x=NO[i]+(x-NO[i])*k;air[i]=x
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
X=int(.6*SR)
def loop(a,lo,hi):
    a=flt(a,lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
# sand: a real sand shaker, spun slowly
s=load('219637')[int(.4*SR):];s=np.stack([s[:,0],np.roll(s[:,1],int(.011*SR))],1)
lay['sand']=loop(s,350,9000)*db(-22)*(air**1.25)[:,None]
lay['grains']=loop(s,900,7000)*db(-50)
# the space between stations: the hiss of a worn record
c=load('102698')[int(4.3*SR):];c=np.concatenate([c,c[::-1],c])
lay['hiss']=loop(c,250,6000)*db(-31)*NO[:,None]
# the dial: single clicks of a real camera dial, one for each whole number that passes the needle
d=flt(load('412546'),400,9000);e=uniform_filter1d(abs(d).max(1),int(.004*SR));ck=[]
for w in(.4,.7,.9,1.7,2.0):
    j=int(w*SR);k=j+e[j-int(.05*SR):j+int(.13*SR)].argmax()-int(.05*SR);y=d[k-int(.006*SR):k+int(.05*SR)].copy();y*=np.minimum(1,np.minimum(np.arange(len(y))/(.003*SR),(len(y)-np.arange(len(y)))/(.02*SR)))[:,None];ck.append(y/abs(y).max())
f2=np.floor(F);n=0
for i in np.nonzero(np.diff(f2))[0]:add('dial',ck[n%5]*db(-19+(n*7%5)*.7),i/SR-.006);n+=1
# each station makes the plate ring: a real wine glass, three notes
def ring(k,t0,L,g,dc=.62):
    w=flt(load(k),250,4500);j=abs(w).max(1).argmax();w=w[max(0,j-int(.01*SR)):][:int(L*SR)];e=uniform_filter1d(np.sqrt((w**2).mean(1)),int(.03*SR));q=np.arange(len(w))/SR
    w=w/(e+.004*e.max())[:,None]*(np.exp(-q/dc)*ss(0,.05,q)*(1-ss(L-.5,L,q)))[:,None];add('ring',w/abs(w).max()*db(g),t0)
ring('255650',.88,1.5,-11);ring('255662',2.93,1.5,-11);ring('255654',5.27,2.6,-10.5,.95)
m=sum(lay.values());G=10**(float(open('gain').read())/20) if os.path.exists('gain') else 1
e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.6/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.64,.64)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max(),'clicks',n);wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
S=abs(np.fft.rfft(m[:,0]))**2;fr=np.fft.rfftfreq(N,1/SR);print('share below 250 Hz %.3f'%(S[fr<250].sum()/S.sum()))
