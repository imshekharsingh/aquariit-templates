"""Walk more this year, sound. Seven real recordings of steps, all CC0, one for each ground: 379207 snow, 249911 puddle, 429802 grass, 74924 sand, 321543 street, 259697 leaves, 405114 wood. 14 s, goes round in a circle."""
import os,subprocess,random,sys,numpy as np
from scipy.signal import butter,sosfiltfilt
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,'src'),os.path.join(H,'..')]; import walk
SR=48000; D=walk.DUR; NS=int(SR*D); X=np.zeros((NS,2)); T0=float(np.interp(0,walk._p,walk._g))-.10
def rd(i):
    f=next(p for p in(f'{H}/snd/{i}.flac',f'{H}/{i}.wav') if os.path.exists(p)); return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<f4').astype(float)
def bp(a,lo,hi): a=sosfiltfilt(butter(2,lo,'hp',fs=SR,output='sos'),a); return sosfiltfilt(butter(1,hi,'lp',fs=SR,output='sos'),a)
def steps(i,l,n,lo,hi,lev,pre=.02):
    "the n strongest separate steps of a recording, each evened out"
    a=bp(rd(i),lo,hi); w=int(.02*SR); e=np.sqrt(np.convolve(a*a,np.ones(w)/w,'same')); L=int(l*SR); s_=np.sqrt(np.convolve(a*a,np.ones(int(.12*SR))/int(.12*SR),'same')); out=[]; m=s_.copy(); m[:int(.06*SR)]=0; m[-L:]=0
    while len(out)<n and m.max()>0:
        k=int(np.argmax(m)); a0=max(0,k-int(.16*SR)); pk=e[a0:k+int(.1*SR)]; j=a0+int(np.argmax(pk>pk.max()*.4)); j0=max(0,j-int(pre*SR)); s=a[j0:j0+L].copy(); m[max(0,j-L):j+L]=0
        if i==249911: q=int(.012*SR); s=s/(np.sqrt(np.convolve(s*s,np.ones(q)/q,'same'))+1e-4)**.5       # the splash after the slap is lifted
        f=int(.006*SR); g=int(L*.45); s[:f]*=np.linspace(0,1,f); s[-g:]*=np.linspace(1,0,g)**2; r=np.sqrt((s**2).sum()/SR); out.append((j0/SR,s/r*.03*10**(lev/20)))
    print(i,[round(o[0],2) for o in out]); return [o[1] for o in out]
B=[steps(379207,.36,4,140,9000,0),steps(249911,.42,4,130,8500,-.5),steps(429802,.34,4,140,8500,0),steps(74924,.36,4,140,7500,.5),steps(321543,.26,5,90,6500,0),steps(259697,.36,4,160,8500,0),steps(405114,.30,4,80,6000,.5)]
def put(s,t,g,pan):
    j=(int(round(t*SR))-int(.02*SR))%NS; k=(np.arange(len(s))+j)%NS; X[k,0]+=s*g*np.cos((pan+1)*np.pi/4)*1.414; X[k,1]+=s*g*np.sin((pan+1)*np.pi/4)*1.414
R=random.Random(4); c=[0]*7
for i in range(26):
    n=26+i; t=walk.T[n]; k=int(np.floor((walk.X[n]+.05)/walk.TL))%7; q=B[k][c[k]%len(B[k])]; c[k]+=1; last=i==25
    print(round((t-T0)%D,2),'snow rain grass sand street leaves wood'.split()[k]); put(q,t-T0,10**((R.uniform(-1,1)-(3 if last else 0))/20),(-.16 if n%2 else .16))
X/=np.abs(X).max(); a=float(sys.argv[2]) if len(sys.argv)>2 else 3.2; X=np.tanh(X*a)/np.tanh(a); X*=10**(-1.8/20)/np.abs(X).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=X.astype('<f4').tobytes(),check=True)
