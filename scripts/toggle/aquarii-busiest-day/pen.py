"""The pen: python pen.py <first> <last> [step]. Clean outlines from the object picture, banknote shading from the light picture, colour only for orders and what matters."""
import sys,json,os,numpy as np; from PIL import Image,ImageFilter,ImageDraw,ImageFont
COVER='COVER' in os.environ; W,H=1440,2560; IN=os.environ['BL_OUT']; OUT=IN+'/ink'; os.makedirs(OUT,exist_ok=True); F0,F1=map(int,sys.argv[1:3]); FK=int(sys.argv[3]) if len(sys.argv)>3 else 1
D=json.load(open('times.json')); TM=D['TM']; CAPS=D['CAPS']; END=D['end']
Wd=lambda i,w,n=0: TM[i]['at']+[x for x in TM[i]['w'] if x[0].startswith(w)][n][1]
ez=lambda x:(lambda v:v*v*(3-2*v))(np.clip(x,0,1)); PAP=np.array([246,243,237],np.float32); NAVY=np.array([20,34,70],np.float32); COL=dict(pale=np.array([196,216,240],np.float32),orange=np.array([235,120,32],np.float32),blue=np.array([64,124,205],np.float32))
blur=lambda a,s:np.asarray(Image.fromarray(np.uint8(np.clip(a,0,1)*255)).filter(ImageFilter.GaussianBlur(s)),np.float32)/255
y,x=np.mgrid[0:H,0:W].astype(np.float32); rng=np.random.default_rng(1); GR=rng.normal(0,2.2,(1920,1080,1)).astype(np.float32)
def smooth(seed,cell): r=np.random.default_rng(seed); return np.asarray(Image.fromarray(np.uint8(r.random((H//cell+2,W//cell+2))*255)).resize((W,H),3),np.float32)/127.5-1
WOB=[(smooth(s,46)*1.5,smooth(s+50,46)*1.5) for s in range(3)]; PRES=.80+.20*smooth(9,60)
def hatch(tone,hg,ang,gap,lo,hi):
    t=np.radians(ang); u=(x*np.cos(t)+y*np.sin(t)+hg*30)/gap; d=np.abs(u-np.round(u))*2; th=np.clip((hi-tone)/(hi-lo),0,1)*.84; return np.clip((th-d)*gap*.5+.5,0,1)*(th>.04)
FT=lambda z:ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/sg800.ttf',z)
LOGO=Image.open('logo.png').convert('RGB')
def frame(n):
    m=json.load(open(f'{IN}/id/{n:04d}.json')); a=np.asarray(Image.open(f'{IN}/id/{n:04d}.png').convert('RGB')); t=n/12
    ids=a[...,0].astype(np.int32)+256*a[...,1].astype(np.int32); nz=a[...,2].astype(np.int16)
    L=np.asarray(Image.open(f'{IN}/lum/{n:04d}.png').convert('L').resize((W,H),3),np.float32)/255; tone=np.clip((L-.13)/.70,0,1)
    N=int(ids.max())+1; tone=np.where((ids==0)|(ids==m['sheet']),tone+.20,tone); pave=np.zeros(max(N,2),bool); pave[[k for k in m['pave'] if k<N]]=1; flat=pave.copy(); flat[0]=1; 
    if m['sheet']<N: flat[m['sheet']]=1
    # outlines: where the object changes, or its surface turns sharply
    def jump(ax,k):
        b=np.roll(ids,-k,ax); g=ids!=b; pv=pave[ids]|pave[b]; ob=g&~(flat[ids]&flat[b]); cr=(~g)&(np.abs(nz-np.roll(nz,-k,ax))>34); return ob,g&pv&flat[ids]&flat[b],cr
    e1=jump(0,1); e2=jump(1,1); ob=e1[0]|e2[0]; pv=e1[1]|e2[1]; cr=e1[2]|e2[2]
    dil=lambda b,s:np.asarray(Image.fromarray(np.uint8(b*255)).filter(ImageFilter.MaxFilter(s)),np.float32)/255
    line=np.maximum(blur(dil(ob,3),.8)*1.15,np.maximum(blur(cr*1.,.7)*1.0,blur(pv*1.,.8)*.42)); line[:,-3:]=0; line[-3:]=0
    hg=blur(L,5); hat=np.maximum.reduce([hatch(tone,hg,76,8.6,.06,.80),hatch(tone,hg,18,8.6,.0,.36),hatch(tone,hg,134,9.4,-.06,.17)]); hat*=np.where(flat[ids],.62,1.); cl=np.zeros(N,bool); cl[[k for k in m['clean'] if k<N]]=1; hat=np.where(cl[ids],0,hat)
    # an object is drawn from left to right: its lines first, its shading after
    if m['rev']:
        A=np.ones(N,np.float32)*2; 
        for k,v in m['rev'].items():
            if int(k)<N: A[int(k)]=v
        s=8; sub=ids[::s,::s].ravel(); xs=(x[::s,::s]+.55*y[::s,::s]).ravel(); lo=np.full(N,1e9); hi=np.full(N,-1e9); np.minimum.at(lo,sub,xs); np.maximum.at(hi,sub,xs); lo=np.where(lo>1e8,0,lo); hi=np.where(hi<=lo,lo+1,hi)
        q=(x+.55*y-lo[ids])/(hi-lo+30)[ids]; r=A[ids]; line=line*np.clip((r*1.5-q)*12,0,1); hat=hat*np.clip((r*2.2-1.15-q)*8,0,1); r2=np.clip(r*2-1,0,1)
    else: r2=1.
    dx,dy=WOB[(n//3)%3]; ii=np.clip(y+dy,0,H-1).astype(np.int32),np.clip(x+dx,0,W-1).astype(np.int32); line=line[ii]*PRES
    lut=np.zeros((N,3),np.float32)+PAP
    for k,v in m['cat'].items():
        if int(k)<N and v in COL: lut[int(k)]=COL[v]
    col=lut[ids]; col=PAP+(col-PAP)*(r2[...,None] if np.ndim(r2) else r2)
    ink=np.clip(np.maximum(line,hat*.92),0,1)[...,None]; im=col*(1-ink)+NAVY*ink
    im=np.asarray(Image.fromarray(np.uint8(np.clip(im,0,255))).resize((1080,1920),1),np.float32)
    yy=np.arange(1920)[:,None,None]; k=np.clip((yy-1385)/95,0,1); hd=float(ez((t-TM[2]['at']+.1)/.6)*ez((TM[6]['at']-.2-t)/.5)); k=np.maximum(k,np.clip((210+365*hd-yy)/80,0,1)*(1 if hd==0 else max(hd,.01))); im=im*(1-k)+PAP*k
    im=Image.fromarray(np.uint8(np.clip(im+GR,0,255))); over(im,t,n); im.save(f'{OUT}/{n:04d}.png',compress_level=1)
def rough(d,p,w,c,n,seed=0):                                 # a pen line through points, a little alive
    r=np.random.default_rng(seed+(n//3)%3); q=[]; 
    for (x0,y0),(x1,y1) in zip(p,p[1:]):
        k=max(2,int(np.hypot(x1-x0,y1-y0)/14)); q+=[(x0+(x1-x0)*i/k,y0+(y1-y0)*i/k) for i in range(k)]
    q.append(p[-1]); q=[(a+r.normal(0,.7),b+r.normal(0,.7)) for a,b in q]; d.line(q,fill=c,width=w,joint='curve')
NV=(20,34,70); BL=(47,104,176)
def over(im,t,n):
    if COVER:                                                # the cover: the crowd at the closed shop, the question on top
        d=ImageDraw.Draw(im,'RGBA'); d.text((540,335),'Website down',font=FT(126),fill=NV,anchor='mm'); d.text((540,475),'on sale day?',font=FT(126),fill='#d9660a',anchor='mm'); d.text((540,1560),'3 fixes. One is often free.',font=FT(66),fill=NV,anchor='mm'); return
    d=ImageDraw.Draw(im,'RGBA'); a=TM[2]['at']+.2; b=TM[6]['at']-.5
    if a<=t<b:                                               # where we are: front, till, back
        X=[205,540,875]; Y=288; now=-1 if t<TM[3]['at']-.1 else 0 if t<TM[4]['at']-.1 else 1 if t<TM[5]['at']-.1 else 2
        l=ez((t-a)/1.0); rough(d,[(205,Y),(205+670*float(l),Y)],4,NV,n)
        for i,(xx,s) in enumerate(zip(X,('front','checkout','back'))):
            if l*670<670*i/2-2: continue
            r=46 if i==now else 38; d.ellipse((xx-r,Y-r,xx+r,Y+r),fill=BL if i==now else (246,243,237)); th=np.linspace(-1.4,5.1,40); rough(d,[(xx+r*np.cos(q),Y+r*np.sin(q)) for q in th],4,NV,n,i+3)
            d.text((xx,Y+1),str(i+1),font=FT(46),fill='#ffffff' if i==now else NV,anchor='mm'); d.text((xx,Y+88),s,font=FT(46 if i==now else 40),fill=BL if i==now else NV,anchor='mm')
            h,at=(('often free',Wd(3,'often')-.15),('costs more',Wd(4,'still')-.1),('low cost',Wd(5,'second')))[i]; u=int(255*float(ez((t-at)/.3)))
            if u: d.text((xx,Y+150),h,font=FT(56),fill=(200,95,0,u),anchor='mm')
    def bub(st,cx,cy,w,h,tx,fill,fg,tail):
        u=float(ez((t-st)/.45)); 
        if u<=.05: return
        r=44; P=[]; 
        for ax,ay,q0 in((cx+w/2-r,cy+h/2-r,0),(cx-w/2+r,cy+h/2-r,90),(cx-w/2+r,cy-h/2+r,180),(cx+w/2-r,cy-h/2+r,270)): P+=[(ax+r*np.cos(np.radians(q0+q)),ay+r*np.sin(np.radians(q0+q))) for q in range(0,91,10)]
        tp=[(cx+tail*w*.30+22,cy+h/2),(cx+tail*(w*.30)+tail*40,cy+h/2+46),(cx+tail*w*.30-22,cy+h/2)]; P=P[:10]+tp+P[10:]; P.append(P[0])
        if fill and u>.6: d.polygon(P,fill=fill+(int(255*(u-.6)/.4),))
        rough(d,P[:max(2,int(len(P)*min(1,u*1.3)))],5,NV,n,int(st))
        if u>.7:
            for i,s in enumerate(tx): d.text((cx,cy+(i-(len(tx)-1)/2)*62),s,font=FT(50),fill=fg+(int(255*(u-.7)/.3),),anchor='mm')
    bub(Wd(7,'send'),400,560,600,132,["Here's my website."],(255,255,255),NV,-1); bub(Wd(7,'and')+.35,640,765,700,190,['Start with the front.','That part is often free.'],(47,104,176),(255,255,255),1)
    u=float(ez((t-TM[7]['at']-.15)/.6))
    if u>0:
        w=300; g=LOGO.resize((w,w*LOGO.height//LOGO.width),1); x0,y0=390,190
        from PIL import ImageChops; box=(x0,y0,x0+g.width,y0+g.height); base=im.crop(box); im.paste(Image.blend(base,ImageChops.multiply(base,g),u),box)
    q=next((c for c in CAPS if c['from']<=t<c['to']),None)
    if q:
        import re
        for j,l in enumerate(q['lines']):
            ps=[(p[3:-1],{'o':'#c85f00','b':'#2f68b0'}[p[1]]) if p[0]=='{' else (p,'#1b2c4a') for p in re.split(r'(\{[ob]:[^}]*\})',l) if p]; f=FT(68); xx=540-sum(f.getlength(p) for p,_ in ps)/2
            for p,c in ps: d.text((xx,1548+j*82),p,font=f,fill=c,anchor='ls'); xx+=f.getlength(p)
for n in range(F0,F1,FK):
    if COVER: OUT='.'; frame(n); os.system(f'convert {n:04d}.png -quality 93 cover.jpg; rm {n:04d}.png'); break
    if not os.path.exists(f'{OUT}/{n:04d}.png') or FK>1: frame(n)
