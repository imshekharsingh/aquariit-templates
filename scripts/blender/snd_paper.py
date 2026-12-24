"""Sounds for the paper look: real recordings (sounds/, CC0) cut to what moves on screen. No synth, no music.
put() places one, room() lays a quiet real place underneath, mix() adds the voice and writes the file."""
import os, subprocess, numpy as np, scipy.signal as sg, scipy.io.wavfile as wf
sr=48000; MAX=30; L=np.zeros(MAX*sr); R=np.zeros(MAX*sr); rng=np.random.default_rng(5); ROOM=np.zeros((2,MAX*sr)); HERE=os.path.dirname(os.path.abspath(__file__))      # up to 30 s; mix() cuts to length
def load(n):
    x=subprocess.run(['ffmpeg','-v','error','-i',f'{HERE}/sounds/{n}.flac','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout; return np.frombuffer(x,np.float32).astype(float)
def bp(x,a,b): return sg.sosfilt(sg.butter(2,[a,b],'band',fs=sr,output='sos'),x)
def pitch(x,b): return np.interp(np.arange(0,len(x)-1,b),np.arange(len(x)),x)
def level(x): return x/(np.sqrt(np.sort(x**2)[-max(1,len(x)//4):].mean())+1e-9)*.25                         # every take equally loud before its own gain
def cut(x,a,d,fade=.02):
    y=x[int(a*sr):int((a+d)*sr)].copy(); k=int(.002*sr); y[:k]*=np.linspace(0,1,k); k=min(len(y),int(fade*sr)); y[-k:]*=np.linspace(1,0,k)**2; return y
def put(x,t,g=1.,pan=0.):
    i=max(0,int(t*sr)); m=min(len(x),len(L)-i); L[i:i+m]+=x[:m]*g*np.cos((pan+1)*np.pi/4)*1.2; R[i:i+m]+=x[:m]*g*np.sin((pan+1)*np.pi/4)*1.2
last={}
def take(kind,n):
    "which of n takes to play: never the same one twice in a row"
    k=int(rng.choice([i for i in range(n) if i!=last.get(kind)])); last[kind]=k; return k
RUSTLE,CRUMPLE,NEWS,THUD,BOX,WOOD,TICK,MOUSE=map(load,('rustle','crumple','newspaper','thud','cardboard','wood','tick','mouse'))
def paper(d,bright=1.):
    "a sheet being pulled for d seconds: overlapping pieces of real handling, following the pull"
    src,a,b=((RUSTLE,.35,1.0),(NEWS,.15,1.4),(NEWS,1.5,3.3))[take('paper',3)]; m=int(d*sr); g=int(min(.26,d*.6)*sr); out=np.zeros(m+2*g); w=np.sin(np.pi*np.arange(g)/g)**2; i=0
    while i<m+g//2:
        s=int(rng.uniform(a*sr,max(a*sr+1,b*sr-g*1.1))); p=pitch(src[s:s+int(g*1.12)],rng.uniform(.96,1.08)*min(1.1,bright)); p=p[:g] if len(p)>=g else np.pad(p,(0,g-len(p))); out[i:i+g]+=p*w; i+=g//2
    x=level(bp(out[g//2:g//2+m],180,9000)); u=np.linspace(0,1,m); return x*np.sin(np.pi*np.clip(u,0,1))**.6
def crinkle(d=.45): return level(cut(CRUMPLE,(.08,.42,.72)[take('crinkle',3)],d,.2))                                  # a sheet lifted by its edge
def thup(b=1.):
    "paper coming to rest: a soft hollow thud with a little of the sheet in it"
    x=pitch(cut(THUD,.0,.5,.3),b*rng.uniform(.95,1.05)*1.25); y=cut(RUSTLE,(.48,.62,1.42)[take('thup',3)],.16,.12); x=level(x); x[:len(y)]+=level(y)*.35; return x
def slap(b=1.):
    "a stiff card landing flat"
    a=(1.0,4.6,6.5)[take('slap',3)]; return level(bp(pitch(cut(BOX,a,.4,.25),b*rng.uniform(1.1,1.25)),110,9000))
def pin(b=1.):
    x=level(pitch(cut(WOOD,0,.2,.12),b*rng.uniform(1.15,1.3))); y=level(cut(TICK,.12,.1,.05)); x[:len(y)]+=y*.4; return x
def tick(b=1.): return level(bp(pitch(cut(TICK,.12,.12,.06),b),200,5000))
def click(): return level(cut(MOUSE,.13,.18,.05))
def room(name,db=-30.):
    "a real place, quietly, about db below the voice; its loop is joined so softly that it can't be heard"
    x=load(name); k=sr; y=x[k:].copy(); y[-k:]=y[-k:]*np.linspace(1,0,k)**.5+x[:k]*np.linspace(0,1,k)**.5; y=np.tile(y,MAX*sr//len(y)+2); y=sg.sosfilt(sg.butter(2,[90,7000],'band',fs=sr,output='sos'),y); y*=.16*10**(db/20)/np.sqrt((y**2).mean())
    ROOM[0]+=y[:MAX*sr]; ROOM[1]+=y[len(y)//3:len(y)//3+MAX*sr] if len(y)//3+MAX*sr<=len(y) else y[-MAX*sr:]
def mix(D,narration,out,db=2.,hush=()):
    "voice on top, the objects step back 6 dB under the words, about -14 LUFS. hush: the key moments; everything but the voice goes quiet just before them"
    n=round(sr*D); S=np.stack([L,R])[:,:n]+ROOM[:,:n]; t=np.arange(n)/sr
    for h in hush: S*=1-.85*np.interp(t,[h-.5,h-.38,h-.03,h],[0,1,1,0])
    _,v=wf.read(narration); v=v.astype(float).T/32768; v=np.pad(v,((0,0),(0,max(0,n-v.shape[1]))))[:,:n]
    env=sg.sosfiltfilt(sg.butter(1,6,fs=sr,output='sos'),np.abs(v).mean(0)); S*=1-.5*np.clip(env/.04,0,1)
    S=S+v*(.16/np.sqrt((v[np.abs(v)>.02]**2).mean())); S*=np.interp(t,[0,D-.4,D],[1,1,0]); S=np.tanh(S*1.15)/1.15
    S=np.clip(S*.8/np.abs(S).max(),-1,1).T.astype(np.float32)
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-af',f'volume={db}dB,alimiter=limit=.72:attack=3:release=60:level=false','-c:a','flac','-sample_fmt','s32',out],input=S.tobytes(),check=True)
