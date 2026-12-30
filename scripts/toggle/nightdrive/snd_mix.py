NAME='drive';TT=14.
import sys,subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=TT;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'snd/{k}.flac','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True,check=True).stdout,'<f4').astype(float);return a.reshape(-1,2)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
def ease(x):
    x=np.clip(x,0,1);return x*x*x*(x*(6*x-15)+10)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));np.add.at(b,(int(round(t0*SR))+np.arange(len(x)))%N,x)
def even(x,s=.25,p=.7):
    e=np.sqrt(uniform_filter1d((x**2).mean(1),int(s*SR)))+1e-5;return x*((e/np.median(e))**-p)[:,None]
def reach(x,n):
    M=int(n*SR);X=int(.35*SR);y=x.copy()
    while len(y)<M:
        u=np.linspace(0,1,X)[:,None];y=np.concatenate([y[:-X],y[-X:]*np.sqrt(1-u)+x[:X]*np.sqrt(u),x[X:]])
    return y[:M]
def pitch(x,semi):
    r=2**(semi/12);q=np.arange(0,len(x)-1,r);return np.stack([np.interp(q,np.arange(len(x)),x[:,c])for c in(0,1)],1)
def start(x):
    e=abs(x).max(1);return x[max(0,int(np.argmax(e>.25*e.max()))-int(.004*SR)):]

def warp(x,r):
    q=np.cumsum(r);q=q[q<len(x)-1];return np.stack([np.interp(q,np.arange(len(x)),x[:,c])for c in(0,1)],1)


def cut(k,a,b,lo=130,hi=9000,fi=.01,fo=.08):
    y=load(k)[int(a*SR):int(b*SR)]; y=flt(np.concatenate([np.zeros((2000,2)),y,np.zeros((2000,2))]),lo,hi)[2000:-2000]; v=np.arange(len(y))/SR; L=len(y)/SR
    return y*(np.minimum(1,v/fi)*np.minimum(1,(L-v)/fo))[:,None]
nm=lambda x:x/abs(x).max(); nr=lambda x:x/rms(x)
def put(n,x,t0,d,pan=0.): add(n,x*db(d)*np.array([1-pan,1+pan]),t0)

def soft(x):
    e=maximum_filter1d(abs(x).max(1),int(.004*SR)); q=uniform_filter1d(np.minimum(1,(np.percentile(e,85)*1.3)/np.maximum(e,1e-9)),int(.004*SR)); return nm(x*q[:,None])
peak=lambda x,g,semi=0: nm(start(pitch(x,semi)))


from scipy.interpolate import PchipInterpolator
import math
K_=np.array([(0,0),(1.6,10),(6.5,17.5),(3.5,28),(10,36),(20,33),(25,23),(35,21),(41,10),(34,1),(26,-4),(22,-14),(11,-17),(0,-12),(0,0)],float)*.60
from scipy.interpolate import CubicSpline
c_=np.r_[0,np.cumsum(np.hypot(*np.diff(K_,axis=0).T))]; q_=CubicSpline(c_,K_,bc_type='periodic')(np.linspace(0,c_[-1],6001)); L_=np.cumsum(np.hypot(*np.diff(q_,axis=0).T))[-1]; SD=42.
SS=PchipInterpolator(*zip((0,0.),(.25,.22),(1.0,3.0),(2.2,10.),(4.2,24.),(5.9,37.4),(6.75,SD),(6.9,SD),(8.15,SD),(8.3,SD+.05),(9.2,SD+5.5),(10.9,L_-14.),(12.0,L_-5.6),(12.75,L_-1.0),(13.25,L_-.04),(14.0,L_)))
v=np.maximum(0,np.gradient(SS(t),1/SR)); v=np.maximum(0,uniform_filter1d(v,6000,mode='wrap'))/9.
def bed(x,n=15.):
    x=reach(x,n+.6); F=np.linspace(0,1,SR//2)[:,None]; x[:SR//2]=x[:SR//2]*np.sqrt(F)+x[N:N+SR//2]*np.sqrt(1-F); return nr(x[:N])
# a small engine: the real one, two gears higher, its pitch follows the speed
def motor(k,semi,lo,hi):
    x=load(k); x=reach(x,60.); r=2**(semi/12)*(1+.30*np.minimum(1.2,v)); y=warp(x,r)
    y=y[:N]; f=np.tanh(2.2*nr(flt(y,40,1500))); return nr(flt(f,lo,hi))
run_=smooth_=np.minimum(1,v*1.5)
on=ss(.02,.20,t)*(1-ss(13.36,13.50,t))
add('motor',motor('401547',13,110,2600)*(db(-24)*(.30+.70*run_)*on*(1-.45*ss(9.0,9.4,t)*(1-ss(11.,11.4,t))))[:,None],0)
add('idle',motor('401550',14,110,2200)*(db(-30)*(1-run_)*on)[:,None],0)
add('tyres',bed(even(flt(load('387991')[int(3*SR):int(20*SR)],300,7000)))*(db(-29)*np.minimum(1.2,v)**1.1)[:,None],0)
add('crickets',bed(flt(load('395222')[int(.2*SR):int(13.4*SR)],700,11000))*db(-37)*(1-.75*ss(3.8,4.2,t)*(1-ss(5.4,5.8,t))-.7*ss(8.8,9.2,t)*(1-ss(10.9,11.4,t)))[:,None],0)
rn=ss(8.75,9.2,t)*(1-ss(10.9,11.45,t)); add('rain',soft(bed(flt(load('369492'),300,11000)))*3.2*(db(-22)*rn)[:,None],0)
W=load('349188'); W=flt(W[int(.6*SR):int(3.4*SR)],250,7000); w1=nm(W); fo=np.minimum(1,np.linspace(12,0,len(w1)))[:,None]; put('wiper',w1*fo*np.minimum(1,np.linspace(0,30,len(w1)))[:,None],8.95,-15)
# every ring of light is one note
B=nm(start(cut('411481',0,3.2,150,6000,.002,1.8))); th=np.interp([22.8+11/8*i for i in range(8)],SS(t),t)
for i,x in enumerate(th): put('rings',pitch(B,[17,19,21,24,26,28,31,33][i]),float(x),-15-.4*i,(-.25,.25)[i%2])
print('rings',np.round(th,2))
# the deer: hooves, a breath at the headlights, hooves
H=load('388391'); H=flt(H,350,9000); e=uniform_filter1d(abs(H).max(1),240); pk=[]; 
for i in np.argsort(-e)[::1]:
    if all(abs(i-j)>.12*SR for j in pk): pk.append(int(i))
    if len(pk)>=6: break
steps=[nm(H[max(0,p-int(.02*SR)):p+int(.11*SR)]*np.minimum(1,np.linspace(0,14,p+int(.11*SR)-max(0,p-int(.02*SR))))[:,None]*np.minimum(1,np.linspace(5,0,p+int(.11*SR)-max(0,p-int(.02*SR))))[:,None]) for p in pk if p>int(.05*SR) and p+int(.12*SR)<len(H)]
for i,(x,g) in enumerate(((5.98,-24),(6.16,-22),(6.36,-20),(6.58,-19),(7.78,-17),(7.98,-16),(8.16,-17),(8.36,-19),(8.56,-22))): put('hooves',pitch(steps[i%len(steps)],2),x,g,.1)
HB=load('400702'); e=uniform_filter1d(abs(HB).max(1),2400); p=int(e.argmax()); Y=nm(flt(HB[p-int(.25*SR):p+int(.55*SR)],250,8000)); put('breath',pitch(Y,4)*np.minimum(1,np.linspace(0,8,len(pitch(Y,4))))[:,None]*np.minimum(1,np.linspace(4,0,len(pitch(Y,4))))[:,None],7.08,-12,.1)
# home: the light goes off with the lamps, a click, the engine rests
CK=nm(start(cut('242866',0,.25,200,9000,.001,.05))); put('click',CK,12.94,-13,-.1); put('click',pitch(CK,-3),13.42,-15,.1); put('click',pitch(CK,2),.04,-15)
for k,x in lay.items(): print(k,'peak',round(20*np.log10(abs(x).max()),1),'at',round(abs(x).max(1).argmax()/SR,2))
m=sum(lay.values());G=10**(3./20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print([round(float(np.abs(np.diff(x[:,0],append=x[0,0]))[-1]),3) for x in lay.values()],m[-4:,0],m[:4,0]);print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write(sys.argv[1],SR,(m*32767).astype('int16'))
