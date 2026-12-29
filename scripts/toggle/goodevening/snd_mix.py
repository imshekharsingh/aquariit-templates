NAME='goodevening';TT=16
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


def cut(k,a,b,lo=120,hi=9000,fi=.01,fo=.08):
    y=load(k)[int(a*SR):int(b*SR)]; y=flt(np.concatenate([np.zeros((2000,2)),y,np.zeros((2000,2))]),lo,hi)[2000:-2000]; v=np.arange(len(y))/SR; L=len(y)/SR
    return y*(np.minimum(1,v/fi)*np.minimum(1,(L-v)/fo))[:,None]
nm=lambda x:x/abs(x).max(); nr=lambda x:x/rms(x)
def put(n,x,t0,d,pan=0.): add(n,x*db(d)*np.array([1-pan,1+pan]),t0)

DG=6.65
SW=nm(start(pitch(cut('348239',0,.3,110,7000,.001,.1),-5))[:int(.2*SR)]); put('switch',SW,.46,-7,.05); put('switch',nm(pitch(SW,2)),15.0,-8,-.2)
C=nm(cut('249931',.69,.86,250,9000,.004,.06)); C2=nm(cut('249931',1.05,1.22,200,8000,.004,.06))
P=[(1.21,-.5),(1.76,0),(2.31,.5),(2.95,.5),(3.22,0),(4.77,-.5),(5.41,-.5),(5.96,0),(6.51,.5),(7.15,.5),(7.7,0),(7.96,-.5),(9.57,-.5),(10.12,0),(10.67,.5)]
for i,(x,p) in enumerate(P): put('lamps',nm(pitch(C,-3+i*.5)),x,-9.5,p*.7)
for i,x in enumerate((12.75,13.23,13.70,14.16,14.64)): put('lamps',nm(pitch(C2,2-i)),x,-11,-.1)
TH=nm(pitch(cut('31354',.70,1.3,110,3000,.004,.3),9))
for x,p,g in((.45,.05,-15),(1.18,-.4,-17),(2.92,.4,-17),(5.38,-.4,-17),(7.12,.4,-17),(9.54,-.4,-17)): put('paws',TH,x,g+4,p)
hd=nm(pitch(cut('31354',.70,1.5,130,5000,.003,.4),14)); [put('bonk',hd,x,g,-.35) for x,g in((8.31,-7),(9.05,-15),(9.79,-20),(10.53,-24))]
put('cat',nm(cut('415107',.08,.8,200,7000,.02,.12)),3.42,-13,.1)
pu=nr(even(cut('401825',.2,3.2,140,6000,.4,.5),.2,.4)); put('purr',np.clip(pu,-5,5),12.15,-27,.35)
bu=cut('420869',2.8,4.4,250,6000,.05,.4); put('fish',nm(bu),3.45,-15,0); put('fish',nm(cut('420869',7.5,9.2,250,6000,.05,.5)),6.0,-26,0)
so=reach(nr(cut('388698',.2,8.,300,7000,.1,.1)),9); vv=np.arange(len(so))/SR; put('soup',so*(ss(0,.3,vv)*(1-ss(1.2,4.,vv)*.6)*(1-ss(6,8.5,vv)))[:,None],2.35,-33,.35)
vi=nr(cut('423889',.3,8.8,200,8000,.2,1.5)); put('record',np.clip(vi,-7,7),3.05,-34,.35)
ck=[nm(start(cut('408741',a_,a_+.3,250,7000,.002,.1))) for a_ in(.43,1.43)]
for i in range(9): put('clock',ck[i%2],6.1+.667*i,-16-1.1*i,0)
put('sheep',nm(cut('266687',.25,1.5,300,7000,.03,.4)),5.62,-15,-.4)
wa=nr(cut('183489',2,7,130,4000,.15,2.5)); put('washer',wa,7.2,-31,.4)
ow=start(load('398734')); ow=nm(flt(ow[:int(2.4*SR)],200,5000)*(1-ss(1.8,2.4,np.arange(min(len(ow),int(2.4*SR)))/SR))[:,None]); put('owl',ow,11.0,-14,-.3)
D=load('171252'); e_=D.shape[0]; put('lift',nm(start(flt(D[int(DG*SR):],600,9000))[:int(1.4*SR)]*(1-ss(.5,1.35,np.arange(int(1.4*SR))/SR))[:,None][:len(start(flt(D[int(DG*SR):],600,9000))[:int(1.4*SR)])]),14.98,-10,.4)
m=sum(lay.values());G=10**(5.2/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write(sys.argv[1],SR,(m*32767).astype('int16'))
