import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=7.2;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
X=int(.7*SR)
def loop(a,lo,hi):
    a=flt(a[:N+X+SR//2],lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
def hit(k,at,n,lo,hi,sp=1.0):
    a=load(k);i=int(at*SR);p=max(0,i+abs(a[i:i+int(n*SR)]).max(1).argmax()-int(.006*SR));q=max(0,p-2000);x=flt(a[q:p+int((n+.1)*SR)],lo,hi)[p-q:][:int(n*SR)]
    if sp!=1:x=np.stack([np.interp(np.arange(0,len(x)-1,sp),np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    m=len(x);return x*np.minimum(1,np.arange(m)/60)[:,None]*(1-ss(.5*m,m,np.arange(m)))[:,None]/abs(x).max()
wide=lambda x,d:np.stack([x[:,0],np.roll(x[:,0],int(d*SR))],1)
# how high we are: the same climb as the picture
sm=lambda u:u*u*u*(u*(u*6-15)+10)
P=(sm(np.clip((t-.42)/2.35,0,1))-sm(np.clip((t-4.72)/2.35,0,1)))[:,None]
# the city: Manhattan at night from across the river, thinner and duller as it falls away
c=load('212146')[2*SR:];near=loop(c,130,5200);far=loop(c,130,700)
lay['city']=(near*(1-P)**2.2+far*.5*(1-P)*P)*db(-27)
# rushing air on the way through the cloud, then almost nothing
w=wide(load('180328')[int(.2*SR):],.017);w2=wide(load('337692')[int(.9*SR):],.013)
G=np.exp(-((P-.52)/.24)**2);lay['wind']=(loop(w,160,2600)*.8+loop(w2,500,5200)*.45*G)*G*db(-24)
lay['high']=loop(w2,140,900)*db(-45)*P**2
lay['cabin']=loop(load('418385')[3*SR:],130,900)*db(-39)*(.25+.75*G)*P**.5
# the lever: a small creak of the spring, then a heavy double click
k1=hit('414763',.10,.18,90,6500,.82);k2=hit('34585',.25,.30,55,2200,1.0);k3=hit('125343',2.30,.10,400,8000)
for t0,g in((.395,0),(4.715,-3)):
    add('lever',k3*db(-24+g),t0-.10);add('lever',k1*db(-6+g),t0);add('lever',k2*db(-9+g),t0+.004);add('lever',k1[:int(.1*SR)]*db(-20+g),t0+.075)
m=sum(lay.values());G_=db(float(open('gain').read()));e=maximum_filter1d(abs(m*G_).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.76/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G_*k[:,None],-.82,.82)
assert np.isfinite(m).all();wavfile.write('mix.wav',SR,(m*32767).astype('int16'));print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max())
for n,x in[*lay.items(),('all',m)]:print('%7s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.2)*SR)]))) for a in np.arange(0,T,.2)))
