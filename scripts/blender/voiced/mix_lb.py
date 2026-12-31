"Sound for the loud laptop reel (lb.py): the lines made by sound.py, a real computer fan that races and calms down, keys, cloth, a laptop shut, all recordings. Writes mix.flac."
import math, numpy as np, json, soundfile as sf, os, re, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); D_=json.load(open(HERE+'/lb.json'))
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; DUR=D_['seconds']; n=int(SR*DUR); t=np.arange(n)/SR; SD=HERE+'/rec'
def fl(x,f,k,o=3): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
lp=lambda x,f,o=4:fl(x,f,'low',o); hp=lambda x,f,o=2:fl(x,f,'high',o)
E=lambda v:(lambda c:c*c*(3-2*c))(np.clip(v,0,1)); ev=lambda a,b:E((t-a)/(b-a))
vo=np.zeros(n)
for i,s0 in enumerate(D_['at']):
    y,sr=sf.read(f'line{i}.wav'); y=hp(resample_poly(y,SR,sr),75); y=y*.17/np.sqrt(np.mean(y[np.abs(y)>.02]**2)); k=int(s0*SR); m=min(len(y),n-k); vo[k:k+m]+=y[:m]
vo=np.tanh(vo*1.5)/1.35; ve=np.sqrt(lp(vo**2,6,1).clip(0)); sp=np.clip(ve/.09,0,1); d6=1-.69*sp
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
S=D_['shots']; bell=lambda a,b,f=.3: ev(a,a+f)*(1-ev(b-f,b))
def lids(t0,g,p=-9,pan=0.): put(t0,g*rec('209657',1.2,.30,p,.12,120,up=1800),pan)                                    # soft lids: bristles, far down
def click(t0,g,p=0,pan=0.): put(t0-.004,g*rec('157766',0,.2,p,.08,200,up=16),pan)
def knock(t0,g,p=0,pan=0.): put(t0-.004,g*rec('406272',0,.3,p,.12,90,up=24),pan)
fast=loop('269744',1.,6.,.5,140,5.)+.35*loop('269744',2.,5.,.5,900,9.); calm=loop('269744',1.5,6.,.5,90,-3.)                    # one recording of a computer fan: racing, and as it should be
T3=S[3]+.7; race=(1-ev(T3+.1,T3+1.6))*(.80+.20*np.sin(2*np.pi*.9*t)); g_=ev(-.05,.25)*(1+.35*bell(S[1]+1.1,S[2]+1.6,.5)-.45*bell(10.55,S[3]+.1,.4)); fx+=(fast*.052*race*g_)[:,None]; fx+=(calm*.0045*(bell(10.6,S[3]+.1,.4)+ev(T3+.8,T3+1.8)*(1-ev(21.6,23.6))))[:,None]
click(S[1]+.06,.16,2); click(S[1]+.45,.10,5)
for j in range(8): click(S[1]+.82+j*.054,.035+.004*j,7+j*.4)                                                               # the blades open one after another
put(T3-.05,.08*rec('389690',0,.6,-8,.3,110,up=2000)); put(T3+.5,.05*rec('389690',0,.5,-11,.25,90,up=2000))                      # up off the duvet
put(S[3]+4.55,.24*rec('320456',0,.6,0,.25,60,up=24))                                                                         # the lid shuts
air=loop('372020',3.,7.,.5,160,3.); fx+=(air*.010*ev(S[4],S[4]+.7)*(1-ev(21.5,23.)))[:,None]                               # air goes in underneath
knock(S[3]+9.42,.30,-3); knock(S[3]+9.62,.10,-1); put(S[3]+8.3,.06*rec('389690',0,.6,-9,.3,110,up=2000))                                    # down onto the table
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
