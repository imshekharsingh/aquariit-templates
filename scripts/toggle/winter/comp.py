# Lay real frost (three CC0 window photographs) into the corners of the pane, evened out so our own light can fall on it.
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G,zoom
W,H=1080,1920
def flat(i):
    m=Image.open(f'photo-{i}.jpg').convert('L');m=m.resize((1400,round(m.height*1400/m.width)),Image.LANCZOS)
    a=np.log(np.asarray(m,np.float32)/255+.035);d=a-G(a,60);s=np.sqrt(G(d*d,90))+.12;return np.clip(.40+.27*d/s,0,1)
P={i:flat(i) for i in(21,47)}
def place(i,w,x,y,rot=0,flip=False):
    a=P[i];m=Image.fromarray((a*255).astype('uint8'))
    if flip:m=m.transpose(Image.FLIP_LEFT_RIGHT)
    s=w/m.width;m=m.resize((w,round(m.height*s)),Image.LANCZOS);k=Image.new('L',m.size,255)
    m=m.rotate(rot,Image.BICUBIC,expand=True);k=k.rotate(rot,Image.BICUBIC,expand=True)
    o=Image.new('L',(W,H));o.paste(m,(x,y));q=Image.new('L',(W,H));q.paste(k,(x,y));q=np.asarray(q,np.float32)/255
    return np.asarray(o,np.float32)/255,np.clip(G(q,18)*2-1,0,1)
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def cd(cx,cy,rx,ry):return np.hypot((X-cx)/rx,(Y-cy)/ry)   # distance from a corner, 1 = where frost runs out
L=[(place(21,1120,-430,760,8),cd(-20,1940,640,1010)),(place(47,1000,420,900,0,True),cd(1100,1940,500,720)),
   (place(21,900,430,-560,188),cd(1100,-20,600,760)),(place(47,820,-300,-420,176),cd(-20,-20,430,520))]
# keep the ice in the corners: the middle of every side runs out sooner
num=np.zeros((H,W),np.float32);den=num.copy()+1e-4;D=num.copy()+9
for (f,k),d in L:
    w=k*np.exp(-d*d*5)+1e-6*k;num+=f*w;den+=w;D=np.minimum(D,np.where(k>.02,d,9))
F=num/den
# thin line of frost along the frame, and nothing near the dial or the title
e=np.minimum(np.minimum(X,W-X)/150,np.minimum(Y,H-Y)/190);D=np.minimum(D,.62+.38*e)
r=np.hypot(X-540,Y-800);D=np.maximum(D,1.25-(r-370)/420);D=np.maximum(D,1.3-np.hypot((X-540)/300,(Y-1330)/190)*.62)
n=G(np.random.default_rng(3).normal(size=(H//4,W//4)),9);n=zoom(n/n.std(),4,order=1)
D=D+.07*n-.42*(F-.40)
M=np.clip((1.0-D)/.62,0,1);M=M*M*(3-2*M)
HZ=np.clip((.78-D)/.75,0,1)**1.4*(.8+.2*np.clip(n*.4+.5,0,1))
np.concatenate([(F*M),np.clip(D,0,9),G(HZ,3)]).astype(np.float32).tofile('ice.bin')
# when each point freezes: ice races along the crystals and creeps between them, so tips lead and the haze fills in behind
from skimage.graph import MCP_Geometric
s=lambda a:a[::2,::2]
f=np.clip((G(F,.8)-.32)/.30,0,1);cost=s(1/(.02+f**2.2));cost=np.where(s(D)>1.25,cost*3,cost)
seed=[(H//2-1,i) for i in range(0,190)]+[(j,0) for j in range(860,H//2)]+[(0,i) for i in range(390,W//2)]+[(j,W//2-1) for j in range(0,70)]+[(j,W//2-1) for j in range(740,H//2)]+[(H//2-1,i) for i in range(430,W//2)]+[(j,0) for j in range(0,120)]+[(0,i) for i in range(0,110)]
A,_=MCP_Geometric(cost).find_costs(seed);A=A.astype(np.float32)
on=s(M)>.08;v=np.sort(A[on]);R=np.interp(A,v,np.linspace(0,1,len(v)))          # even pace: equal area in equal time
R=zoom(R,2,order=1);R2=np.clip(G(R,16)+.10,0,1.2)
np.concatenate([(F*M),R,G(HZ,3),R2]).astype(np.float32).tofile('ice.bin')
