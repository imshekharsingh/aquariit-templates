"Sound for the crying baby reel (cry.py): the lines made by sound.py, a plane cabin, water and one recorded object per action. Writes mix.flac."
import numpy as np, json, soundfile as sf, os, re, subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; DUR=json.load(open(HERE+'/cry.json'))['seconds']; n=int(SR*DUR); t=np.arange(n)/SR; rng=np.random.default_rng(3);
def fl(x,f,k,o=3): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
lp=lambda x,f,o=4:fl(x,f,'low',o); hp=lambda x,f,o=2:fl(x,f,'high',o); bp=lambda x,a,b,o=2:fl(x,[a,b],'band',o)
# the film clock: film seconds -> the seconds each shot was first drawn in (same table as cry.py); two shots have no old clock
D_=json.load(open(HERE+'/cry.json')); TN=D_['film']; TO=((0,4.01),(4.01,7.26),(7.26,13.46),(13.46,15.22),(15.22,19.10),(19.10,20.75),(90.,94.),(100.,105.),(21.6,23.45),(23.45,26.0)); O=np.zeros(n); BUY,TIP=TN[6],TN[7]
for i,(x,y_) in enumerate(TO): q=(t>=TN[i])&(t<TN[i+1]); O[q]=x+(t[q]-TN[i])*((y_-x)/(TN[i+1]-TN[i]) if x<90 else 1)
nw=lambda v: next(TN[i]+(v-x)*(TN[i+1]-TN[i])/(y_-x) for i,(x,y_) in enumerate(TO) if x<=v<y_)
E=lambda v:(lambda c:c*c*(3-2*c))(np.clip(v,0,1)); ev=lambda a,b:E((O-a)/(b-a)); en=lambda a,b:E((t-a)/(b-a))      # ev on the shots' clock, en on the film's
vo=np.zeros(n)
for i_,s0 in enumerate(D_['at']):
    y,sr=sf.read(f'line{i_}.wav'); y=resample_poly(y,SR,sr); y=hp(y,75); y*=.17/np.sqrt(np.mean(y[np.abs(y)>.02]**2)); q=int(.02*SR); y[:q//4]*=np.linspace(0,1,q//4); y[-q:]*=np.linspace(1,0,q); i=int(s0*SR); m=min(len(y),n-i); vo[i:i+m]+=y[:m]
vo=np.tanh(vo*1.5)/1.35
ve=np.sqrt(lp(vo**2,6,1).clip(0)); duck=1-.62*np.clip(ve/.09,0,1)

fx=np.zeros((n,2)); SD=HERE+'/rec'
def rec(k,a=0.,d=None,p=0.,fade=.03,hz=90):
    y,sr=sf.read(f'{SD}/{k}.flac'); y=y if y.ndim==1 else y.mean(1); y=y[int(a*sr):None if d is None else int((a+d)*sr)]; r=2**(p/12); y=np.interp(np.arange(0,len(y)-1,r*sr/SR),np.arange(len(y)),y); y=hp(y,hz); q=min(len(y)//2,int(fade*SR)); y=y/np.abs(y).max(); y[:min(q,480)]*=np.linspace(0,1,min(q,480)); y[-q:]*=np.linspace(1,0,q); return y
def loop(k,a,d,x=.8,hz=30):
    y=rec(k,a,d,fade=.0001,hz=hz); q=int(x*SR); w_=np.sqrt(np.linspace(0,1,q)); o=np.zeros(n+2*len(y)); i=0
    while i<n: z=y.copy(); z[:q]*=w_ if i else 1; z[-q:]*=w_[::-1]; o[i:i+len(z)]+=z; i+=len(z)-q
    o=o[:n]; return o/np.sqrt((o**2).mean())
def put(t0,s,pan=0.):
    i=int(t0*SR); m=min(len(s),n-i); fx[i:i+m,0]+=s[:m]*(1-max(0,pan)); fx[i:i+m,1]+=s[:m]*(1+min(0,pan))
C=(4.01,7.26,13.46,15.22,19.10)
# the plane: a real A330 cabin plus the low end of another flight.  Its level IS the story: loud, then the earbud takes it away
L=.8*loop('320786',1.,12.)+.7*lp(loop('418385',1.,12.),260); R=.8*loop('320786',13.,12.)+.7*lp(loop('418385',13.,12.),260); L/=1.1; R/=1.1
g=np.ones(n); g=g*(1-.95*ev(1.35,2.25)); g=np.where(O>C[0],1.,g); g=np.where(O>C[0],g*(1-.95*ev(9.4,12.2)),g); g=np.where(O>C[2]-.4,.05,g); g=g+.75*ev(20.55,21.1)*(1-ev(21.6,22.4)); g=g+.45*(1-en(BUY+2.3,BUY+3.2))*(t>=BUY)*(t<TIP); g=fl(g,8,'low',1); air=np.stack([L,R],1)*g[:,None]*.040
# water lapping while waves run, splashes while the cry runs
lap=loop('386426',.5,9.,hz=250); wv=(1-ev(1.6,2.5))*(O<C[0])+(O>C[0])*(1-ev(10.6,12.6))+ev(20.8,21.2)*(1-ev(21.8,22.6)); wv*=.65+.35*np.sin(2*np.pi*(1.05/.56)*t); 
fx+=(lap*wv*.012)[:,None]
SP=[(.0,.55),(2.05,.75),(2.75,.45),(4.4,.8),(6.2,.55),(6.7,.6)]
def splash(t0,k,g_,pan=0.): a,d=SP[k%6]; put(t0,g_*rec('382649',a,d,-1+(k%3),.15,200),pan)
for j,(t0,g_) in enumerate([(3.05,.10),(3.45,.13),(14.35,.09),(14.8,.09),(15.45,.12),(16.1,.13),(16.75,.14),(17.35,.13),(18.0,.14),(18.6,.13),(22.9,.09)]): splash(nw(t0),j,g_,(-.3,.25,-.1)[j%3])
# earbud in and out of the water, small real drips
put(nw(.75),.09*rec('391948',0,.5,-3,.1)); put(nw(7.55),.05*rec('391948',0,.5,-7,.1)); put(nw(8.62),.09*rec('391948',0,.5,-2,.1)); 
# baby: one real cry, a real laugh
put(nw(2.42),.13*rec('391181',1.85,1.62,0,.12,200)); put(nw(13.52),.15*rec('391181',1.85,5.8,0,.3,200)); put(nw(22.45),.10*rec('391181',9.2,1.1,0,.2,200)); put(nw(24.0),.30*rec('260774',2.35,2.,0,.3,150))
# duck
sq=lambda a,d,p=0: rec('201285',a,d,p,.05,300)
put(nw(3.12),.07*sq(.12,.35,1)); put(nw(16.4),.06*sq(1.55,.35,-1)); put(nw(19.42),.13*sq(.12,.55,-3)); put(nw(19.45),.26*rec('333349',0,1.3,0,.5,150)); put(nw(20.0),.08*rec('398039',0,1.,2,.4)); put(nw(23.45),.13*sq(3.0,.5,2)); put(nw(24.38),.12*sq(5.0,.35,3))
# the two tubes and the ear tips: a cry on a phone speaker, less of it once the snug tip is on
ph=lambda a,d: bp(rec('391181',a,d,0,.25,200),550,3600); z=ph(9.2,1.2); put(BUY+.25,.06*z,.3); put(BUY+1.25,.035*ph(5.2,2.0),.3); y=ph(2.6,4.0); y*=1-.7*np.clip((np.arange(len(y))/SR-2.55)/.35,0,1); put(TIP+.25,.07*y,.25)
fx+=(lap*(en(BUY+1.2,BUY+1.4)*(1-en(BUY+2.0,BUY+2.3))+en(BUY+2.3,BUY+2.5)*(1-en(BUY+3.1,BUY+3.5)))*.014)[:,None]
tip=lambda p: lp(rec('235910',.45,.3,p,.1),3500,2); put(TIP+.83,.16*tip(-5),-.3); put(TIP+1.22,.10*tip(-2),-.3); put(TIP+2.43,.22*tip(-8))
hush=1-.8*(ev(.55,.62)*0+ev(19.12,19.2)*(1-ev(19.38,19.42))+ev(23.2,23.3)*(1-ev(23.42,23.46))); d6=(1-.55*np.clip(ve/.09,0,1))
mix=air*(1-.40*np.clip(ve/.09,0,1))[:,None]*hush[:,None]+fx*(d6*hush)[:,None]+vo[:,None]*1.05; mix[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]
raw=mix*.7/max(1,np.abs(mix).max()*.7/.97); sf.write('raw.wav',raw,SR)
# one level for the whole reel (-14 LUFS), with the few loudest moments held under .80
def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
g=10**((-14-lufs('raw.wav'))/20)
for _ in range(3):
    y=raw*g; k=np.abs(y).max(1); w=int(.004*SR); f=np.maximum.reduceat(k,np.arange(0,len(k),w)); e=np.minimum(1,.80/np.maximum(f,1e-9)); e=np.minimum(e,np.minimum(np.r_[e[1:],1],np.r_[1,e[:-1]]))
    for i in range(1,len(e)): e[i]=min(e[i],e[i-1]+.02)
    y=y*np.interp(np.arange(len(k)),np.arange(len(e))*w+w/2,e)[:,None]; sf.write('mix.flac',y,SR,subtype='PCM_24'); g*=10**((-14-lufs('mix.flac'))/20)
print('LUFS',lufs('mix.flac'),'peak',round(np.abs(y).max(),2))
