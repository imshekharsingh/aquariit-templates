import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=7.4;N=int(round(T*SR));t=np.arange(N)/SR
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
S=1-ss(.42,2.10,t)+ss(4.55,6.6,t);D=S[:,None]  # how high the sun is, the same as the picture
# three beeps of a real alarm clock across the loop; the press cuts the last one short
A=flt(load('369879'),350,7000);one=A[int(.52*SR):int(.93*SR)];one=one/abs(one).max()
for t0,g in((6.36,-25),(6.86,-21)):add('beep',wide(one,.0003)*db(g),t0)
x=wide(one[:int(.31*SR)],.0003).copy();x[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR))[:,None];add('beep',x*db(-21),7.36)
# the bar: down, and up again
c=flt(load('414763'),80,4500);c=c[max(0,abs(c).max(1).argmax()-int(.01*SR)):][:int(.28*SR)];c=c/abs(c).max()*np.linspace(1,0,len(c[:int(.28*SR)]))[:,None]
add('bar',c*db(-9),.29);add('bar',c*db(-21),.80)
# birds go quiet as the sun goes down; crickets take over; then morning again
b=load('414710')[int(.45*SR):];g=load('397061')[int(1.2*SR):]
def fit(x,lo,hi):
    x=wide(flt(x,lo,hi),.013);x=x[:N];x=np.pad(x,((0,N-len(x)),(0,0)));return x
def roll(x,t0):return np.roll(x,int(t0*SR),0)
b1=fit(b[:int(6.6*SR)],1200,11000);b1[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))[:,None];b1[int(6.4*SR):]*=(1-ss(6.4,6.6,t[int(6.4*SR):]))[:,None];b1=roll(b1/abs(b1).max(),5.0)
g1=fit(g[:int(3.2*SR)],1200,9000);g1[int(2.9*SR):]*=(1-ss(2.9,3.2,t[int(2.9*SR):]))[:,None];g1=roll(g1/abs(g1).max(),4.9)
lay['birds']=(b1*db(-10)+g1*db(-15))*D**1.3
lay['crickets']=loop(wide(load('146033')[SR:SR+N+SR],.015),1800,9000)*db(-35)*(1-D)**1.5
lay['air']=loop(wide(load('210585')[SR:SR+N+SR],.017),200,1600)*db(-46)
m=sum(lay.values());G=10**(float(open('gain').read())/20);e=maximum_filter1d(abs(m*G).max(1),int(.006*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.78/np.maximum(e,1e-9)),int(.006*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.82,.82)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%6s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T,.25)))
