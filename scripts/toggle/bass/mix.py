import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt,resample_poly
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;T=240/30;N=int(round(T*SR));t=np.arange(N)/SR
def load(k):
    sr,a=wavfile.read(k+'.wav');a=a.astype(float)/32768;a=np.stack([a,a],1) if a.ndim==1 else a[:,:2];g=np.gcd(sr,SR);return resample_poly(a,SR//g,sr//g,axis=0)
flt=lambda x,lo,hi:sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x,axis=0)
def ss(a,b,x):
    u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
rms=lambda x:np.sqrt((x**2).mean())+1e-9
db=lambda d:10**(d/20)
lv=lambda x:1-ss(1.35,3.05,x%T)+ss(4.05,6.35,x%T)   # the dial, the same as the picture
lay={}
def add(n,x,t0):
    b=lay.setdefault(n,np.zeros((N,2)));np.add.at(b,(int(round(t0*SR))+np.arange(len(x)))%N,x)
# a phone can't play the lowest octave, so the string's own overtones are lifted: the ear puts the deep note back
def lift(x):
    x=x/abs(x).max();y=.62*flt(x,32,5000)+3.6*flt(x,170,900);h=np.tanh(1.6*flt(x,30,300))/1.6;return y+1.1*flt(h,140,700)   # mostly the string's own overtones, turned up; only a light warmth added
def start(x):
    e=abs(x).max(1);j=int(np.argmax(e>.2*e.max()));return x[max(0,j-int(.006*SR)):]
g=lift(start(load('266462')));d=lift(start(load('383575')))
# for phone speakers, which play little below 200 Hz: the same bass guitar one octave up (its C sharp, tuned up to D), and the first string's upper tones, both without their deep part
o=load('266484');o=np.stack([np.interp(np.arange(0,len(o)-1,2**(1/12)),np.arange(len(o)),o[:,c])for c in(0,1)],1)
BR=.6   # how much of the brighter pluck
def upper(x):
    x=x/abs(x).max();y=flt(flt(x,205,1100),205,1100);h=np.tanh(2.2*flt(x,60,400))/2.2;y=y+.55*flt(flt(h,205,800),205,800);z=flt(flt(x,420,2200),420,2200)+.5*flt(flt(np.tanh(5*flt(x,60,500))/5,420,1600),420,1600);y=y/abs(y).max()+BR*z/abs(z).max();e=np.sqrt(uniform_filter1d((y**2).mean(1),int(.12*SR)))+1e-5;y=y*((e/e.max())**-.35)[:,None];return y/abs(y).max()
uo=upper(start(o));ug=upper(start(load('266462')))
UP=4.5
def vol(x,t0):return (lv(t0+np.arange(len(x))/SR)**1.3)[:,None]
# two notes: the first rings until the dial takes it away, the second when the dial is back at the top
for t0,a in((.35,0),(6.40,-1)):
    x=g[:int(3.0*SR)].copy();q=np.arange(len(x))/SR;x*=(np.minimum(1,q/.004)*np.exp(-q/2.6)*(1-ss(1.6,2.7,q)))[:,None];add('string',x*vol(x,t0)*db(-10.5+a),t0-.006)
    x=d[:int(1.6*SR)].copy();q=np.arange(len(x))/SR;x*=(np.minimum(1,q/.003)*np.exp(-q/.7)*(1-ss(.9,1.6,q)))[:,None];add('double bass',x*vol(x,t0)*db(-15+a),t0-.004)
    for n,u,a2 in(('octave',uo,-9),('upper tones',ug,-12)):
        x=u[:int(2.8*SR)].copy();q=np.arange(len(x))/SR;x*=(np.minimum(1,q/.004)*np.exp(-q/1.5)*(1-ss(1.5,2.6,q)))[:,None];add(n,x*vol(x,t0)*db(a2+a+UP),t0-.006)
# the dial coming back up: the same string held level, growing with the dial and opening from dark to bright
x=load('266462')[int(.6*SR):int(3.6*SR)];e=np.sqrt(uniform_filter1d((x**2).mean(1),int(.4*SR)))+1e-4;x=x/e[:,None]*.25;q=np.arange(len(x))/SR+4.05;L=lv(q)
dark=flt(x,32,130);full=lift(x);y=dark*1.1*(1-L)[:,None]+full*L[:,None];y*=(L**.9*(1-ss(6.36,6.62,q)))[:,None];add('swell',y/abs(y).max()*db(-15),4.05)
x=load('266462')[int(.6*SR):int(3.6*SR)];x=upper(x);e=np.sqrt(uniform_filter1d((x**2).mean(1),int(.3*SR)))+1e-3;x=x/e[:,None];x=x/abs(x).max()*(L**1.3*(1-ss(6.36,6.62,q)))[:,None];add('upper swell',x*db(-15+UP),4.05)
# the liquid rising, very soft
w=flt(load('399583'),350,7000);w=w/abs(w).max()
for t0,a,n,gg in((.42,.62,.9,-40),(4.5,3.0,1.6,-42),(6.5,.32,.9,-40)):
    x=w[int(a*SR):int((a+n)*SR)].copy();q=np.arange(len(x))/SR;x*=(ss(0,.25,q)*(1-ss(n*.5,n,q)))[:,None];add('liquid',x/rms(x)*db(gg),t0)
r=flt(load('207129')[8*SR:],150,700);X=int(.6*SR);b=r[:N].copy();u=np.linspace(0,1,X)[:,None];b[:X]=b[:X]*np.sqrt(u)+r[N:N+X]*np.sqrt(1-u);lay['room']=b/rms(b)*db(-54)
m=sum(lay.values());G=10**(float(open('gain').read())/20)
e=maximum_filter1d(abs(m*G).max(1),int(.090*SR),mode='wrap');k=uniform_filter1d(np.minimum(1,.72/np.maximum(e,1e-9)),int(.090*SR),mode='wrap');m=np.clip(m*G*k[:,None],-.78,.78)
assert np.isfinite(m).all();print('limiter',round(20*np.log10(k.min()),1),'seam',abs(m[0]-m[-1]).max());wavfile.write('mix.wav',SR,(m*32767).astype('int16'))
for n,x in[*lay.items(),('all',m)]:print('%12s'%n,' '.join('%.0f'%(20*np.log10(rms(x[int(a*SR):int((a+.25)*SR)]))) for a in np.arange(0,T-.2,.25)))
S=abs(np.fft.rfft(m[:,0]))**2;fr=np.fft.rfftfreq(N,1/SR);print('below 60: %.2f, 60 to 120 %.2f, 120 to 250 %.2f, 250 to 1000 %.2f, above %.2f'%tuple(S[(fr>=a)&(fr<b)].sum()/S.sum() for a,b in((0,60),(60,120),(120,250),(250,1000),(1000,24000))))
p=sosfiltfilt(butter(4,180,'hp',fs=SR,output='sos'),m[:,0]);print('on a phone speaker (above 180 Hz): %.1f dB under the full mix'%(20*np.log10(rms(m[:,0])/rms(p))))
