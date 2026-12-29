NAME='gravity4';TT=12.7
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

T0,TD=.15,10.3
K=nm(start(cut('349268',.29,.40,130,8000,.002,.05))); put('switch',nm(pitch(K,4)),T0+.10,-9,0); put('switch',nm(pitch(K,2)),TD-.02,-9,0)
def seg(x,a_,b_): u=np.linspace(0,1,len(x)); return x*(ss(0,a_,u)*(1-ss(1-b_,1,u)))[:,None]
put('harp',nm(seg(cut('415438',.15,5.2,150,9000,.01,.3),.02,.5)),T0+.18,-8,-.1)          # everything lets go
put('harp',nm(seg(cut('415435',.15,3.6,150,9000,.01,.3),.02,.5)),TD-.45,-9,.1)           # and comes down
put('sheep',nm(seg(cut('428103',6.95,8.15,250,8000,.02,.1),.04,.12)),.65,-13,.35)
put('sheep',nm(seg(cut('428103',12.2,13.4,250,8000,.02,.1),.05,.15)),5.15,-6,-.1)        # the one that gets a ride
put('sheep',nm(pitch(seg(cut('428103',18.6,19.0,250,8000,.02,.06),.05,.2),1)),12.50,-12,.35)
wb=nr(cut('411761',2.6,7.2,200,6000,.2,.6)); put('water',np.clip(seg(wb,.2,.5),-6,6),1.0,-30,.25)
wb=nr(cut('411761',9.6,11.8,200,6000,.1,.6)); put('water',np.clip(seg(wb,.1,.5),-6,6),10.4,-29,.25)
sp_=cut('391948',.02,.58,200,9000,.01,.25); put('splash',nm(pitch(sp_,-9)),2.2,-15,.3); put('splash',nm(pitch(sp_,-12)),10.55,-15,.3)
def call(a_,b_,p0,p1,p2):        # a big glass bottle blown like a flute, bent the way a whale bends its note
    x=cut('268586',a_,b_,120,2600,.05,.1); n=int(len(x)*1.6); u=np.linspace(0,1,n); r=2**(np.interp(u,[0,.35,1],[p0,p1,p2])/12); y=warp(x,r); return nm(seg(y,.22,.45))
W1=call(.75,3.4,-12,-5,-7); W2=call(.9,3.6,-7,-5,-14)
def far(x):                      # a little open air around it
    y=np.concatenate([x,np.zeros((int(1.2*SR),2))])
    for d,g in((.23,.30),(.41,.20),(.67,.12)): k=int(d*SR); y[k:]+=np.concatenate([x,np.zeros((int(1.2*SR),2))])[:len(y)-k][:,::-1]*g
    return nm(y)
put('whale',far(W1),2.8,-9,.1); put('whale',far(W2),7.1,-12,-.25)
ar=nr(flt(load('388568')[int(.3*SR):],250,2600)); ar=reach(ar,8.5); put('air',np.clip(seg(ar,.35,.35),-4,4)*np.stack([1-.5*np.sin(np.linspace(0,6,len(ar))),1+.5*np.sin(np.linspace(0,6,len(ar)))],1),2.0,-39,0)
C=nm(cut('349267',.47,.75,140,7000,.003,.12)); D_=nm(cut('349268',.55,.95,140,7000,.003,.2)); E_=nm(cut('349267',.91,1.2,140,7000,.003,.12))
for x,q,p,d,pn in((11.22,C,-3,-13,-.3),(11.31,E_,0,-14,.1),(11.43,C,1,-13,-.1),(11.55,E_,-4,-12,-.35),(11.68,D_,0,-15,.3),(11.86,E_,3,-19,-.3),(12.46,C,6,-17,.35)): put('landing',nm(pitch(q,p)),x,d+6,pn)
wb=nr(cut('411761',12.5,16.2,200,5000,.6,1.)); put('water',np.clip(seg(wb,.25,.3),-6,6),11.2,-31,.2)
m=np.roll(sum(lay.values()),-int(5.0*SR),0);G=10**(0/20)
e=maximum_filter1d(abs(m*G).max(1),int(.060*SR),mode='wrap');q=uniform_filter1d(np.minimum(1,.70/np.maximum(e,1e-9)),int(.060*SR),mode='wrap');m=np.clip(m*G*q[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(q.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write(sys.argv[1],SR,(m*32767).astype('int16'))
