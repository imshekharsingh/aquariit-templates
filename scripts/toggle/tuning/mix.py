import numpy as np,os
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=210/30;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
# the dial, the same as the picture
a=np.mod(t+1.80,T);a=np.where(a>T-1,a-T,a);D=np.where(a<2.2,1-ss(-1,2.2,a),ss(3.9,T-1,a));F=97.3+3.4*D
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
X=int(.6*SR)
def loop(a,lo,hi):
    a=flt(a,lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
# off the station: the soft hiss of a worn record, gone when the station is found
c=load('102698')[int(4.3*SR):];c=np.concatenate([c,c[::-1],c]);lay['hiss']=loop(c,250,5000)*db(-33)*(ss(.02,.45,D)**.8)[:,None]
# the dial: single clicks of a real camera dial, one for every half number that passes the needle
d=flt(load('412546'),400,9000);e=uniform_filter1d(abs(d).max(1),int(.004*SR));ck=[]
for w in(.4,.7,.9,1.7,2.0):
    j=int(w*SR);k=j+e[j-int(.05*SR):j+int(.13*SR)].argmax()-int(.05*SR);y=d[k-int(.006*SR):k+int(.05*SR)].copy();y*=np.minimum(1,np.minimum(np.arange(len(y))/(.003*SR),(len(y)-np.arange(len(y)))/(.02*SR)))[:,None];ck.append(y/abs(y).max())
nc=0
for i in np.nonzero(np.diff(np.floor(F*2)))[0]:add('dial',ck[nc%5]*db(-17+(nc*7%5)*.7),i/SR-.006);nc+=1
# the station: a real wine glass, rubbed, that swells as the rings close and fades as the dial leaves
def glass(k,g,n=1.0):
    w=flt(load(k),220,4500);j=abs(w).max(1).argmax();w=w[max(0,j-int(.01*SR)):];w=w[:int(4.2*SR)];e=uniform_filter1d(np.sqrt((w**2).mean(1)),int(.05*SR));w=w/(e+.004*e.max())[:,None];q=np.arange(len(w))/SR
    en=ss(0,.55,q)*np.exp(-q/1.5)*(1-ss(1.7,2.75,q));L=min(len(w),int(2.75*SR));add('glass',(w*en[:,None])[:L]/1.6*db(g),T-.22)
glass('255654',-15);glass('255650',-22)
r=flt(load('207129')[8*SR:],150,700);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20) if os.path.exists('gain') else 1
e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.6/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.64,.64)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max(),'clicks',nc);wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
S=abs(np.fft.rfft(m[:,0]))**2;fr=np.fft.rfftfreq(N,1/SR);print('share below 250 Hz %.3f'%(S[fr<250].sum()/S.sum()))
