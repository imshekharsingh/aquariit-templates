"Sound for the toothbrush reel (tb.py): the lines made by sound.py, a real electric toothbrush, real bristles, a knock and a thud, all recordings. Writes mix.flac."
import math, numpy as np, json, soundfile as sf, os, re, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); D_=json.load(open(HERE+'/tb.json'))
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
S=D_['shots']; bell=lambda a,b,f=.5: ev(a,a+f)*(1-ev(b-f,b)); PRESS,WARN,EASE,DROP=S[3]+.75,S[3]+3.75,S[3]+5.0,S[5]+3.76
def knock(t0,g,p=0,pan=0.): put(t0-.004,g*rec('330523',.008,.24,p,.12,80,up=24),pan)
def thud(t0,g,p=0,pan=0.): put(t0-.01,g*rec('146977',0,.6,p,.2,45,up=24),pan)
# the brush itself, a real one: it runs all through the film, close when we are close, and labours when it is pushed
near=.45+.9*bell(S[1],S[2],.12)+.75*bell(S[2],S[3],.12)+.8*bell(S[3],S[4],.12)+.25*bell(S[4],S[5],.12)
load=ev(PRESS-.1,PRESS+.3)*(1-ev(EASE,EASE+.3)); free,low=loop('235964',9.8,1.3,.25,70,0),loop('235964',9.8,1.3,.25,60,-5)
fx+=((free*(1-load)+low*1.35*load)*.0125*near*(1-.55*ev(S[5]+2.9,S[5]+4.2)))[:,None]
# scrubbing: one bristle stroke each time the brush turns round (2.3 times a second, both ways)
g_=np.random.default_rng(4); k=0
while True:
    tt=(k*math.pi-.6+math.pi/2)/(2*math.pi*2.3)-.5/(2*2.3)
    if tt>S[1]-.12: break
    if tt>-.1: put(max(tt,0),(.17+.02*g_.random())*rec('209657',.55+.45*(k%5),.20,1+(k%2)*1.5+.5*g_.random(),.07,220,up=200),(-.35,.35)[k%2])
    k+=1
put(S[1]+.02,.03*rec('389690',0,.5,-6,.2,200)); put(S[2]+.02,.04*rec('389690',0,.5,-5,.2,200),.3)
put(S[2]+3.40,.10*rec('209657',2.4,.45,-3,.2,160,up=2000),.1)                               # it slides over to the next tooth
for j in range(3): put(PRESS-.05+.13*j,(.13-.03*j)*rec('209657',1.2+.5*j,.35,-6,.2,120,up=600),.15)   # the bristles give way
for j in range(3): put(WARN+.5*j,.05*rec('235910',0,.25,4,.1,250,up=16),.35)                  # the warning light
for a,p in((.97,-4),(1.87,-2)): put(S[4]+a,.045*rec('389690',0,.5,p,.2,200),.1)
knock(S[4]+1.36,.05,3,.05); knock(S[4]+2.26,.06,5,.05); thud(S[4]+3.02,.10,4,-.3); knock(S[4]+3.02,.06,-2,-.3)      # the little clock lands
put(DROP-.02,.05*rec('389690',0,.55,-9,.2,120),-.1); thud(DROP+.34,.34,-5,-.05); thud(DROP+.70,.13,-3,-.08); put(DROP+.34,.07*rec('272065',0,.4,-4,.2,100,up=16),-.05)   # the dumbbell is put down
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
