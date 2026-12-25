import numpy as np,warnings;warnings.filterwarnings("ignore")
from scipy.io import wavfile
from scipy.signal import resample_poly,butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000;T=6.8;N=int(T*SR);t=np.arange(N)/SR;TP,TD,TR=.42,1.14,4.75;UP=TR+.64
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/(32768 if a.dtype==np.int16 else 2**31)
    if a.ndim==1:a=np.stack([a,a],1)
    g=np.gcd(sr,SR);return resample_poly(a[:,:2],SR//g,sr//g,axis=0)
def flt(x,lo,hi):return sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
def rms(x,d):return x/np.sqrt((x**2).mean())*10**(d/20)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
lay={}
def put(n,x,t0,db):
    x=x/abs(x).max()*10**(db/20);b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
def hit(k,o,l,r,lo,hi):
    a=load(k);i=int(o*SR);w=a[i:i+int(l*2*SR)];j=max(0,int(np.argmax(abs(w[:int(.12*SR)]).max(1)))-int(.006*SR));x=w[j:j+int(l*SR)].copy();x[:200]*=np.linspace(0,1,200)[:,None];f=len(x)//2;x[-f:]*=(np.cos(np.linspace(0,np.pi/2,f))**2)[:,None];x=flt(x,lo,hi);n=int(len(x)/r);return np.stack([np.interp(np.arange(n)*r,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
# the glass button, both presses
for t0,g in((TP,0),(TR,-2)):
    put('button',hit('414763',.11,.2,.70,60,6000),t0-.03,-7+g);put('button',hit('406278',0,.3,.72,50,2600),t0-.01,-7+g);put('button',hit('427389',.08,.35,.78,200,7000),t0+.03,-16+g)
# the needle meets the vinyl; everything it hears slows down with the record until it lifts
sp=np.where(t<TR+.02,1,1-ss(TR+.02,TR+1.05,t));pos=np.cumsum(sp)
def groove(k,o,at,lo,hi,db,lim=0):
    a=flt(load(k),lo,hi)[int(o*SR):];q=np.clip(pos-pos[int(at*SR)],0,len(a)-2);x=np.stack([np.interp(q,np.arange(len(a)),a[:,c]) for c in(0,1)],1);seg=x[int(at*SR):int(UP*SR)]
    if lim:  # even out the pops so the soft bed is heard, then set the bed's level
        x=x/np.sqrt((seg**2).mean());e=maximum_filter1d(abs(x).max(1),int(.004*SR));x=x*uniform_filter1d(np.minimum(1,lim/e)**.8,int(.004*SR))[:,None];x=x/np.sqrt((x[int(at*SR):int(UP*SR)]**2).mean())*10**(db/20)
    else:x=x/abs(seg).max()*10**(db/20)
    return x*((t>=at)*(1-ss(UP-.03,UP+.03,t)))[:,None]
lay['needle']=groove('337735',.36,TD-.03,60,9000,-13)
y=groove('371583',0,TD+.10,200,6000,-31,4);lay['crackle']=y*ss(TD+.1,TD+.9,t)[:,None]
y=groove('398816',.5,TD+.10,90,5500,-28,6);lay['pops']=y*ss(TD+.1,TD+.6,t)[:,None]
# the arm: a small lift click, then set back in its rest
put('arm',hit('427389',.08,.2,1.1,300,6000),UP,-19);put('arm',hit('406278',0,.25,1.0,60,3000),TR+1.43,-17);put('arm',hit('414763',.11,.12,1.1,200,6000),TP+.07,-24)
a=rms(flt(load('207129'),200,600)[8*SR:17*SR+SR//2],-62);X=SR//2;b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);lay['room']=b
# the song: single notes of one old upright piano, placed by hand on the same clock as the rings of light
P={33:'83114',57:'83116',81:'83118',24:'83119',60:'83122',84:'83124',27:'83125',51:'83127',75:'83129',42:'83131',54:'83132',66:'83133'}
def note(m,v):
    k=min(P,key=lambda q:abs(q-m));a=load(P[k]);a=a[int(np.argmax(abs(a).max(1)>.08*abs(a).max())):][:int(5*SR)];r=2**((m-k)/12);n=int(len(a)/r)-1
    x=np.stack([np.interp(np.arange(n)*r,np.arange(len(a)),a[:,c]) for c in(0,1)],1);x=x/np.sqrt((x[:SR//2]**2).mean())
    lp=900+2600*v;x=flt(x,55,lp);x[:96]*=np.linspace(0,1,96)[:,None];return x*v**1.5
SONG=[((53,60,69),.95),((60,),.45),((64,),.70),((60,),.42),((55,62,71),1.0),((62,),.45),((67,),.66),((72,),.62),((48,64,76),.95),((67,),.45),((72,),.68),((71,),.55),((57,64,72),.85)]
song=np.zeros((N+6*SR,2));rs=np.random.RandomState(4)
for i,(ch,v) in enumerate(SONG):
    for j,mm in enumerate(ch):
        x=note(mm,v*(1. if j==len(ch)-1 else .72));p=int((1.20+i*.27+(rs.uniform(-.016,.016) if i else 0)+j*.007)*SR);song[p:p+len(x)]+=x[:len(song)-p]
# heard through the needle: it slows and sinks with the record, and ends when the needle lifts
q=np.clip(pos,0,len(song)-2);q=q-q[int(1.2*SR)]+1.2*SR;song=np.stack([np.interp(q,np.arange(len(song)),song[:,c]) for c in(0,1)],1)
song=flt(song,90,6500)*((1-ss(UP-.05,UP+.02,t))*ss(1.1,1.19,t))[:,None];lay['song']=song/np.sqrt((song[int(1.2*SR):int(4.7*SR)]**2).mean())*10**(-17/20)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=np.minimum(1,.80/e);k=uniform_filter1d(k,int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.84,.84)
print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for n,v in[*lay.items(),('all',m)]:print(n,' '.join(f'{db(v[int(a*SR):int((a+.25)*SR)]):.0f}' for a in np.arange(0,T,.25)))
