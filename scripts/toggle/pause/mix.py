import numpy as np,warnings;warnings.filterwarnings("ignore")
from scipy.io import wavfile
from scipy.signal import resample_poly,butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000;T=8;N=T*SR;t=np.arange(N)/SR;TP,TR=2.60,5.45
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/(32768 if a.dtype==np.int16 else 2**31)
    if a.ndim==1:a=np.stack([a,a],1)
    g=np.gcd(sr,SR);return resample_poly(a[:,:2],SR//g,sr//g,axis=0)
def flt(x,lo,hi):return sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
def rms(x,d):return x/np.sqrt((x**2).mean())*10**(d/20)
# the same clock as the picture: 1 while it rains, 0 while it hangs
sp=np.where(t<TP,1,np.where(t<TR+.04,np.clip(1-(t-TP)/.30,0,1)**2,(lambda u:u*u*(3-2*u))(np.clip((t-TR-.04)/.42,0,1))))
pos=np.cumsum(sp);P=int(pos[-1])
def tape(k,o,lo,hi,d,dly=0):
    a=rms(flt(load(k),lo,hi)[int(o*SR):int(o*SR)+P+SR],d);X=int(.7*SR);b=a[:P].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[P:P+X]*np.sqrt(1-w);b=np.vstack([b,b[:2]])
    p=np.clip(pos-1,0,P);return np.stack([np.interp(p,np.arange(len(b)),b[:,c]) for c in(0,1)],1)*(sp**.6)[:,None]
def wide(x,ms):y=np.roll(x[:,::-1],int(ms*SR/1000),0);return x*.8+y*np.array([.5,-.5])*.6
lay={'rain':wide(tape('241195',.4,110,14000,-21),9),'drops':wide(tape('202898',2.0,700,13000,-25),13),'big drops':tape('50061',7.0,350,9000,-27)}
def put(n,x,t0,db):
    x=x/abs(x).max()*10**(db/20);b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
def hit(k,o,l,r,lo,hi):
    a=load(k);i=int(o*SR);w=a[i:i+int(l*2*SR)];j=max(0,int(np.argmax(abs(w[:int(.12*SR)]).max(1)))-int(.006*SR));x=w[j:j+int(l*SR)].copy();x[:200]*=np.linspace(0,1,200)[:,None];f=len(x)//2;x[-f:]*=(np.cos(np.linspace(0,np.pi/2,f))**2)[:,None];x=flt(x,lo,hi);n=int(len(x)/r);return np.stack([np.interp(np.arange(n)*r,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
for t0,g in((TP,0),(TR,-2)):
    put('button',hit('414763',.11,.2,.70,60,6000),t0-.03,-6+g);put('button',hit('406278',0,.3,.72,50,2600),t0-.01,-6+g);put('button',hit('427389',.08,.35,.78,200,7000),t0+.03,-15+g)
a=rms(flt(load('207129'),200,600)[8*SR:16*SR+SR//2],-62);X=SR//2;b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);lay['room']=b
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=np.minimum(1,.80/e);k=uniform_filter1d(k,int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.84,.84)
print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for n,v in[*lay.items(),('all',m)]:print(n,' '.join(f'{db(v[int(a*SR):int((a+.25)*SR)]):.0f}' for a in np.arange(0,T,.25)))
