NAME='dial5';TT=12.3
import sys,subprocess
import numpy as np,math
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


def cut(k,a,b,lo=120,hi=9000,fi=.01,fo=.08):
    y=load(k)[int(a*SR):int(b*SR)]; y=flt(np.concatenate([np.zeros((2000,2)),y,np.zeros((2000,2))]),lo,hi)[2000:-2000]; v=np.arange(len(y))/SR; L=len(y)/SR
    return y*(np.minimum(1,v/fi)*np.minimum(1,(L-v)/fo))[:,None]
nm=lambda x:x/abs(x).max(); nr=lambda x:x/rms(x)
def put(n,x,t0,d,pan=0.): add(n,x*db(d)*np.array([1-pan,1+pan]),t0)

P1,P2,P3,PD,P4,P5=.28,2.0,4.2,6.4,8.6,10.85
K=nm(start(cut('378644',.55,.75,140,8000,.002,.08)))
for i,x in enumerate((P1,P2,P3,PD,P4,P5)): put('press',nm(pitch(K,(3,4,2,1,0,3)[i])),x-.06,-7,0)
Q=nm(cut('423339',.02,.42,500,7000,.002,.2))
for k in range(8):
    an=math.pi/2+2*math.pi*k/8; put('petals',nm(pitch(Q,-7+(0,2,4,7,9,12,14,16)[k]*.5)),P1+.80+.045*k,-13,.35*math.cos(an)); put('petals',nm(pitch(Q,-3.5-(0,2,4,7,9,12,14,16)[k]*.4)),P5+.85+.045*k,-14,.35*math.cos(an))
W=cut('125319',.1,5.4,300,9000,.02,.3); W=nr(W)
def turn(x,L,g):
    w=W[:int(L*SR)]; u=np.linspace(0,1,len(w)); put('dial',np.clip(w,-8,8)*(ss(0,.15,u)*(1-ss(.6,1,u)))[:,None],x,g)
turn(P1+.2,1.4,-29); turn(P2+.08,1.3,-24); turn(P3+.08,1.3,-24); turn(PD+.08,1.2,-25); turn(P4+.08,1.3,-24); turn(P5+.0,.9,-28)
import scipy
B=load('398736'); 
def bird(a_,b_,x,g,p): y=flt(B[int(a_*SR):int(b_*SR)],1500,9500); v=np.linspace(0,1,len(y)); put('birds',nm(y*(ss(0,.12,v)*(1-ss(.85,1,v)))[:,None]),x,g,p)
bird(1.2,2.0,.0,-20,-.4); bird(1.2,2.0,5.0,-20,.3); bird(10.4,11.1,2.62,-14,.2); bird(10.4,11.1,.82,-13,-.4); bird(19.2,20.4,1.35,-15,.2); bird(10.4,11.1,11.6,-17,-.4)
be=load('390733'); be=nm(flt(be[:SR],180,5000)); bb=reach(nr(be),2.6); u=np.linspace(0,1,len(bb)); pn=np.stack([1-.8*(2*u-1),1+.8*(2*u-1)],1); add('bee',np.clip(bb,-5,5)*db(-31)*(np.sin(np.pi*u)**2)[:,None]*pn,2.1)
cr=nr(cut('428679',8.,11.,2500,9500,.4,.8)); put('cricket',np.clip(cr,-6,6),8.95,-27,.25)
c2=nr(cut('428679',8.,10.2,2500,9500,.5,.7)); put('cricket',np.clip(c2,-6,6),5.35,-31,.25); c3=nr(cut('428679',5.6,8.0,2500,9500,.5,.7)); put('cricket',np.clip(c3,-6,6),7.0,-30,.25)
m=np.roll(sum(lay.values()),-int(.2*SR),0);G=10**(3/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write(sys.argv[1],SR,(m*32767).astype('int16'))
