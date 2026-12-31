"""Puts faults into copies of a clean film, to test listen.py: python faults.py <film.mp4> <dog bark.wav> <folder>"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import listen,numpy as np,soundfile as sf,subprocess,glob
F,DOG,OUT=sys.argv[1:4]; SR=48000
x=listen.load(F,SR,2).copy(); s=lambda t:int(t*SR)
def save(y,n): sf.write(f'{OUT}/{n}.wav',np.clip(y,-1,1).T,SR); subprocess.run(['ffmpeg','-y','-v','error','-i',f'{OUT}/{n}.wav','-c:a','aac','-b:a','128k','-movflags','+faststart',f'{OUT}/{n}.mp4'],check=True)
a=x.copy()
a[:,s(3.8)]+=.6                                                   # click (between words)
a[:,s(4.80):s(4.88)]=0                                           # 80 ms hole inside "vanished"
dog=listen.load(DOG,SR,2); i=np.abs(dog[0]).argmax(); d=dog[:,max(0,i-s(.2)):max(0,i-s(.2))+s(.6)]; d=d/np.abs(d).max()*.5; a[:,s(5.45):s(5.45)+d.shape[1]]+=d   # wrong sound in a pause
rng=np.random.default_rng(1); n=s(9.44)-s(9.0); a[:,s(9.0):s(9.44)]+=rng.normal(0,.28,n)                 # noise over "close"
a[:,s(10.5):s(11.2)]=np.clip(a[:,s(10.5):s(11.2)]*6,-.7,.7)            # crackle over "Look for a face"
a[:,s(11.50):s(11.80)]=x[:,s(14.42):s(14.72)]   # "mirror" replaced by "drop"
save(a,'faults-A'); save(x[:,:s(14.93)],'faults-B')              # B: the film ends inside the last word
q=x.copy(); q[1]=-q[0]; q*=.2; save(q,'faults-C')                 # C: quiet, and the two channels cancel
