"Sound for the robot vacuum reel (rv.py): the lines made by sound.py, a small vacuum cleaner, its nozzle on carpet, salt poured from a shaker and soft taps, all real. Writes mix.flac."
import math, numpy as np, json, soundfile as sf, os, re, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); D_=json.load(open(HERE+'/vac.json'))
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
S=D_['shots']; bell=lambda a,b,f=.5: ev(a,a+f)*(1-ev(b-f,b))
motor=loop('28013',.6,4.4,.6,120,-4); rug=loop('144873',4.6,4.,.6,150,-2)
m_=.9*bell(S[0]-.3,S[0]+3.0,.6)+.55*bell(S[2]+1.7,S[3]+.1,.5)+.5*bell(S[3],S[5]+.0,.6)+.8*bell(S[5]+.1,S[5]+1.7,.4)+.45*bell(S[5]+1.5,S[5]+3.1,.7)
r_=.9*bell(S[2]+1.9,S[3]+.1,.6)+.8*bell(S[3]+5.3,S[5]+.1,.7); fx+=(.012*motor*m_+.016*rug*r_)[:,None]
def knock(t0,g,p=0,pan=0.): put(t0-.004,g*rec('330523',.008,.24,p,.12,80,up=24),pan)
put(S[1]+1.5,.060*rec('344553',2.2,2.2,-3,.5,300)); knock(S[0]+4.18,.09,3,.3)
put(S[5]+1.48,.10*rec('403541',.45,.4,-5,.25,90)); knock(S[5]+1.50,.05,-8)
cb=np.random.default_rng(5)                                                    # the crumbs going in, one light tick at a time
for k in range(26): put(S[0]+.55+1.75*(k+cb.random()*.8)/26,(.010+.010*cb.random())*rec('330523',.008,.07,9+6*cb.random(),.05,900,up=8),-.4+.8*(k%2))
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
