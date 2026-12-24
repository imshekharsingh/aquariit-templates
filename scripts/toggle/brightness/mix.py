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
OP=ss(.42,1.55,t)*(1-ss(4.22,5.25,t));O=OP[:,None]  # how far open the blind is, the same as the picture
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
# outside: garden birds, a hum through the closed blind and clear once it is open
b=load('182503')[int(3.0*SR):];b=wide(b[:N+SR],.012)
lay['behind']=loop(b,250,1500)*db(-45)*(1-O)
lay['birds']=loop(b,600,12000)*db(-25)*(.0+O**1.6)
lay['room']=loop(load('207129')[8*SR:],150,700)*db(-52)
# the blind: its own cord and slats, recorded from a real one
B=flt(load('125394'),230,11000)
def cut(a,n,t0,g,fi=.01,fo=.25):
    x=B[int(a*SR):int((a+n)*SR)].copy();q=np.arange(len(x))/SR;x*=(ss(0,fi,q)*(1-ss(n-fo,n,q)))[:,None];add('blind',wide(x,.0004)/abs(x).max()*db(g),t0)
cut(3.36,.42,.22,-12,.01,.2);cut(4.02,1.10,.50,-11,.06,.35)
cut(3.36,.42,4.02,-13,.01,.2);cut(7.02,1.05,4.30,-13,.05,.4)
# the lacquered pull knocks the wall softly as it is let go
c=flt(load('414763'),90,3500);c=c[max(0,abs(c).max(1).argmax()-int(.01*SR)):][:int(.25*SR)];c=c/abs(c).max()*np.linspace(1,0,len(c[:int(.25*SR)]))[:,None]
add('knock',c*db(-19),1.36);add('knock',c*db(-29),1.80);add('knock',c*db(-20),5.16);add('knock',c*db(-30),5.60)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.78/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.82,.82)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
