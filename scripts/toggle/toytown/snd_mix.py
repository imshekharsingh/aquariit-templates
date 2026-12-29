NAME='toytown5';TT=14.9
DROP=[1,3,5,7,9,*range(385,445,2),*range(470,495,2)]          # pictures left out of the night and the early morning: every sound moves with them
M=lambda x:x-sum(d<x*30 for d in DROP)/30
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
def put(n,x,t0,d,pan=0.): add(n,x*db(d)*np.array([1-pan,1+pan]),M(t0))
SW=nm(start(cut('389702',.15,.55,90,8000))[:int(.16*SR)])            # a soft key: the switch
put('switch',SW,.60,-7,0); put('switch',SW,15.0,-8,0)
# the train: rails and wheels, as fast as the train goes, softer when it is far, dull inside the hill
t=t+5/30      # five early pictures are left out as well
def sp(x): return ease((x-.75)/1.7)*(1-ease((x-10.8)/1.9))
v=sp(t); tr=reach(nr(cut('402074',.05,5.7,170,6500,.01,.01)),22); q=warp(tr,np.maximum(.03,.35+.62*v)); q=q[:N]
P=np.interp(t,[0,2,3.3,4.6,5.4,6.6,8.2,9.6,11,16.5],[.1,.25,.45,.45,.3,-.25,-.45,-.45,-.2,0]); Gd=np.interp(t,[0,2.2,3.6,5.3,5.7,6.4,6.9,8.5,10,11.5,16.5],[0,0,-2.5,-6,-13,-13,-7,-5,-2.5,0,0])
lo=sosfiltfilt(butter(2,650,fs=SR,output='sos'),q,axis=0); tn=(ss(5.35,5.75,t)*(1-ss(6.4,6.8,t)))[:,None]; q=q*(1-tn)+lo*tn*1.5
env=ss(.75,1.25,t)*(v**.6)*db(Gd); add('train',q*db(-22)*env[:,None]*np.stack([1-P,1+P],1),0)
put('whistle',nm(cut('162817',.3,1.15,250,6000,.05,.25)),.80,-15,.15)          # toy whistle: off we go
for i in range(4): put('awning',nm(pitch(cut('389170',0,.6,140,7000),(0,2,-1,3)[i])),1.03+.28*i,-17,-.35+.17*i)
put('sheep',nm(cut('28326',.15,1.25,220,8000,.02,.15)),1.22,-13,.35)
put('sheep',nm(cut('414541',3.1,4.3,200,6000,.03,.2)),3.0,-22,.35)
put('bridge',nr(cut('155390',2.,3.25,300,5000,.12,.2)),1.45,-33,.45); put('bridge',nr(cut('155390',8.,9.2,300,5000,.2,.3)),15.1,-36,.45)
W1=nm(cut('417752',.12,3.2,130,9000,.004,1.2)); put('whale',W1,3.88,-8,.2); W2=nm(pitch(cut('417752',.15,1.7,110,6000,.02,.9),-4)); put('whale',W2,5.0,-14,.2)
gl=nr(cut('379082',.1,5.6,900,8000,.6,1.2)); put('gulls',gl,14.95,-35,.3)
# the big wheel and the turbines: a hub ticking round, slow, closer and further
rt=load('433861'); rt=nr(flt(rt,700,9000)); e=ss(5.1,6.6,t)*(1-ss(13.4,14.2,t)); r_=reach(rt,17)[:N]; add('wheel',np.clip(r_,-6,6)*db(-39)*(e*(1-.5*ss(6.8,8.5,t)+.35*ss(10.6,11.4,t)))[:,None]*np.array([.8,1.2]),0)
BU=nm(cut('426225',.8,2.0,180,5000,.10,.45))
for i,x in enumerate((6.75,7.5,8.75,10.0,11.25,12.5)): put('balloon',BU,x,-19-1.6*i,-.4+.05*i)
cr=nr(cut('134772',1.5,8.,2500,6500,.5,.5)); put('night',cr*ss(0,1.6,np.arange(len(cr))/SR)[:,None]*(1-ss(4.4,5.3,np.arange(len(cr))/SR))[:,None],9.0,-35,-.2)
put('clock',nm(cut('219047',.05,3.6,200,5000,.003,1.6)),12.35,-19,-.15)                   # one bell: the train is home
put('goodnight',nm(start(cut('378211',4.0,4.7,300,7000))[:int(.12*SR)]),12.96,-15,-.25)     # one lamp out
ck=start(flt(load('268018'),350,7000))[:int(1.2*SR)]; vv=np.arange(len(ck))/SR; put('cock',nm(ck*(1-ss(.8,1.2,vv))[:,None]),15.22,-15,.2)
m=np.roll(sum(lay.values()),-int(round(M(8.2)*SR)),0);G=10**(2.2/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write(sys.argv[1],SR,(m*32767).astype('int16'))
