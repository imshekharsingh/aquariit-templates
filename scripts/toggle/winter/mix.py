import numpy as np,warnings,sys;warnings.filterwarnings("ignore")
from scipy.io import wavfile
from scipy.signal import resample_poly,butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000;T=9;N=T*SR;t=np.arange(N)/SR;rng=np.random.default_rng(7);WIND=open('wind').read().split()
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/(32768 if a.dtype==np.int16 else 2**31)
    if a.ndim==1:a=np.stack([a,a],1)
    g=np.gcd(sr,SR);return resample_poly(a[:,:2],SR//g,sr//g,axis=0)
def flt(x,lo,hi):return sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
C={};lay={}
def put(n,x,t0,db,pan=0):
    x=x/(abs(x).max()+1e-9)*10**(db/20)*np.array([min(1,1-pan),min(1,1+pan)]);b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
def hit(k,o,l,r,lo,hi):
    a=C[k] if k in C else C.setdefault(k,load(k));i=int(o*SR);w=a[max(0,i-int(.03*SR)):i+int(l*2*SR)];j=max(0,int(np.argmax(abs(w[:int(.12*SR)]).max(1)))-int(.005*SR));x=w[j:j+int(l*SR)].copy();x[:120]*=np.linspace(0,1,120)[:,None];f=len(x)//2;x[-f:]*=(np.cos(np.linspace(0,np.pi/2,f))**2)[:,None];x=flt(x,lo,hi);n=int(len(x)/r);return np.stack([np.interp(np.arange(n)*r,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
# the dial: one click for every degree, on the frame the number changes
val=24*(1-ss(1.0,3.0,t)+ss(6.3,7.7,t));deg=np.floor(val+.5);ev=np.nonzero(np.diff(deg))[0]/SR
D=[('412546',o) for o in(.71,.96,1.75,2.03,3.14)]
for i,e in enumerate(ev):
    k,o=D[i%5];gap=min(abs(ev[ev!=e]-e));put('dial',hit(k,o,.09,.64+.03*(i%3),120,4200),e-.005,-8-3*(gap<.07)-(i%2)*1.5+(2.5 if deg[int(e*SR)+2] in(0,24) else 0),(-1)**i*.06)
put('dial',hit('414763',.11,.2,.62,60,4000),2.93,-7);put('dial',hit('414763',.11,.2,.66,60,4000),7.62,-9)
# ice: small cracks, close together while it grows fast, from the side where it is growing
I=[('342546',o) for o in(.45,.60,1.32,1.91,2.07,2.46,2.75,3.99,4.50)]+[('329744',o) for o in(1.05,2.07,3.01,4.06,5.01)]+[('262632',o) for o in(.88,2.75,4.39,7.47)]+[('262635',.14),('262635',.53)]
u=np.clip((t-1.5)/3.3,0,1);rate=np.where((t>1.5)&(t<4.8),(1-u)**.7,0);cum=np.cumsum(rate);cum/=cum[-1]
for i in range(46):
    e=np.interp((i+rng.random()*.9)/46,cum,t);k,o=I[int(rng.integers(len(I)))];big=i%9==4
    put('ice',hit(k,o,.32 if big else .14,rng.uniform(.75,1.15),500,9500),e,(-9 if big else -19)+rng.uniform(-4,2)-6*ss(3.4,4.8,e),rng.uniform(-.7,.7))
# thaw: the ice lets go, a few drops
for e,(k,o),g in((6.75,('342546',4.5),-17),(7.05,('329744',5.01),-20)):put('ice',hit(k,o,.3,.85,300,7000),e,g)
for e,(k,o),r,g in((7.35,('259499',2.67),1.0,-13),(7.80,('399581',2.16),1.12,-15),(8.35,('249806',.57),.95,-18)):put('drops',hit(k,o,.3,r,150,7000),e,g,.3*(-1)**int(e*10))
def bed(k,o,lo,hi,db):
    a=flt(load(k),lo,hi)[int(o*SR):];X=int(.6*SR);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/np.sqrt((b**2).mean())*10**(db/20)
cold=ss(1.6,3.6,t)*(1-ss(6.4,7.7,t));wb=bed(WIND[0],float(WIND[1]),260,3200,-30);we=np.sqrt(np.maximum(uniform_filter1d((wb**2).mean(1),int(.25*SR),mode='wrap'),1e-12));wb=wb*np.minimum(1,(np.median(we)*1.1/we))[:,None];wb*=10**(-33/20)/np.sqrt((wb**2).mean());lay['wind']=wb*(cold*.97+.0)[:,None];lay['room']=bed('207129',8,150,500,-58)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=np.minimum(1,.80/e);k=uniform_filter1d(k,int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.84,.84)
print('clicks',len(ev),'limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for n,v in[*lay.items(),('all',m)]:print(n,' '.join(f'{db(v[int(a*SR):int((a+.25)*SR)]):.0f}' for a in np.arange(0,T,.25)))
