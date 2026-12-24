"Sound for the game controller reel (pad.py): the lines made by sound.py, toy motors, wooden blocks and one recorded object per action. Writes mix.flac."
import numpy as np, json, soundfile as sf, os, re, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); D_=json.load(open(HERE+'/pad.json'))
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; DUR=D_['seconds']; n=int(SR*DUR); t=np.arange(n)/SR; SD=HERE+'/rec'
def fl(x,f,k,o=3): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
lp=lambda x,f,o=4:fl(x,f,'low',o); hp=lambda x,f,o=2:fl(x,f,'high',o)
E=lambda v:(lambda c:c*c*(3-2*c))(np.clip(v,0,1)); ev=lambda a,b:E((t-a)/(b-a))
# film seconds -> the seconds each shot was first drawn in (same table as pad.py)
MAP=[((5.55,8.75),(6.721,11.149)),((8.75,12.0),(11.151,14.749)),((12.0,16.55),(14.751,19.249)),((16.55,17.95,19.75),(19.251,21.75,22.949)),((25.5,30.0),(22.951,27.451))]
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
def sweep(k,a,d,p0,p1,T,tt):
    "a recording played faster or slower as the car speeds up and slows down"
    y,sr=sf.read(f'{SD}/{k}.flac'); y=y if y.ndim==1 else y.mean(1); y=y[int(a*sr):int((a+d)*sr)]; m=int(T*SR); u=np.arange(m)/SR; r=2**(np.interp(u,tt,p0)/12)*sr/SR; pos=np.cumsum(r)%(len(y)-2); z=np.interp(pos,np.arange(len(y)),y); return hp(z/np.abs(z).max(),90)*np.interp(u,tt,p1)
C=(5.15,6.72,11.15,14.75,19.25,22.95)
# a quiet real room under everything
room=np.stack([loop('364106',1.25,1.4),loop('364106',1.15,1.5)],1)*.0055
# the opening, on the film's clock: the car's little motor rolls across, one wooden tap as it meets the tower, then the lid
BUMP=(2.72,)
put(0.,.070*sweep('16031',.1,2.5,[-7,-5,-5,-9],[.9,1.1,1,0],3.3,[0,.8,2.6,3.3]),-.1)
put(3.45,.20*rec('418229',.68,.35,0,.1)); put(3.62,.05*rec('403541',.45,1.0,3,.4,200))
# the stick rocks; the metal finger rubs (a pencil on paper is the closest real rub we have)
for j,x in enumerate((7.05,8.25)): put(nw(x),.045*rec('270360',(.45,1.2)[j],.55,-3+j,.2,250),(-.2,.2)[j])
for j,x in enumerate(np.arange(9.3,10.95,.383)): put(nw(x),(.06+.012*j)*rec('270360',(3.45,1.95,3.9,1.2,2.6)[j%5],.33,-4+(j%3),.1,250),(-.25,.25)[j%2])
put(nw(11.03),.05*rec('97437',2.55,.12,-3,.05))
# the blocks: every landing in the picture has its own wooden hit
K=['406270','406273','406277','406272','406275','406271','406276','406274','406278']
def hit(t0,i,g,p=0,pan=0.): put(t0,.7*g*rec(K[i%9],0,.4,p,.2,110,up=24),pan)      # a knock keeps its sharp start
for j,x in enumerate(BUMP): hit(x,j*2,.24,-3+(j*2)%3,.25)
put(nw(12.0),.06*sweep('16031',.3,2.3,[-7,-7,1,-3],[.4,.7,1.3,0],1.9,[0,.8,1.4,1.9]),.2)
T0=12.67
for j,(x,g,p,pan) in enumerate([(.80,.20,-3,.2),(1.12,.17,0,.3),(1.29,.13,2,.35),(1.40,.24,-2,.45),(1.46,.17,1,.2),(1.75,.15,-1,.5),(1.98,.07,3,.4)]): hit(nw(T0+x),j,g,p,pan)
# the magnet stick only moves air: a faint cloth-soft pass each way, never a rub, then two cupboard magnets would be a lie, so nothing
for j,x in enumerate((15.35,16.0)): put(nw(x),.030*rec('403541',(3.0,3.5)[j],.5,-5,.25,150),(-.2,.2)[j])
# the box is set down, a finger-size tap for the words
put(nw(19.27),.13*rec('215473',4.6,.7,2,.4)); put(nw(21.95),.045*rec('270360',3.45,.4,1,.15,250),.1)
# the race: two motors, two pitches, then the pile-up
R=23.5; put(nw(22.97),.05*sweep('16031',.1,2.5,[-9,-6,-8,-5],[.7,.9,.7,1],.6,[0,.2,.35,.6]),-.3); put(nw(R),.10*sweep('16031',.1,2.5,[-6,5,-4],[1,1.3,0],2.1,[0,1.75,2.05]),-.25); put(nw(R),.075*sweep('16031',.6,2.1,[-4,7,1],[1,1,0],3.3,[0,1.9,3.3]),.35)
hit(nw(R+1.84),2,.36,-4,-.2); 
for j,(x,g,p,pan) in enumerate([(1.90,.28,0,-.1),(1.97,.20,2,-.3),(2.12,.20,-1,.1),(2.32,.22,1,.3),(2.47,.13,3,-.2),(2.75,.12,0,.2),(3.02,.05,4,.1)]): hit(nw(R+x),j+3,g,p,pan)
# the test at home: the controller is put down, and the dot creeps with a faint slide
put(19.95,.12*rec('215473',4.6,.7,4,.4)); put(23.35,.035*rec('270360',(1.2),.55,2,.3,300)); put(24.0,.03*rec('270360',2.6,.5,3,.3,300))
hush=1-.8*(ev(nw(13.2),nw(13.28))*(1-ev(nw(13.40),nw(13.44))))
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
