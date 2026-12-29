"Sound for the night photo reel (nit.py): the lines made by sound.py, a real candle blown out, a real camera shutter, a switch, a mug and a phone put down on wood, a small ratchet for the timer, all recordings. Writes mix.flac."
import math, numpy as np, json, soundfile as sf, os, re, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); D_=json.load(open(HERE+'/nit.json'))
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; DUR=D_['seconds']; n=int(SR*DUR); t=np.arange(n)/SR; SD=HERE+'/rec'
def fl(x,f,k,o=3): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
lp=lambda x,f,o=4:fl(x,f,'low',o); hp=lambda x,f,o=2:fl(x,f,'high',o)
E=lambda v:(lambda c:c*c*(3-2*c))(np.clip(v,0,1)); ev=lambda a,b:E((t-a)/(b-a))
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
S=D_['shots']; bell=lambda a,b,f=.5: ev(a,a+f)*(1-ev(b-f,b)); T_OFF,T_CUP,T_TAP,T_MAX,T_NEW,T_OUT=6.3,13.45,14.85,18.7,22.1,26.5
def knock(t0,g,p=0,pan=0.): put(t0-.004,g*rec('330523',.008,.24,p,.12,80,up=24),pan)
def thud(t0,g,p=0,pan=0.): put(t0-.01,g*rec('146977',0,.6,p,.2,45,up=24),pan)
def shutter(t0,g): put(t0,g*rec('270871',0,.45,-1,.1,150,up=16))
put(.02,.045*rec('235910',0,.25,-2,.1,200,up=16),-.25)                        # the phone looks at the cake
put(S[1]+.0,.030*rec('389690',0,.5,-6,.2,200));
put(T_OFF+.42,.060*rec('235910',0,.25,3,.1,250,up=16),-.3)                                                         # night mode wakes up
fly=bell(S[2]+.2,S[3]-.1,.7); fx+=(.0065*loop('204531',.55,.85,.2,500,5)*fly)[:,None]                               # light pours into the lens: a real flame, close
g_=np.random.default_rng(4)
for k in range(9): put(S[2]+.45+.24*k,(.012+.006*g_.random())*rec('162865',.02,.35,8+int(g_.integers(0,5)),.25,900,up=16),.35-.08*k)
for k in range(4): put(S[3]+.10+.42*k,(.05-.006*k)*rec('389690',0,.5,-5+k,.2,200),(-.4,.4)[k%2])                       # the phone sways in the air
put(T_CUP-.42,.05*rec('403541',.4,.6,-1,.2,120),-.5); thud(T_CUP+.22,.11,3,-.4); put(T_CUP+.24,.05*rec('235497',0,.25,-6,.12,150,up=16),-.4); knock(T_CUP+.72,.11,-2,0)   # mug, then the phone leans on it
shutter(T_TAP+.10,.17)
for k in range(20): u=(k+.5)/20; x=T_MAX+.95*(.5-math.sin(math.asin(1-2*u)/3)); put(x,.034*rec('157766',.09,.10,5+.25*k,.04,900,up=8),.1)      # the timer clicks along to Max
put(T_MAX+.97,.060*rec('235910',0,.25,1,.1,250,up=16),0)
knock(S[5]+.05,.05,-5,-.4); put(T_NEW,.045*rec('389690',0,.55,-4,.2,200),.4); thud(T_NEW+.52,.12,2,.35); knock(T_NEW+.52,.05,-3,.35)
put(T_OUT-.30,.23*rec('406648',.0,.75,-1,.15,90,up=960),-.1); put(T_OUT+.22,.15*rec('406642',.0,.7,-2,.2,90,up=960),.15)      # somebody blows the candles out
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
