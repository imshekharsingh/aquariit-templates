"Sound for the watch reel (hr.py): the lines made by sound.py, real running steps, a loose thing landing on wood, bristles on cloth, wooden pegs, a ratchet and a real zoom camera, all recordings. Writes mix.flac."
import math, numpy as np, json, soundfile as sf, os, re, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); D_=json.load(open(HERE+'/hr.json'))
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
STEP=[1.32,1.66,2.0,2.36,2.72,3.06,3.44,3.8,4.16,4.54,4.88,5.28,5.64,6.02,6.4,6.76,7.16,7.54,7.9,8.3]
def step(k,t0,g): put(max(0,t0-.05),g*rec('273401',STEP[k%20]-.05,.26,(k%2)*.8,.10,70,up=48),(-.18,.18)[k%2])       # one real running step
def tick(t0,g,p=0,pan=0.): put(t0-.004,g*rec('330523',.008,.24,p,.12,200,up=24),pan)                                    # the loose watch lands on the arm
def click(t0,g,p=0,pan=0.): put(t0-.004,g*rec('235910',0,.25,p,.1,250,up=16),pan)
for k in range(1,10): step(k,k*.4,.20); tick(k*.4+.07,.055,6+(k%3),.35)
for k in range(5,7): step(k,k*.8,.15); tick(k*.8+.10,.09,2,.1)
for k in range(8,10): step(k,k*.8,.13); tick(k*.8+.10,.12,(k%2)*2,.1)
step(10,8.0,.12); tick(8.1,.11,1,.1)
click(S[2]+2.05,.05,0); click(S[2]+3.3,.06,3)
for k in range(int((S[2]+2.75)/.4)+1,int(S[3]/.4)+1): step(k,k*.4,.17)
put(S[3]+1.2,.085*rec('209657',2.4,.8,-7,.3,120,up=3000),-.1)                                                         # the watch slides up the woven sleeve
for a_,p in((1.87,0),(2.09,2)): knockp=S[3]+a_; put(knockp-.004,.15*rec('406272',0,.3,p+5,.15,120,up=24),.2)            # two wooden pegs
put(S[4]+.55,.09*rec('209657',1.2,.45,-9,.2,100,up=2500)); put(S[4]+1.03,.17*rec('386204',.0,.16,-2,.08,200,up=24)); tick(S[4]+1.05,.10,4)        # the strap is pulled in, the pin drops
for k in range(11):
    a_=S[5]+.25+k/5.2; g_=min(1,k/2,(11-k)/3); put(a_,.05*g_*rec('389690',0,.4,-7+(k%2)*2,.2,120),(-.3,.3)[k%2]); tick(a_+.09,.12*g_,(k*5)%4,(.35,-.05)[k%2])
put(S[5]+3.55,.05*rec('389690',0,.55,-9,.2,120),-.3); put(S[5]+4.55,.13*rec('154795',.05,.55,-1,.08,150,up=900),-.3); click(S[5]+5.2,.05,5,-.3); put(S[5]+6.6,.09*rec('270871',0,.4,0,.1,150,up=16),-.3)     # the small camera turns its head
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
