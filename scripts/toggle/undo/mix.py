import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=6.6;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
rms=lambda x:np.sqrt((x**2).mean())+1e-9
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));b[(int(t0*SR)+np.arange(len(x)))%N]+=x
def bed(k,lo,hi,at):
    X=int(.7*SR);a=load(k)[int(at*SR):];a=flt(a[:N+X],lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
wide=lambda x,d:np.stack([x[:,0],np.roll(x[:,0],int(d*SR))],1)  # one microphone spread a little between the ears
db=lambda d:10**(d/20)
X=int(.7*SR)
def loop(a,lo,hi):
    a=flt(a,lo,hi);b=a[:N].copy();w=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(w)+a[N:N+X]*np.sqrt(1-w);return b/rms(b)
# still water in a quiet room
lay['room']=loop(load('207129')[8*SR:],120,650)*db(-50)
W=load('411761')
def cut(n,a,d,t0,g,lo,hi,fi,fo,rev=False,shape=None):
    x=flt(W[int(a*SR):int((a+d)*SR)],lo,hi);q=np.arange(len(x))/SR;x=x*(ss(0,fi,q)*(1-ss(d-fo,d,q)))[:,None]
    if shape is not None:x=x*shape(q/d)[:,None]
    x=wide(x/abs(x).max(),.0009)
    if rev:x=x[::-1]
    add(n,x*db(g),t0)
# the ink going in: bubbles heard through water, bright at the tip, darker as the cloud sinks and slows
cut('in',1.28,2.50,.34,-15,300,3800,.03,1.6,shape=lambda p:1-.62*p)
cut('deep',1.28,2.70,.36,-22,60,420,.10,1.5)
# undo: the very same water, played backwards and faster to its end, swelling until the last drop goes home
def back(n,g,lo,hi):
    x=flt(W[int(1.28*SR):int(3.78*SR)],lo,hi);q=np.linspace(0,1,len(x));x=x*((1-q)**1.1*ss(0,.012,q))[:,None];x=resample_poly(x,5,8,axis=0)[::-1];add(n,wide(x/abs(x).max(),.0009)*db(g),5.84-len(x)/SR)
back('undo',-15,300,5200)
cut('drop',5.58,.30,5.86,-9,200,7000,.004,.2)
# the cloud itself: one real stream, opening as the ink rushes out, thinning as it slows, and drawn back in on undo
f=loop(wide(load('394304')[SR:SR+N+SR],.009),260,4200);f2=loop(wide(load('394304')[SR:SR+N+SR],.009),120,900)
e1=ss(.32,.55,t)*np.exp(-np.maximum(t-.6,0)/.75)*(1-ss(3.0,3.9,t));e2=ss(4.3,5.80,t)**2.2*(1-ss(5.80,5.88,t))
lay['flow']=(f*.8*(e1**1.3+e2)[:,None]+f2*.75*(e1+e2)[:,None])*db(-22)
# the rubber bulb: squeezed, then filling again
b=flt(load('371564'),110,3200);b=b/abs(b).max();add('bulb',b*db(-13),.15);add('bulb',b[::-1]*db(-17),4.20)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.78/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.82,.82)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
