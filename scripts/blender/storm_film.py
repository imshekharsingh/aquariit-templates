import sys,glob,os,subprocess; sys.path.insert(0,'/home/user/aquariit-templates/scripts/blender'); from storm_post import *
O='/mnt/project-files/turns-out-rethink/storm/'; Q='/tmp/st/film'; os.makedirs(Q,exist_ok=True); [os.remove(f) for f in glob.glob(Q+'/*')]
W1=[("Where's",540,250,104),("the dog?",540,358,104)]; W2=[("A building,",540,250,92),("or a closed car.",540,350,92)]
def words(m,t): return FIRST if m=='look' and t<3.3 else W1 if m=='car' and t>1.95 else W2 if m=='leap' and t>3.75 else None
def white(m,t):
    for n,a in(('tree',1.0),('shel',.95)):
        if m==n and t>=a: return .55*max(0,1-(t-a)/.12)
    return 0
def row(im,m,t):
    "the three choices stay on top; what failed is struck out"
    if not(m in('tree','shel') or(m=='car' and t<1.85)): return im
    k=im.width/1080; g=1.0 if m=='tree' else .95; X=[(330,'1'),(540,'2'),(750,'3')]; im=write(im,[(c,x,270,104) for x,c in X],k); big=im.resize((im.width*3,im.height*3),3); d=ImageDraw.Draw(big); K=3*k
    def cross(x,u):
        if u<=0: return
        u=min(1,u/.16); a=(x-62,322); b=(x+62,218); d.line([(a[0]*K,a[1]*K),((a[0]+(b[0]-a[0])*u)*K,(a[1]+(b[1]-a[1])*u)*K)],fill=(255,70,60),width=round(15*K))
    cross(330,(t-1.25) if m=='tree' else 1); cross(540,(t-1.15) if m=='shel' else 1 if m=='car' else 0)
    if m=='car' and t>1.4:
        u=min(1,(t-1.4)/.2); r=78; d.arc([(750-r)*K,(270-r)*K,(750+r)*K,(270+r)*K],-90,-90+360*u,fill=(120,235,150),width=round(13*K))
    return big.resize(im.size,1)
def go(a):
    i,m,n=a; t=n/24; dry=1. if m=='car' else (min(1,max(0,(t-3.35)/.45)) if m=='leap' else 0); wet=(.55 if m=='leap' else .3 if m=='shel' else 1)*(1-dry); im=finish(Image.open(f'/tmp/st/a/{m}{n:04d}.png'),t,words(m,t),wet,1.25 if m!='look' else 1.); w=white(m,t)
    if w: im=Image.blend(im,Image.new('RGB',im.size,(250,250,255)),min(1,w*1.25))
    im=row(im,m,t); im=im.crop((0,0,im.width//2*2,im.height//2*2)); im.save(f'{Q}/{i:04d}.png'); return i,m,n
L=[]
for m,t0,t1,v in(('look',0,3.15,1.2),('tree',0,2.45,1),('shel',0,1.8,1),('car',0,3.1,1),('leap',.45,5.3,1)):
    T=t0
    while T<t1: 
        n=round(T*12)*2
        if os.path.exists(f'/tmp/st/a/{m}{n:04d}.png'): L.append((len(L),m,n))
        T+=v/12
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: p.map(go,L)
    print(len(L),len(L)/12,'s'); subprocess.run(['ffmpeg','-v','error','-y','-framerate','12','-i',Q+'/%04d.png','-pix_fmt','yuv420p','-crf','18',O+'5-whole-film-small.mp4'])
    q=[Image.open(f'{Q}/{i:04d}.png') for i in range(0,len(L),6)]; w,h=180,320; c=10; s=Image.new('RGB',(c*w,-(-len(q)//c)*h))
    for i,im in enumerate(q): s.paste(im.resize((w,h),3),(i%c*w,i//c*h))
    s.save(O+'5-whole-film-every-half-second.jpg',quality=90)
