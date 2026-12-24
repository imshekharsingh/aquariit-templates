"Sound for the soundbar reel (bar.py): the lines made by sound.py, a real ball knock per bounce, rain on a roof and a fridge door. Writes mix.flac."
import math, numpy as np, json, soundfile as sf, os, re, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); D_=json.load(open(HERE+'/bar.json'))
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
S=D_['shots']
def knock(t0,g,p=0,pan=0.): put(t0-.004,g*rec('330523',.008,.24,p,.12,80,up=24),pan)      # the ball meets a wall
def off(t0,g=.030,pan=0.): put(t0,g*rec('403541',.45,.5,5,.35,300),pan)                    # and leaves the bar on a breath of cloth
def slide(t0,d,g,pan): put(t0,g*rec('403541',.45,d,-3,.3,150),pan)                         # a wall slides along the desk
SX=.45      # the bounce comes this far along the path to the chair
off(S[0]+.35,pan=.2); knock(S[0]+.35+2.2*SX,.13,0,.65); knock(S[0]+2.5,.07,-5,.35)
for t0,p,sg in((.35,0,-1),(2.3,1,1)): off(S[1]+t0,pan=.2*sg); knock(S[1]+t0+1.35*SX,.13,p,.65*sg); knock(S[1]+t0+1.33,.07,-5+p,.35*sg)
off(S[2]+.6); knock(S[2]+.6+1.7*.60,.12,3)
r_=rec('415236',1.,2.9,0,.7,120); r_[:int(.35*SR)]*=np.linspace(0,1,int(.35*SR)); put(S[2]+1.5,.055*r_)      # it lands as rain over the chair
off(S[3]+1.); knock(S[3]+1.+1.3*.60,.12,3); slide(S[3]+3.2,.8,.05,0); off(S[3]+4.1); knock(S[3]+4.1+1.6*.37,.11,3)
slide(S[4]+1.2,.8,.06,.4); off(S[4]+2.1,.045,.35); slide(S[4]+3.45,.7,.06,.4); off(S[4]+4.25,pan=.2); knock(S[4]+4.25+1.2*SX,.13,0,.65); knock(S[4]+5.43,.07,-5,.35)
off(S[5]+.3,pan=.2); put(S[5]+1.49-.18,.16*rec('426363',0,.95,-2,.3,60),.45)                # the fridge takes it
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
