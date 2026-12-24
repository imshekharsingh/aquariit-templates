"Sound for the waterproof phone reel (wet.py): the lines made by sound.py, real water and one recorded object per action. Writes mix.flac."
import math, numpy as np, json, soundfile as sf, os, re, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); D_=json.load(open(HERE+'/wet.json'))
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; DUR=D_['seconds']; n=int(SR*DUR); t=np.arange(n)/SR; SD=HERE+'/rec'
def fl(x,f,k,o=3): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
lp=lambda x,f,o=4:fl(x,f,'low',o); hp=lambda x,f,o=2:fl(x,f,'high',o)
E=lambda v:(lambda c:c*c*(3-2*c))(np.clip(v,0,1)); ev=lambda a,b:E((t-a)/(b-a))
# film seconds -> the seconds each shot was first drawn in (same table as wet.py)
MAP=[((0,3.8),(0,3.8)),((3.8,7.5,8.3,10.5),(5.251,10.55,11.25,12.949)),((10.5,13.2),(12.951,15.859)),((13.2,14.05),(15.861,16.899)),((14.05,15.2),(16.901,17.849)),((25.75,29.5),(17.851,21.65))]
nw=lambda v: next(float(np.interp(v,o,f)) for f,o in MAP if v<=o[-1]+.001)
vo=np.zeros(n)
for i,s0 in enumerate(D_['at']):
    y,sr=sf.read(f'line{i}.wav'); y=hp(resample_poly(y,SR,sr),75); y=y*.17/np.sqrt(np.mean(y[np.abs(y)>.02]**2)); k=int(s0*SR); m=min(len(y),n-k); vo[k:k+m]+=y[:m]
vo=np.tanh(vo*1.5)/1.35; ve=np.sqrt(lp(vo**2,6,1).clip(0)); sp=np.clip(ve/.09,0,1); d6=1-.50*sp
fx=np.zeros((n,2))
def rec(k,a=0.,d=None,p=0.,fade=.03,hz=90,up=480):
    y,sr=sf.read(f'{SD}/{k}.flac'); y=y if y.ndim==1 else y.mean(1); y=y[int(a*sr):None if d is None else int((a+d)*sr)]; r=2**(p/12); y=np.interp(np.arange(0,len(y)-1,r*sr/SR),np.arange(len(y)),y); y=hp(y,hz); q=min(len(y)//2,int(fade*SR)); y=y/np.abs(y).max(); y[:min(q,up)]*=np.linspace(0,1,min(q,up)); y[-q:]*=np.linspace(1,0,q); return y
def loop(k,a,d,x=.3,hz=60,p=0.):
    y=rec(k,a,d,p,fade=.0001,hz=hz); q=int(x*SR); w=np.sqrt(np.linspace(0,1,q)); o=np.zeros(n+2*len(y)); i=0
    while i<n: z=y.copy(); z[:q]*=w if i else 1; z[-q:]*=w[::-1]; o[i:i+len(z)]+=z; i+=len(z)-q
    o=o[:n]; return o/np.sqrt((o**2).mean())
def put(t0,s,pan=0.):
    i=int(t0*SR); m=min(len(s),n-i); fx[i:i+m,0]+=s[:m]*(1-max(0,pan)); fx[i:i+m,1]+=s[:m]*(1+min(0,pan))
# a quiet real room under everything
room=np.stack([loop('364106',1.25,1.4),loop('364106',1.15,1.5)],1)*.0055
# the phone goes in: a real dunk, then bubbles, then the warranty card is set down
put(.44,.26*rec('406664',.52,1.4,2,.6)); put(.95,.045*rec('324332',.3,1.4,3,.6,200),.1); put(2.55,.12*rec('215473',4.6,.6,4,.35),.25)
# water leaning on the seal: slow, low, close
lap=loop('386426',.5,9.,hz=120); fx+=(lap*.010*(ev(3.8,4.1)*(1-ev(7.0,7.5)))*(.7+.3*np.sin(2.2*t)))[:,None]
# two knocks, then the drops that get through
put(nw(10.62),.28*rec('272065',0,.45,-5,.3,60),-.1); put(nw(11.25),.17*rec('272065',1.0,.4,-3,.25,60),.1)
put(nw(12.34),.11*rec('391948',0,.45,4,.2)); put(nw(12.78),.12*rec('391948',0,.45,6,.2),.1)
# still water: nothing but the room.  then the sea, then the shower
sea=loop('372020',3.,8.,hz=60); fx+=(sea*.028*ev(13.17,13.25)*(1-ev(14.0,14.08)))[:,None]; put(13.3,.12*rec('382649',2.05,.7,-3,.2,150),-.2)
shw=loop('154695',1.5,4.,hz=120); fx+=(shw*.026*ev(14.02,14.12)*(1-ev(15.14,15.24)))[:,None]
# the check: the torch clicks on, then the light just moves
put(15.32,.09*rec('97437',2.55,.12,2,.05),-.2)
# buying used: the glass of water is pushed away across the desk
put(22.65,.05*rec('403541',.45,1.2,2,.4,200),.2)
# the raincoat: cloth rustle and a soft landing for every hop; the toy submarine burbles past behind
for j in range(3):
    x=nw(17.85+math.pi/3.6*(j+1)-.02) if j<3 else 0
    if x<28.8: put(x,.10*rec('406277',0,.2,-7+j,.12,60)*(1-.15*j),(-.1,.1,0)[j]); put(x-.38,.035*rec('211246',.4+.5*j,.35,-2+j,.15,300),(.1,-.1,0)[j])
put(28.2,.05*rec('324332',1.4,1.2,5,.6,200),.45)
hush=1.
fx*=1.9; mix=room+fx*(d6*hush)[:,None]+vo[:,None]*1.05; mix[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]
raw=mix*.7/max(1,np.abs(mix).max()*.7/.97); sf.write('raw.wav',raw,SR)
# one level for the whole reel (-14 LUFS), with the few loudest moments held under .80
def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
g=10**((-14-lufs('raw.wav'))/20)
for _ in range(3):
    y=raw*g; k=np.abs(y).max(1); w=int(.004*SR); f=np.maximum.reduceat(k,np.arange(0,len(k),w)); e=np.minimum(1,.80/np.maximum(f,1e-9)); e=np.minimum(e,np.minimum(np.r_[e[1:],1],np.r_[1,e[:-1]]))
    for i in range(1,len(e)): e[i]=min(e[i],e[i-1]+.02)
    y=y*np.interp(np.arange(len(k)),np.arange(len(e))*w+w/2,e)[:,None]; sf.write('mix.flac',y,SR,subtype='PCM_24'); g*=10**((-14-lufs('mix.flac'))/20)
print('LUFS',lufs('mix.flac'),'peak',round(np.abs(y).max(),2))
