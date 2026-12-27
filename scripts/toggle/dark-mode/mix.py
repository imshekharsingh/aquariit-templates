import numpy as np,os
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=180/30;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));np.add.at(b,(int(round(t0*SR))+np.arange(len(x)))%N,x)
# the switch: one real click each way, short, nothing low under it
c=flt(load('340520'),280,9000);j=int(np.argmax(abs(c).max(1)));c=c[max(0,j-int(.006*SR)):][:int(.16*SR)];c*=np.exp(-np.arange(len(c))/SR/.045)[:,None];c/=abs(c).max()
c2=resample_poly(c,9,10,axis=0)
add('switch',c*db(-11),2.67);add('switch',c2*db(-11),5.67)
# the wave: a real riffle shuffle under it, one recording to dark, another back to light
def riffle(k,a,n,t0,g,hi):
    x=flt(load(k),350,hi)[int(a*SR):int((a+n)*SR)].copy();q=np.arange(len(x))/SR;e=np.sqrt(uniform_filter1d((x**2).mean(1),int(.12*SR)))+1e-4;x*=(ss(0,.12,q)*(1-ss(n*.62,n,q))/e**.6)[:,None];x=np.tanh(x/rms(x)/2.2)*2.2;add('cards',x*db(g),t0)
riffle('256508',.42,1.32,-.10,-28,9000);riffle('217503',.10,1.45,2.90,-28.5,11000)
# single tiles: small plastic bricks, one tap when a tile lands (the same clock as the picture)
B=[]
for k,a in(('398509',.17),('398507',.14),('398515',.04),('398515',.11),('398515',.26)):
    x=flt(load(k),450,11000);i=int((a-.012)*SR);x=x[i:i+int(.075*SR)].copy();q=np.arange(len(x))/SR;x*=(np.minimum(1,q/.0015)*np.exp(-q/.022)*(1-ss(.05,.075,q)))[:,None];x=x.mean(1);B.append(x/abs(x).max())
R=np.random.default_rng(5)
def hs(a,b):
    h=(a*374761393+b*668265263)&0xffffffff;h=((h^(h>>13))*1274126177)&0xffffffff;return((h^(h>>16))&0xffffff)/16777216
for w in(0,1):
    for r0 in np.arange(3.4,26,.38):
        a=R.uniform(0,2*np.pi);i=round(r0*np.cos(a));j=round(4.4+r0*np.sin(a))
        if abs(i)>12 or abs(j)>21:continue
        r=np.hypot(i,j-4.4);t0=-.47+w*3+r/17.5+hs(i+50,j+90)*.05+.24;x=B[R.integers(len(B))];f=int(R.integers(17,24));x=resample_poly(x,20,f+(2 if w else -1));p=np.clip(i/16,-.7,.7)
        add('tiles',np.stack([x*np.sqrt((1-p)/2),x*np.sqrt((1+p)/2)],1)*db(-7-.32*r+R.uniform(-5,0)-(0 if w else 7*(1-ss(0,.3,t0)))),t0)
r=flt(load('207129')[8*SR:],150,700);X=int(.6*SR);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
# the picture leaves out frames 52 to 63 and 142 to 153, where the wall stands still; so does the sound
def cut(x):
    x=x.copy();f=int(.03*SR);u=np.linspace(0,1,f)[:,None]
    for a,b in((142,154),(52,64)):
        A=a*SR//30;B_=b*SR//30;x[B_:B_+f]=x[A:A+f]*(1-u)+x[B_:B_+f]*u;x=np.concatenate([x[:A],x[B_:]])
    return x
lay={n:cut(x) for n,x in lay.items()};N=len(lay['room']);T=N/SR
m=sum(lay.values());G=10**(float(open('gain').read())/20) if os.path.exists('gain') else 1
e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.72/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.76,.76)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T-.2,.25)))
S=abs(np.fft.rfft(m[:,0]))**2;fr=np.fft.rfftfreq(N,1/SR);print('share below 250 Hz %.2f, 250 to 1000 %.2f, 1000 to 4000 %.2f, above %.2f'%tuple(S[(fr>=a)&(fr<b)].sum()/S.sum() for a,b in((0,250),(250,1000),(1000,4000),(4000,24000))))
for a in(2.27,4.87):print('switch peak %.1f, wave peak %.1f'%(20*np.log10(abs(m[int(a*SR):int((a+.1)*SR)]).max()),20*np.log10(abs(m[int((a+.25)*SR)%N:][:int(1.3*SR)]).max())))
