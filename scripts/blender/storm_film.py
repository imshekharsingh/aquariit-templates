"""The storm film's frames, finished: words, struck-out numbers, rain, glow, water on the lens.
python storm_film.py <folder with 0000.png ...> <fps> <out folder>   (the frames come from: storm.py <pct> <spp> <out> film <fps> <part> <parts>)"""
import sys,os,re,math,glob
from multiprocessing import Pool
from storm_post import *
SRC=open(HERE+'/storm.py').read(); FILM=eval(re.search(r'^FILM=(.*)$',SRC,re.M).group(1))
def timeline(fps):
    o=[]
    for m,a,b,v in FILM: o+=[(m,a+i*v/fps) for i in range(int(round((b-a)/v*fps)))]
    return o
FIRST=[('Storm.',540,215,96),('Where do you go?',540,318,96),('1',165,655,84),('2',527,655,84),('3',868,655,84)]
W1=[("Where's",540,300,104),("the dog?",540,408,104)]; W2=[("A roof isn't enough.",540,300,88),("Get inside.",540,404,104)]
STRIKE=dict(tree=1.0,shel=.72,car=.80,leap=3.92)
def words(m,t): return FIRST if m=='look' else W1 if m=='car' and t>1.62 else W2 if m=='leap' and t>3.70 else None
def white(m,t): a=STRIKE.get(m,9); return (.75 if m=='leap' else .5)*max(0,1-(t-a)/.13) if t>=a else 0
def row(im,m,t):
    "the three choices stay on top; what failed is struck out"
    if not(m in('tree','shel') or(m=='car' and t<1.55)): return im
    k=im.width/1080; im=write(im,[(c,x,300,104) for x,c in((330,'1'),(540,'2'),(750,'3'))],k,.8); q=2 if im.width>700 else 3; big=im.resize((im.width*q,im.height*q),3); d=ImageDraw.Draw(big); K=q*k
    def cross(x,u):
        if u<=0: return
        u=min(1,u/.14); d.line([((x-62)*K,352*K),((x-62+124*u)*K,(352-104*u)*K)],fill=(255,72,60),width=round(15*K))
    cross(330,(t-1.22) if m=='tree' else 1); cross(540,(t-.92) if m=='shel' else 1 if m=='car' else 0)
    if m=='car' and t>1.08: u=min(1,(t-1.08)/.2); d.arc([(750-80)*K,(300-80)*K,(750+80)*K,(300+80)*K],-90,-90+360*u,fill=(120,235,150),width=round(13*K))
    return big.resize(im.size,1)
def lens(im,t):
    "water from the shake lands on the glass in front of you, sits there, one drop runs"
    a=np.asarray(im,np.float32); H,W=a.shape[:2]; k=W/1080; g=np.random.default_rng(41); soft=blur(a,5*k); out=a.copy()
    for i in range(17):
        t0=4.50+.55*g.random(); r=(16+46*g.random()**2)*k; x,y=g.uniform(.05,.95)*W,g.uniform(.20,.95)*H; sx=g.uniform(.85,1.1)
        if abs(x/W-.5)<.24 and .45<y/H<.85: x=(x/W-.5>0 and .9 or .1)*W
        u=t-t0
        if u<=0: continue
        rr=r*min(1,.6+u*6); y+=(260*k*max(0,u-.2)**1.6 if i%5==0 else 0); x0,x1,y0,y1=int(max(0,x-rr*1.3)),int(min(W,x+rr*1.3)),int(max(0,y-rr*1.3)),int(min(H,y+rr*1.3))
        if x1-x0<3 or y1-y0<3: continue
        X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1)); dx,dy=(X-x)/(rr*sx),(Y-y)/rr; d=np.sqrt(dx*dx+dy*dy); al=np.clip((1-d)*rr/1.6,0,1)[...,None]; f=2.6*np.clip(d,0,1)**1.5
        px=np.clip(x-dx*rr*f*1.9,0,W-1).astype(int); py=np.clip(y-dy*rr*f*1.9,0,H-1).astype(int); c=soft[py,px]*(1.12-.62*np.clip(d,0,1)[...,None]**5); c=c+190*np.exp(-(((dx+.36)/.16)**2+((dy+.42)/.13)**2))[...,None]
        out[y0:y1,x0:x1]=out[y0:y1,x0:x1]*(1-al)+c*al
    return Image.fromarray(np.clip(out,0,255).astype(np.uint8))
def go(a):
    i,m,t,src,out,fps=a; dry=1. if m=='car' else (min(1,max(0,(t-3.35)/.45)) if m=='leap' else 0); wet=(.6 if m=='leap' else .3 if m=='shel' else 1)*(1-dry)
    im=finish(Image.open(src),i/fps,None,wet,1.2 if m!='look' else 1.); w=white(m,t)
    if w: im=Image.blend(im,Image.new('RGB',im.size,(247,248,255)),min(1,w))
    if m=='leap' and t>4.5: im=lens(im,t)
    q=words(m,t); im=write(im,q,im.width/1080) if q else row(im,m,t); im.crop((0,0,im.width//2*2,im.height//2*2)).save(f'{out}/{i:04d}.png')
if __name__=='__main__':
    src,fps,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; os.makedirs(out,exist_ok=True)
    J=[(i,m,t,f'{src}/{i:04d}.png',out,fps) for i,(m,t) in enumerate(timeline(fps)) if os.path.exists(f'{src}/{i:04d}.png')]
    with Pool(4) as p: p.map(go,J,2)
    print(len(J),len(J)/fps)
