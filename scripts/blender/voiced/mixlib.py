"""Shared mixer for the gadget reels: a voice plus real CC0 recordings (rec/), a quiet recorded room, no synth, no music. -14 LUFS."""
from pathlib import Path
import numpy as np, json, soundfile as sf, subprocess, re
from scipy.signal import butter,sosfilt,resample_poly
HERE=Path(__file__).resolve().parent; REC=str(HERE/'rec'); SR=48000; fl=lambda x,f,k,o=2: sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
class Mix:
    def __init__(s,dur,clock=None): s.clock=json.load(open(clock)) if clock else None; s.n=int(SR*dur); s.vo=np.zeros(s.n); s.fx=np.zeros((s.n,2)); s.ends=[]
    def film(s,t):
        "time on the shots' own clock to film time (see pb.scene_time)"
        for p in (s.clock or {}).values():
            if p[0][1]<=t<p[-1][1]:
                i=next(i for i in range(1,len(p)) if t<p[i][1]); (a,x),(b,y)=p[i-1],p[i]; return a+(t-x)*(b-a)/(y-x)
        return t if not s.clock else max(p[-1][0] for p in s.clock.values())
    def voice(s,path,at):
        y,sr=sf.read(path); y=fl(resample_poly(y,SR,sr),75,'high'); y*=.17/np.sqrt(np.mean(y[np.abs(y)>.02]**2)); i=int(at*SR); m=min(len(y),s.n-i); s.vo[i:i+m]+=y[:m]; s.ends.append(round(at+len(y)/SR,2))
    def smp(s,k,a,d,rate=1.,lo=60,hi=14000,fi=.004,fo=.08):
        y,sr=sf.read(f'{REC}/{k}.flac'); y=y if y.ndim==1 else y.mean(1); y=y[int(a*sr):int((a+d*rate)*sr)]; x=np.arange(0,len(y)-1,rate*sr/SR); y=np.interp(x,np.arange(len(y)),y); y=fl(fl(y,lo,'high'),min(hi,20000),'low'); q=np.arange(len(y))/SR; y*=np.clip(q/fi,0,1)*np.clip((q[-1]-q)/fo,0,1); return y/np.abs(y).max()
    def put(s,t0,y,g,pan=0.): s._put(s.film(t0),y,g,pan)
    def _put(s,t0,y,g,pan=0.):
        i=max(0,int(t0*SR)); m=min(len(y),s.n-i); s.fx[i:i+m,0]+=g*y[:m]*(1-max(0,pan)); s.fx[i:i+m,1]+=g*y[:m]*(1+min(0,pan))
    def hit(s,t0,k,g,pre=.02,d=.4,rate=1.,pan=0.,at=None,**kw):
        "the loudest moment of the recording (or the one at second `at`) lands on t0"
        if at is None: y,sr=sf.read(f'{REC}/{k}.flac'); y=y if y.ndim==1 else y.mean(1); at=np.argmax(np.abs(y))/sr
        p=max(0,at-pre*rate); s._put(s.film(t0)-min(pre,at/rate),s.smp(k,p,d,rate,**kw),g,pan)
    def out(s,path,rng=None):
        ve=np.sqrt(fl(s.vo**2,6,'low',1).clip(0)); duck=1-.5*np.clip(ve/.07,0,1); vo=np.tanh(s.vo*1.5)/1.35
        r,sr=sf.read(f'{REC}/413566.flac'); r=r if r.ndim==1 else r.mean(1); r=resample_poly(r,160,147); r=np.tile(np.r_[r,r[::-1]],int(np.ceil(s.n/len(r)/2))+1)[:s.n]; r=fl(fl(r,60,'high'),1200,'low'); r*=.17*10**(-30/20)/np.sqrt((r**2).mean())
        x=r[:,None]+s.fx*duck[:,None]+vo[:,None]*1.05; x[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))[:,None]
        def lufs(f): return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
        sf.write(path,x*.5,SR,subtype='PCM_24'); g=.5*10**((-14-lufs(path))/20)
        for _ in range(3):
            y=x*g; k=np.abs(y).max(1); w=int(.004*SR); f=np.maximum.reduceat(k,np.arange(0,len(k),w)); e=np.minimum(1,.80/np.maximum(f,1e-9)); e=np.minimum(e,np.minimum(np.r_[e[1:],1],np.r_[1,e[:-1]]))
            for i in range(1,len(e)): e[i]=min(e[i],e[i-1]+.02)
            y=y*np.interp(np.arange(len(k)),np.arange(len(e))*w+w/2,e)[:,None]; sf.write(path,y,SR); g*=10**((-14-lufs(path))/20)
        print('line ends',s.ends,'| LUFS',lufs(path),'peak',round(np.abs(y).max(),2))
def reel(name):
    "the mix of <name>.json: its length, the shots' clock beside the scene, and the spoken lines line0.wav, line1.wav .. at their places"
    d=json.load(open(HERE/f'{name}.json')); c=HERE.parent/f"{d['scene']}.clock.json"; m=Mix(d['seconds'],c if c.exists() else None)
    for i,t in enumerate(d['at']): m.voice(f'line{i}.wav',t)
    return m
