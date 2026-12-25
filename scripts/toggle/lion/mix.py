import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=6.8;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
rms=lambda x:np.sqrt((x**2).mean())+1e-9
TP,TR=.42,4.75
S=ss(1.38,2.62,t)*(1-ss(TR+.02,TR+.95,t));K=ss(TP+.02,TP+.42,t)*(1-ss(TR+.92,TR+1.32,t))  # how sharp the world is, and whether the square holds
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
# the night heard through a blur, and the same night clear: crickets by a lake
b=wide(load('363112')[int(.5*SR):][:N+SR],.012);C=S[:,None]
lay['far']=loop(b,140,900)*db(-36)*(1-.5*C)
lay['night']=loop(b,900,11000)*db(-29)*(.10+.12*K[:,None]+.78*C**1.3)
lay['room']=loop(load('207129')[8*SR:],150,700)*db(-48)
# the lens: a real autofocus motor, once for the eyes, once for the rest, once going back
M=flt(load('116608'),220,6500)
def motor(a,n,t0,g):
    x=M[int(a*SR):int((a+n)*SR)].copy();q=np.arange(len(x))/SR;x*=(ss(0,.05,q)*(1-ss(n-.10,n,q)))[:,None];add('motor',wide(x/abs(x).max(),.0005)*db(g),t0)
motor(2.32,.40,TP+.03,-16);motor(2.75,.95,1.42,-13);motor(2.32,.90,TR+.05,-17)
# it holds: two clicks of a real camera dial
d=flt(load('412546'),180,9000)
def click(a,t0,g):
    w=d[int((a-.03)*SR):int((a+.16)*SR)];p=max(0,abs(w).max(1).argmax()-int(.005*SR));w=w[p:]/abs(w).max();w=w*np.linspace(1,0,len(w))[:,None];add('click',w*db(g),t0)
click(1.75,TP+.40,-6);click(2.03,TP+.47,-11);click(3.14,2.60,-13);click(1.75,TR+1.28,-13)
c=flt(load('414763'),90,3500);c=c[max(0,abs(c).max(1).argmax()-int(.008*SR)):][:int(.25*SR)];c=c/abs(c).max()*np.linspace(1,0,len(c))[:,None]
g=flt(load('427389'),200,7000);g=g[max(0,abs(g).max(1).argmax()-int(.006*SR)):][:int(.3*SR)];g=g/abs(g).max()*np.linspace(1,0,len(g))[:,None]
add('press',c*db(-15),TP-.03);add('press',g*db(-20),TP);add('press',c*db(-19),TR-.03);add('press',g*db(-24),TR)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.78/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.82,.82)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
