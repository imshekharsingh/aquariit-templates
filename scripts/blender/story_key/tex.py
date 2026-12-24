"textures made in numpy (all original): wood, scratches, plaster, lettering, outside views"
import numpy as np, os
from scipy.ndimage import gaussian_filter as G, gaussian_filter1d as G1
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT=os.environ['TX']; HERE=os.path.dirname(os.path.abspath(__file__)); os.makedirs(OUT,exist_ok=True)
def nz(R,shape,*sig):
    a=G(R.standard_normal(shape).astype('f4'),sig,mode='wrap'); return (a-a.mean())/a.std()
def save(n,a,lin=True):
    a=np.clip(a,0,1)
    if lin: a=np.where(a<.0031308,a*12.92,1.055*a**(1/2.4)-.055)
    Image.fromarray((a*255+.5).astype('u1')).save(f'{OUT}/{n}.png')
def mix(a,b,t): return np.array(a,'f4')*(1-t[...,None])+np.array(b,'f4')*t[...,None]
def wood(name,w,h,ppc,seed,light,dark,pore,cx=.3,sp=.33,cath=.10,porek=1.):
    "x across, rows = along the grain (top first)"
    R=np.random.default_rng(seed); H,W=int(h*ppc),int(w*ppc); p=ppc; s=(H,W)
    x=np.linspace(-w/2,w/2,W)[None]; z=np.linspace(h/2,-h/2,H)[:,None]
    warp=nz(R,s,3.2*p,.9*p)*.30+nz(R,s,1.0*p,.35*p)*.05+nz(R,s,.5*p,.06*p)*.012
    d=.35+cath*np.abs(z-h*.12+nz(R,s,3*p,3*p)*.7); r=np.sqrt((x-cx+warp)**2+d**2)
    r=r+ .10*np.sin(r*2.1+1)+.05*np.sin(r*5.3)
    ph=(r/sp)%1.; ring=np.clip(ph,0,1)**3.2; ring=np.where(ph>.93,ring*(1-(ph-.93)/.07),ring); ring=G(ring,(1,1.2))
    fib=nz(R,s,.9*p,.010*p)*.5+nz(R,s,2.2*p,.03*p)*.6; band=nz(R,s,5*p,.55*p)
    t=np.clip(.36+.50*ring+.085*fib+.13*band,0,1)
    q=R.random(s).astype('f4'); po=(q>1-.0011*(1+.8*ring)*porek).astype('f4'); po=G1(G1(po,.085*p,axis=0),.0055*p+.35,axis=1); po=np.clip(po/np.percentile(po,99.6),0,1)
    c=mix(light,dark,t); c=c*(1-.72*po[...,None])+np.array(pore)*.72*po[...,None]
    c*=1+.10*nz(R,s,.06*p,.02*p)[...,None]*.5
    save(name,c); save(name+'_h',np.clip(.62-.40*po-.10*ring+.035*fib,0,1),False)
def scratches():
    R=np.random.default_rng(3); n=2048; im=Image.new('L',(n*2,n*2),0); d=ImageDraw.Draw(im)
    for i in range(2600):
        x,y=R.random(2)*n*2; a=R.normal(1.35,.55) if R.random()<.7 else R.random()*3.14; L=R.exponential(170)+20; b=R.normal(0,.12); g=int(40+R.random()**2*215)
        pts=[(x+math_c(a+b*k/8)*L*k/8,y+math_s(a+b*k/8)*L*k/8) for k in range(9)]; d.line(pts,fill=g,width=1 if R.random()<.8 else 2)
    im=np.asarray(im.resize((n,n),Image.LANCZOS),'f4')/255
    sm=np.clip(nz(R,(n,n),40,40)*.25+nz(R,(n,n),9,9)*.12+.5,0,1); pit=(nz(R,(n,n),2.2,2.2)>2.9).astype('f4'); pit=G(pit,1)
    Image.fromarray((np.stack([np.clip(im*1.3,0,1),sm,pit],-1)*255).astype('u1')).save(f'{OUT}/scr.png')
from math import cos as math_c, sin as math_s
def plaster():
    R=np.random.default_rng(9); s=(1600,1600); a=nz(R,s,60,60)*.5+nz(R,s,14,30)*.35+nz(R,s,4,5)*.22+nz(R,s,1.2,1.2)*.10
    t=np.clip(.5+a*.22,0,1); save('plaster',mix((.42,.27,.145),(.60,.41,.235),t)); save('plaster_h',np.clip(.5+.2*a,0,1),False)
def keymark(name,mask2d,w,h):
    "mask2d float image of the key shape in board space -> blurred stain"
    save(name,mask2d,False)
FONT=os.environ.get('KEYFONT',f'{HERE}/fonts/LaBelleAurore.ttf')
def paper():
    W,H=1300,2150; R=np.random.default_rng(5); s=(H,W)
    base=nz(R,s,90,90)*.3+nz(R,s,3,3)*.10+nz(R,s,1,6)*.10+nz(R,s,6,1)*.08
    c=mix((.82,.71,.52),(.92,.83,.66),np.clip(.5+base*.3,0,1))
    fl=(nz(R,s,1.4,1.4)>3.3).astype('f4'); fl=G(fl,1.2); c=c*(1-.4*fl[...,None]); 
    ink=Image.new('L',(W,H),0); ls=LINES
    for tx,x,y,sz,rot in ls:
        f=ImageFont.truetype(FONT,sz); l=Image.new('L',(W+400,800),0); ImageDraw.Draw(l).text((200,130),tx,font=f,fill=255); l=l.rotate(rot,Image.BICUBIC,center=(200,260)); ink.paste(255,(x-200,y-130),l)
    i=np.asarray(ink,'f4')/255
    # a pen: slight wobble, wider where it slows, thinner ink on fast strokes
    from scipy.ndimage import map_coordinates
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); i=map_coordinates(i,[yy+nz(R,s,26,26)*2.0,xx+nz(R,s,26,26)*2.0],order=1)
    i=np.clip((G(i,2.6)-.20+.03*nz(R,s,30,30))*4.2,0,1); flow=np.clip(.93+.05*nz(R,s,28,40)+.02*nz(R,s,1.5,1.5),.7,1)
    i=i*flow; c=c*(1-i[...,None])+np.array((.014,.017,.040))*i[...,None]
    save('paper',c); save('paper_h',np.clip(.5+base*.35-.16*i,0,1),False)
LINES=[('You',330,425,345,3),('never',365,835,345,2),('need to',195,1195,335,3),('knock.',265,1560,345,2)]
def bedtag():
    W,H=1000,1500; R=np.random.default_rng(6); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); f=ImageFont.truetype(f'{HERE}/fonts/Overlock-Black.ttf',262); g=ImageFont.truetype(f'{HERE}/fonts/Overlock-Black.ttf',560)
    for tx,ff,y in(('DORM',f,410),('14',g,610)):
        b=d.textbbox((0,0),tx,font=ff); d.text(((W-b[2]-b[0])/2,y),tx,font=ff,fill=255)
    a=np.asarray(im,'f4')/255; wear=np.clip(1-.8*(nz(R,(H,W),5,5)+.8*nz(R,(H,W),30,30)>2.6),0,1); wear=G(wear.astype('f4'),1.5)
    Image.fromarray((np.stack([G(a,1)*wear,G(a,4),a*0],-1)*255).astype('u1')).save(f'{OUT}/bed.png')
def views():
    "what is behind the door glass: day (warm garden) and night (rain street)"
    R=np.random.default_rng(12); s=(1200,900); y=np.linspace(1,0,1200)[:,None]*np.ones(900)
    g=np.clip(.5+.35*nz(R,s,40,40)+.2*nz(R,s,15,15),0,1); d=mix((.30,.24,.11),(1.,.82,.55),np.clip(y*.9+.5*(g-.5)+.1,0,1)); save('day',d)
    n=mix((.012,.022,.040),(.10,.16,.24),np.clip(y*.75+.35*(g-.5),0,1)); yy,xx=np.mgrid[0:1200,0:900]
    for cx,cy,r,c in((500,560,42,(1.,.60,.24)),(340,640,26,(.9,.55,.25)),(690,610,30,(.55,.75,.95)),(610,820,22,(.8,.5,.2))): m=np.clip((r-np.hypot(xx-cx,yy-cy))/6,0,1)[...,None]; n=n*(1-m)+np.array(c)*m
    save('night',n)
if __name__=='__main__':
    wood('walnut',9,22,150,4,(.150,.070,.031),(.040,.0175,.0085),(.010,.005,.003)); wood('oak',12,60,60,8,(.40,.215,.090),(.22,.105,.040),(.09,.04,.018),cx=1.5,sp=.42,cath=.05,porek=.8)
    scratches(); plaster(); paper(); bedtag(); views()
