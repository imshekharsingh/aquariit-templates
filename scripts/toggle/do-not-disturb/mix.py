import numpy as np,json,sys,warnings;warnings.filterwarnings("ignore")
from scipy.io import wavfile
from scipy.signal import resample_poly,butter,sosfiltfilt
SR=48000;N=9*SR;rng=np.random.default_rng(4)
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768
    if a.ndim>1:a=a.mean(1)
    return resample_poly(a,160,147) if sr==44100 else resample_poly(a,SR//1000,sr//1000)
out=np.zeros((N,2));lay={}
def put(name,x,t,db,pan=0,peak=True):
    x=x/(abs(x).max()+1e-9)*10**(db/20);i=(int(t*SR)+np.arange(len(x)))%N
    b=lay.setdefault(name,np.zeros((N,2)));th=(pan+1)*np.pi/4
    np.add.at(b[:,0],i,x*np.cos(th)*1.2);np.add.at(b[:,1],i,x*np.sin(th)*1.2)
def cut(k,t0,l,sp=1.,lo=0,hi=0):
    a=load(k);i=int(t0*SR);
    w=a[max(0,i-200):i+int(l*SR)*2];j=int(np.argmax(abs(w[:int(.09*SR)])));s=max(0,j-int(.012*SR));x=w[s:s+int(l*SR)].copy()
    if sp!=1:x=np.interp(np.arange(0,len(x)-1,sp),np.arange(len(x)),x)
    n=len(x);x[:200]*=np.linspace(0,1,200);f=int(n*.45);x[-f:]*=np.cos(np.linspace(0,np.pi/2,f))**2
    if lo:x=sosfiltfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi:x=sosfiltfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
# the 12 drops, on the frame each one lands
D=[(7.80,540,1.25),(8.12,215,.9),(8.42,840,1.),(8.75,420,1.1),(.10,700,.9),(.40,250,1.1),(.75,620,1.2),(1.10,900,.9),(1.38,380,1.1),(1.70,760,1.2),(1.98,560,1.2),(2.2,180,.8)]
T=[('259499',2.67,.27),('399581',2.16,.4),('166950',.10,.4),('249806',.57,.2),('388284',6.1,.3),('399581',3.27,.45),('249806',2.52,.17),('166955',1.5,.3),('257349',.10,.3),('259499',.04,.26),('388284',6.1,.3),('420221',5.23,.2)]
for i,((t,x,a),(k,o,l)) in enumerate(zip(D,T)):
    sp=[.93,1.0,.92,1.06,.95,.88,1.08,.9,1.0,.86,.93,1.12][i]
    put('drops',cut(k,o,l,sp,120,7000),t-.012,-9+20*np.log10(a)+(1.5 if i==0 else -(i%3)*1.5),(x-540)/540*.6)
# the switch: a soft press, then the stone settling against the glass
press=cut('414763',.11,.2,.72,0,5200);tap=cut('427389',.08,.35,.80,0,5200);wood=cut('406278',.0,.3,.9,0,2500)
for t0,g in((2.55,0),(7.55,-2)):
    put('switch',press,t0-.10,-9+g);put('switch',tap,t0+.24,-21+g,.12 if g==0 else -.12);put('switch',wood,t0+.24,-7+g)
# water moving against the shore while it is restless; night insects, far off, once it is still
t=np.arange(N)/SR
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
rest=1-ss(2.7,4.5,t)+ss(7.75,8.95,t)
def bed(k,o,hp,lp,db):
    a=load(k)[int(o*SR):];a=sosfiltfilt(butter(2,[hp,lp],'bp',fs=SR,output='sos'),a);X=int(.6*SR);b=a[:N].copy();w=np.linspace(0,1,X);b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/np.sqrt((b**2).mean())*10**(db/20)
A=bed('390287',10.6,140,4200,-33);A2=bed('390287',12.9,140,4200,-33);C=bed('363112',1.0,1200,7500,-49);C2=np.roll(C,int(.011*SR))*.8+bed('363112',7.3,200,3000,-56)
lay['lake']=np.stack([A,A2*.8+A*.2],1)*(rest*.97+.03)[:,None];lay['night']=np.stack([C,C2],1)*(1-.75*rest)[:,None]
m=sum(lay.values())
from scipy.ndimage import maximum_filter1d,uniform_filter1d
G=10**(12/20);env=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');g=np.minimum(1,.80/env);g=uniform_filter1d(g,int(.006*SR),mode='wrap');m=np.clip(m*G*g[:,None],-.86,.86);print('limiter works at most',round(20*np.log10(g.min()),1),'dB')
wavfile.write('mix.wav',SR,(np.tile(m,(1,1))*32767).astype('int16'))
def db(x):return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
for k,v in lay.items():print(k,' '.join(f'{db(v[int(a*SR):int((a+.5)*SR)]):.0f}' for a in np.arange(0,9,.5)))
m2=m.mean(1);print('all',' '.join(f'{db(m2[int(a*SR):int((a+.5)*SR)]):.0f}' for a in np.arange(0,9,.5)))
print('seam',abs(m[0]-m[-1]).max())
