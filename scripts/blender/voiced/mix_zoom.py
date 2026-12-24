"Sound for the zoom reel (zoom.py): the lines made by sound.py, a school hall and one recorded object per action. Writes mix.flac."
import numpy as np, json, soundfile as sf, os, re, subprocess
from scipy.signal import butter,sosfilt,resample_poly
HERE=os.path.dirname(os.path.abspath(__file__)); SR=48000; DUR=31.0; n=int(SR*DUR); t=np.arange(n)/SR; rng=np.random.default_rng(3)
def fl(x,f,k,o=3): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
E=lambda v:(lambda c:c*c*(3-2*c))(np.clip(v,0,1)); ev=lambda a,b:E((t-a)/(b-a))
TNEW=(0,2.05,4.15,8.60,12.20,15.60,20.85,25.50,28.00,31.00); TOLD=(0,3.10,5.55,10.65,15.05,20.05,24.70,30.10,32.70,35.0)
nw=lambda x: float(np.interp(x,TOLD,TNEW))      # scene seconds -> reel seconds
spec=json.load(open(HERE+'/zoom.json')); vo=np.zeros(n)
for i_,s0 in enumerate(spec['at']):
    y,sr=sf.read(f'line{i_}.wav'); y=resample_poly(y,SR,sr); y=fl(y,75,'high',2); y*=.17/np.sqrt(np.mean(y[np.abs(y)>.02]**2)); q=int(.02*SR); y[:q//4]*=np.linspace(0,1,q//4); y[-q:]*=np.linspace(1,0,q); i=int(s0*SR); m=min(len(y),n-i); vo[i:i+m]+=y[:m]
vo=np.tanh(vo*1.5)/1.35
ve=np.sqrt(fl(vo**2,6,'low',1).clip(0)); duck=1-.55*np.clip(ve/.09,0,1); fx=np.zeros((n,2))
def put(t0,s_,pan=0.):
    i=int(t0*SR); m=min(len(s_),n-i); 
    if m>0: fx[i:i+m,0]+=s_[:m]*(1-max(0,pan)); fx[i:i+m,1]+=s_[:m]*(1+min(0,pan))
x_=lambda d:np.arange(int(d*SR))/SR

# ---- recordings (FSD50K, CC0 only); everything below is a real sound, only cut, filtered and placed
SD=HERE+'/rec'
def rec(k,a=0.,d=None,p=0.,fade=.02):
    "cut seconds a..a+d of recording k, p semitones up, short fades"
    y,sr=sf.read(f'{SD}/{k}.flac'); y=y if y.ndim==1 else y.mean(1); y=y[int(a*sr):None if d is None else int((a+d)*sr)]; r=2**(p/12); y=np.interp(np.arange(0,len(y)-1,r*sr/SR),np.arange(len(y)),y); q=min(len(y)//2,int(fade*SR)); y=y/np.abs(y).max(); y[:min(q,60)]*=np.linspace(0,1,min(q,60)); y[-q:]*=np.linspace(1,0,q); return y
def loop(k,a,d,x=.6):
    y=rec(k,a,d,fade=.001); q=int(x*SR); o=np.zeros(n+len(y)); i=0
    while i<n: z=y.copy(); w_=np.sqrt(np.linspace(0,1,q)); z[:q]*=w_ if i else 1; z[-q:]*=w_[::-1]; o[i:i+len(z)]+=z; i+=len(z)-q
    return o[:n]
C1,C2,C3,C4,C5=3.10,5.55,10.65,15.05,20.05
ins=ev(nw(5.40),nw(5.75))*(1-ev(20.7,21.0))                                  # 1 while we are away from the hall
aud=np.stack([loop('338254',.5,15.),loop('338254',7.,8.5)],1); aud=fl(aud.T,120,'high',1).T; far=fl(aud.T,650,'low',2).T
hall=aud*(1-ins)[:,None]*.13+far*ins[:,None]*.075
hush=1-.85*(ev(nw(5.10),nw(5.22))*(1-ev(nw(5.55),nw(5.70)))+ev(14.45,14.5)*(1-ev(14.65,14.8))+ev(23.75,23.82)*(1-ev(24.1,24.3))+ev(27.9,27.96)*(1-ev(28.4,28.6)))      # a breath before the camera opens, before "optical", as the screen goes dark, before the last line
hall=hall*hush[:,None]*.42
af=lambda a,d,p=0.: fl(rec('116608',a,d,p,.08),350,'high',1); gl=lambda p=0.: fl(rec('162865',.08,.9,p,.3),500,'high',1); tk=lambda p=0.: fl(rec('386204',0,.35,p,.15),300,'high',1); nail=lambda p=0.: rec('235497',.2,.16,p,.05); sw=lambda p=0.: rec('389690',.35,.6,p,.2); cl_=lambda p=0.: rec('235910',.45,.3,p,.1)
put(nw(.12),.10*cl_()); put(nw(.14),.12*af(2.2,.35,3)); put(nw(.48),.10*cl_(2)); put(nw(.50),.16*af(2.2,.62,0))                 # zoom button, lens motor
put(nw(C1+.25),.05*af(5.,.65,-2)); put(nw(C1+.95),.30*rec('270871',.65,.5,0,.2)); put(nw(C1+1.45),.05*af(2.2,.5,2))         # the crop = a shutter
for i in range(7): put(nw(C2+.20+.035*i),(.05 if i<4 else .07)*(nail(-i) if i<4 else tk(6-i)),(-.4+.13*i)); 
put(nw(C2+.16),.10*tk(-3)); put(nw(C2+.95),.05*gl(5)); put(nw(C2+1.35),.14*sw(-7)); put(nw(C2+1.95),.12*cl_(-5)); [put(nw(C2+2.3+.055*k),.055*nail((k*3)%7-6),rng.uniform(-.5,.5)) for k in range(11)]; put(nw(C2+3.2),.12*sw(-6)); put(nw(C2+3.6),.13*sw(-11)); put(nw(C2+4.35),.13*tk(-6))
for k in range(3): put(nw(C3+.08+k*.18),.09*sw(-3+k)); put(nw(C3+.42+k*.18),.10*gl(k*2-2),(-.3,.3,0)[k]); put(nw(C3+.44+k*.18),.09*tk(k*2))
put(nw(C3+1.75),.045*af(2.2,.9,-5)); put(nw(C3+2.5),.03*af(4.6,.5,-3)); put(nw(C3+3.05),.13*sw(-12)); put(nw(C3+3.95),.10*tk(-5)); put(nw(C3+3.97),.05*gl(-4))
put(nw(C4+.02),.16*rec('386203',0,.4,-8,.2)); put(nw(C4+1.95),.10*sw(-10)); put(nw(C4+3.5),.30*rec('46629',.12,.5,0,.1)); 

T5,T6,T7,T8=20.05,24.70,30.10,32.70
for j,x in enumerate((.12,1.32,2.42)): put(nw(T5+x+.02),.10*rec('211246',(.40,.85,.40)[j],.45,(-1,1,3)[j],.2)); put(nw(T5+x+.42),.17*rec('215473',(.0,.92,3.35)[j],.35,(4,6,3)[j],.2),.25)      # each paper tag slides in and lands
put(nw(T6+.32),.10*cl_()); put(nw(T6+.34),.14*af(2.2,.6,1)); put(nw(T6+1.0),.10*sw(-8)); put(nw(T6+2.25),.16*tk(-9)); put(nw(T6+2.27),.10*rec('215473',.0,.3,-5,.15)); put(nw(T6+2.57),.11*sw(-10)); put(nw(T6+3.42),.08*tk(-6))      # zoom, turn, the rubber cap, turn back, stop
for j,x in enumerate((.35,1.25)): put(nw(T7+x+.33),(.15,.12)[j]*rec('362759',(.25,1.33)[j],.30,(-2,0)[j],.18),.2); put(nw(T7+x+.52),.10*rec('367273',(1.0,2.55)[j],.35,-3,.25),.2)      # the coin catches the slot, then lands inside
X=28.95
ch=rec('333404',.05,2.6,0,.8); m_=min(len(ch),n-int(X*SR)); sw_=np.linspace(0,1,m_)**.6; fx[int(X*SR):int(X*SR)+m_]+=(fl(ch[:m_],5200,'low',1)*np.clip(sw_*2.2,0,1)*.20)[:,None]
mix=1.4*hall*(duck[:,None]**.8)+fx*(duck**.9)[:,None]+vo[:,None]*1.05; mix[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]
raw=mix*.7/max(1,np.abs(mix).max()*.7/.97); sf.write('raw.wav',raw,SR)
# one level for the whole reel (-14 LUFS), with the few loudest moments held under .80
def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
g=10**((-14-lufs('raw.wav'))/20)
for _ in range(3):
    y=raw*g; k=np.abs(y).max(1); w=int(.004*SR); f=np.maximum.reduceat(k,np.arange(0,len(k),w)); e=np.minimum(1,.80/np.maximum(f,1e-9)); e=np.minimum(e,np.minimum(np.r_[e[1:],1],np.r_[1,e[:-1]]))
    for i in range(1,len(e)): e[i]=min(e[i],e[i-1]+.02)
    y=y*np.interp(np.arange(len(k)),np.arange(len(e))*w+w/2,e)[:,None]; sf.write('mix.flac',y,SR,subtype='PCM_24'); g*=10**((-14-lufs('mix.flac'))/20)
print('LUFS',lufs('mix.flac'),'peak',round(np.abs(y).max(),2))
