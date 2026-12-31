"""Headphones on, sound. Real recordings, all CC0: 399070 a waiting crowd, 423648 a keyboard, 388610 a printer, 425077 street traffic with horns, 432689 an old telephone, 422651 a phone picked up (the headphones landing and the cup closing). 12 s, goes round in a circle."""
import os,subprocess,sys,numpy as np
from scipy.signal import butter,sosfiltfilt
H=os.path.dirname(os.path.abspath(__file__)); SR=48000; D=12.; NS=int(SR*D); ON,UP1,DN1,OFF=1.05,4.6,7.6,10.4
def rd(i,lo,hi,a=0,b=99):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/snd/{i}.flac','-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,'<f4').astype(float); x=sosfiltfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x)[int(a*SR):int(b*SR)]; return x/np.sqrt((x**2).mean())*.05
def loop(x):
    "laid round in a circle, seams faded into each other"
    x=x[:int(12.1*SR)].copy(); c=int(.15*SR); o=np.zeros(NS); w=np.sqrt(np.linspace(0,1,c)); x[:c]*=w; x[-c:]*=w[::-1]; n=int(np.ceil(NS/(len(x)-c)))
    for k in range(n): np.add.at(o,(np.arange(len(x))+int(k*NS/n))%NS,x)
    return o
L=[(rd(399070,180,6000,.6,11.6),.80,-.2),(rd(423648,300,9000),.40,-.6),(rd(388610,200,7000),.28,.7),(rd(425077,180,6000),.55,.5),(rd(432689,300,7000,0,4),.40,.3)]
A=np.zeros((NS,2))
for x,g,p in L: y=loop(x)*g; A[:,0]+=y*np.cos((p+1)*np.pi/4)*1.414; A[:,1]+=y*np.sin((p+1)*np.pi/4)*1.414
t=np.arange(NS)/SR
def sm(a,b): u=np.clip((t-a)/(b-a),0,1); return u*u*(3-2*u)
loud=1-sm(ON-.02,ON+.35)+sm(OFF-.05,OFF+.45); cup=sm(UP1,UP1+.18)*(1-sm(DN1-.08,DN1+.06))
low=np.stack([sosfiltfilt(butter(2,420,'lp',fs=SR,output='sos'),A[:,i]) for i in(0,1)],1); X=A*loud[:,None]+low*(.10*(1-loud)*(1-cup))[:,None]+A.mean(1)[:,None]*cup[:,None]*np.array([.10,.95])
K=rd(422651,150,7000); e=np.convolve(K**2,np.ones(480)/480,'same'); k=int(np.argmax(e)); K=K[max(0,k-960):k+int(.16*SR)]; K=K/np.abs(K).max()*.55; K[-4800:]*=np.linspace(1,0,4800); K[:200]*=np.linspace(0,1,200)
for a,g in((ON,1.),(DN1,.8)): j=int(a*SR)-900; X[j:j+len(K)]+=K[:,None]*g
X/=np.abs(X).max(); a=1.8; X=np.tanh(X*a)/np.tanh(a); X*=10**(float(sys.argv[2] if len(sys.argv)>2 else -3.)/20)/np.abs(X).max()
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','pcm_s24le',sys.argv[1]],input=X.astype('<f4').tobytes(),check=True)
