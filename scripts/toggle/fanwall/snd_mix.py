"""The fan, sound. Real recordings, all CC0: 433874 a small fan at its highest speed; 399012 the click of a wrench, for the dial; 164475 and 164476 an umbrella shaken open and shut, 244978 a flag, for the sheets. The fan slows down in front of its own picture, a second of near silence, then it starts again. 12.5 s, goes round in a circle."""
import os,subprocess,sys,numpy as np
from scipy.signal import butter,sosfiltfilt,resample
H=os.path.dirname(os.path.abspath(__file__)); SR=48000; D=12.5; NS=int(SR*D); X=np.zeros((NS,2)); REL=[-.30,1.30,2.90,4.50,6.10,10.10]; CLK=[-.48,1.12,2.72,4.32,5.92,9.42]
def rd(i,a,b,lo,hi):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/snd/{i}.flac','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<f4').astype(float); x=sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x); x=x[int(a*SR):int(b*SR)]; return x/np.sqrt((x**2).mean())*.05
def put(s,t,g,p0,p1,fa=.03,fb=.15):
    n=len(s); s=s.copy(); a,b=int(fa*SR),int(fb*SR); s[:a]*=np.linspace(0,1,a); s[-b:]*=np.linspace(1,0,b)**1.5; p=np.linspace(p0,p1,n); k=(np.arange(n)+int(round(t*SR)))%NS; X[k,0]+=s*g*np.cos((p+1)*np.pi/4)*1.414; X[k,1]+=s*g*np.sin((p+1)*np.pi/4)*1.414
c=int(.6*SR); h=rd(433874,15.9,28.2,160,5000); w=np.sqrt(np.linspace(0,1,c)); q=h[SR:SR*3].copy(); q=q[:2*SR]; h2=h.copy(); h2[-c:]=h2[-c:]*w[::-1]+q[:c]*w; h=np.concatenate([h2,q[c:]])[:NS+c]; b=h[:NS].copy(); b[:c]=b[:c]*w+h[NS:NS+c]*w[::-1]
def s3(x,a,b): u=np.clip((x-a)/(b-a),0,1); return u*u*(3-2*u)
T=np.arange(NS)/SR; v=np.where(T<9.42,1-s3(T,6.75,8.15),s3(T,9.42,10.15)); lo=sosfiltfilt(butter(2,500,'lp',fs=SR,output='sos'),b); b=(b*v+lo*(1-v)*.9)*(.03+.97*v**1.6)      # loudness and brightness follow the blades
X[:,0]+=b*.20; X[:,1]+=np.roll(b,900)*.20
F=[rd(164475,.85,1.85,150,7000),rd(164476,.78,1.85,150,7000)]; G=rd(244978,0,.42,150,7000); K=rd(399012,2.53,2.62,200,9000)
for k,r in enumerate(REL):
    s=F[k%2]; m=[1.12,1.0,1.22,1.08,.92,1.15][k]; put(resample(s,int(len(s)*m)),r+.32,.95,-.5,.8); put(resample(G,int(len(G)*1.25)),r+.12,.40,-.6,-.2,.05,.2); put(K,CLK[k]+.06,.42,-.15,-.15,.002,.03)
X/=np.abs(X).max(); a=2.6; X=np.tanh(X*a)/np.tanh(a); X*=10**(float(sys.argv[2] if len(sys.argv)>2 else -1.8)/20)/np.abs(X).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=X.astype('<f4').tobytes(),check=True)
