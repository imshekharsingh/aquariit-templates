"""Do you need the bigger zoom? Told with a phone, its sensor and a glass lens on a teal desk.
python3 zoom.py still <t,..> <pct> [spp]     python3 zoom.py anim 0 N spp part parts   -> $BL_OUT/fr_play"""
import sys,os,time; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from desk import *
FPS=24; DUR=31.0; RT=[0.]; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); PD=HERE+'/zoom'; CUT=(3.10,5.55,10.65,15.05,20.05,24.70,30.10,32.70)
# the reel's own seconds -> the seconds each scene was first drawn in (the voice got quicker, every scene keeps its order)
TNEW=(0,2.05,4.15,8.60,12.20,15.60,20.85,25.50,28.00,31.00); TOLD=(0,3.10,5.55,10.65,15.05,20.05,24.70,30.10,32.70,35.0)
def old(t):
    i=min(max(sum(t>=x-1e-6 for x in TNEW)-1,0),len(TNEW)-2); return TOLD[i]+(t-TNEW[i])*(TOLD[i+1]-TOLD[i])/(TNEW[i+1]-TNEW[i])+1e-6
def pop(t,a,w_=.45): x=(t-a)/w_; return 0. if x<=0 else 1. if x>=2.2 else 1-math.exp(-4.2*x)*math.cos(6.2*x)
mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
def grab(n0): return [o for o in s.collection.objects if o not in n0]
def sway(K_,t,k=1.):
    t=RT[0]; K_.rotation_euler=(.10*k*math.sin(t*4.2),0,math.radians(-90)+.10*k*math.sin(t*2.1)); K_.location.z=3.14+.10*k*abs(math.sin(t*4.2))
def calm(im):
    "the empty desk around the stage, darker, so the sensor glows only where the picture is"
    a=np.asarray(im).astype(float); m_=((a[...,1]>a[...,0]*1.6)&(a[...,1]>a[...,2]*.85)).astype(np.uint8)*255; m_=np.asarray(Image.fromarray(m_).filter(ImageFilter.GaussianBlur(5)))[...,None]/255.; return Image.fromarray((a*(1-.52*m_)).astype(np.uint8))
KL=[ImageEnhance.Brightness(Image.open(f'{PD}/k{i:02d}.png').convert('RGB')).enhance(1.06) for i in range(12)]; STG=ImageEnhance.Brightness(Image.open(f'{PD}/stage.png').convert('RGB')).enhance(1.12); STGB=calm(ImageEnhance.Brightness(STG).enhance(1.15))
kloop=lambda t: KL[int(t*12/(2*math.pi/2.1))%12]; Z10=5.74; CX,CY=.500,.572
FLIP=lambda im: im.transpose(Image.ROTATE_180)
def crop(z,src=None):
    src=src or STG; W,H=src.size; a=min(1,(1-1/z)/(1-1/Z10)); cx,cy=.5+(CX-.5)*a,.5+(CY-.5)*a; w_,h_=W/z,H/z; x,y=min(max(0,cx*W-w_/2),W-w_),min(max(0,cy*H-h_/2),H-h_); return src.crop((int(x),int(y),int(x+w_),int(y+h_)))
def soft(im,n,t): q=np.random.default_rng(int(t*12)+1); a=im.resize((n,n*4//3),Image.BOX); return Image.fromarray(np.clip(np.asarray(a).astype(float)+q.normal(0,7,(n*4//3,n,3)),0,255).astype(np.uint8))
def smear(im,t,n=20):
    "what a 10x crop really leaves: twenty squares across, smoothed over by the phone, with a hand shaking behind it"
    W,H=im.size; dx,dy=.012*W*math.sin(t*9.1),.010*H*math.sin(t*7.3+1); im=im.transform(im.size,Image.AFFINE,(1,0,dx,0,1,dy),Image.BICUBIC); a=im.resize((n,n*4//3),Image.BOX); q=np.random.default_rng(int(t*12)+1); a=Image.fromarray(np.clip(np.asarray(a).astype(float)+q.normal(0,5,(n*4//3,n,3)),0,255).astype(np.uint8)); return Image.blend(a.resize((720,960),Image.NEAREST).filter(ImageFilter.GaussianBlur(4)),a.resize((720,960),Image.BICUBIC),.45)
def ui(ph,lit,rec=12):
    "a generic camera app in video mode"
    W,H=1080,2300; im=Image.new('RGB',(W,H),(0,0,0)); im.paste(ph.convert('RGB').resize((1080,1440),Image.BICUBIC),(0,290)); ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); F=lambda z:FN('InterDisplay-Bold',z); wt=(255,255,255,255)
    d.text((150,86),'7:42',font=F(50),fill=wt,anchor='mm'); [d.rounded_rectangle((820+i*19,100-12*i-14,832+i*19,104),3,fill=wt) for i in range(4)]; d.rounded_rectangle((915,66,985,102),11,outline=wt,width=4); d.rounded_rectangle((922,73,966,95),5,fill=wt); d.rounded_rectangle((989,77,994,91),2,fill=wt)
    d.rounded_rectangle((437,176,643,246),35,fill=(232,44,36,255)); d.text((540,211),f'00:{rec:02d}',font=F(44),fill=wt,anchor='mm'); d.polygon([(118,180),(92,218),(112,218),(102,248),(134,206),(113,206),(126,180)],fill=wt); d.ellipse((950,184,1002,236),outline=wt,width=5); d.ellipse((969,203,983,217),fill=wt)
    d.rounded_rectangle((330,1568,750,1692),62,fill=(8,10,14,120))
    for i,z in enumerate(('1x','2x','10x')):
        on=z==lit; x=404+i*136; q=54 if on else 42; d.ellipse((x-q,1630-q,x+q,1630+q),fill=(255,112,28,255) if on else (20,22,28,150)); d.text((x,1630),z,font=F(44 if on else 34),fill=wt,anchor='mm')
    for x,b,on in((250,'SLO-MO',0),(540,'VIDEO',1),(815,'PHOTO',0)): d.text((x,1800),b,font=F(38),fill=(255,150,70,255) if on else (225,225,228,255),anchor='mm')
    d.ellipse((428,1880,652,2104),outline=wt,width=11); d.rounded_rectangle((484,1936,596,2048),26,fill=(232,44,36,255)); d.ellipse((846,1922,986,2062),fill=(38,40,46,255)); d.arc((884,1960,948,2024),30,200,fill=wt,width=7); d.arc((884,1960,948,2024),220,380,fill=wt,width=7); d.rounded_rectangle((400,2246,680,2258),6,fill=wt); im.paste(ov,(0,0),ov)
    th=ph.convert('RGB').resize((132,176)).crop((0,22,132,154)); mk=Image.new('L',(132,132),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,131,131),24,fill=255); im.paste(th,(98,1926),mk); return im
def rr(cx,cy,hw,hh,r,k=14): return [(cx+sx*(hw-r)+r*math.cos(math.radians(a0+90*i/k)),cy+sy*(hh-r)+r*math.sin(math.radians(a0+90*i/k))) for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for i in range(k+1)]
def plate(name,outer,holes,z,ext,bev,m):
    q=bpy.data.curves.new(name,'CURVE'); q.dimensions='2D'; q.fill_mode='BOTH'; q.extrude=ext; q.bevel_depth=bev; q.bevel_resolution=5
    for P_ in [outer]+holes: sp=q.splines.new('POLY'); sp.points.add(len(P_)-1); sp.points.foreach_set('co',[v for x,y in P_ for v in(x,y,0,1)]); sp.use_cyclic_u=True
    q.materials.append(m); o=link(bpy.data.objects.new(name,q)); o.location.z=z; return o
def ticket(E):
    "a paper ticket for the very back row"
    n0=names(); w2,h2=2.1,1.05; nt=lambda sx:[(sx*w2-sx*.24*math.cos(math.radians(a)),.24*math.sin(math.radians(a))*sx) for a in range(-90,91,15)]; O=[(-w2,-h2),(w2,-h2)]+nt(1)+[(w2,h2),(-w2,h2)]+nt(-1)
    plate('tk',O,[],.0,.018,.012,mat('tkp',(.90,.84,.72),.7)); f=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf')
    for b,x,y,z,m in(('SCHOOL PLAY',-1.62,.52,.34,KM),('Row 28',-1.65,-.30,.92,RM)): q=bpy.data.curves.new('tx','FONT'); q.body=b; q.font=f; q.size=z; q.align_y='CENTER'; q.extrude=.002; q.materials.append(m); o=link(bpy.data.objects.new('tx',q)); o.location=(x,y,.034)
    for i in range(9): o=lathe('pf',[(0,0),(.028,0),(.028,.002),(0,.002)],seg=12,m=KM); o.location=(1.52,-.88+.22*i,.032)
    [setattr(o,'parent',E) for o in grab(n0)]
# ---- desk, phone, little stage
ui(KL[0],'1x').save(f'{HERE}/ui_zoom.png')
n0=names(); ground(-1.); K_=None
def _t(): global K_; K_=theatre(0.)
TG=grouped(_t,(3.7,9.,-.20),.80,-6); lamp((0,0,2),k=1.6); backdrop(24.); area('wallglow',(5,13,16),(3,24,10),4,1100,(1,.62,.32)); edge((-1.4,-5.2,3.6)); a0=grab(n0); PR_=None
q0=names(); P=phone2(0); P.scale=(1.05,)*3; PH_=grab(q0); st_=lib.rbox('stand',2.6,1.5,.7,.25,brushed('stand',(.75,.60,.42),.3),.12); FG=empty('ticket'); ticket(FG); [bpy.data.objects.remove(o) for o in list(FG.children)]; FG.location=(2.5,-10.4,-.94); FG.rotation_euler=(0,0,math.radians(20)); FG.scale=(1.15,)*3; SCW=[]; SCREW=lambda *a,**k_:(SCW.append(lathe(*a,**k_)),SCW[-1])[1]
for x,y in((3.4,-6.4),(2.3,-7.2)): o=SCREW('screw',[(0,0),(.16,0),(.22,.05),(.22,.16),(.17,.20),(.07,.20),(.05,.15),(0,.15)],seg=40,m=brushed('scr',(.8,.8,.8),.2)); o.location=(x,y,-1.)
DESK=grab(n0); scr=[m for m in bpy.data.objects['pscreen'].data.materials][0]; TEX=[q for q in scr.node_tree.nodes if q.type=='TEX_IMAGE'][0]
def screen(im):
    p=f'/tmp/pscr_{os.getpid()}.png'; im.save(p,compress_level=1); old=TEX.image; TEX.image=bpy.data.images.load(p); TEX.image.pack(); (old and old.users==0) and bpy.data.images.remove(old)
# ---- inside the phone's camera: the sensor
def beam(R=96,L=60):
    "the light itself: a soft warm shaft, round in the lenses, square where it lands on the sensor; the material's 'front' value lets it travel down"
    K=[(14.,2.35,2.35,0.,1.2),(7.6,2.25,2.25,0.,1.2),(5.7,1.35,1.35,0.,1.1),(4.0,1.05,1.05,0.,1.0),(.17,W0/2-.05,W0*64/48/2-.05,1.,0.)]; zs=np.linspace(14.,.17,L); V=[]; F=[]
    for z in zs:
        rx,ry,sq,cy=[np.interp(-z,[-k[0] for k in K],[k[j] for k in K]) for j in(1,2,3,4)]; n_=2+10*sq**2
        for j in range(R): a=2*math.pi*j/R; ca,sa=math.cos(a),math.sin(a); V.append((rx*abs(ca)**(2/n_)*np.sign(ca),cy+ry*abs(sa)**(2/n_)*np.sign(sa),z))
    for i in range(L-1): F+=[(i*R+j,i*R+(j+1)%R,(i+1)*R+(j+1)%R,(i+1)*R+j) for j in range(R)]
    m=bpy.data.materials.new('beam'); m.use_nodes=True; k=N(m); out=m.node_tree.nodes['Material Output']; fr=k.n('ShaderNodeValue'); fr.name='front'; z=k.n('ShaderNodeSeparateXYZ',{0:k.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]
    on=k.n('ShaderNodeMapRange',{0:k.math('SUBTRACT',z,fr.outputs[0]),1:0.,2:.9,3:0.,4:1.},interpolation_type='SMOOTHSTEP').outputs[0]; ed=k.n('ShaderNodeLayerWeight',{'Blend':.35}).outputs['Facing']; f=k.math('MULTIPLY',on,k.math('ADD',.045,k.math('MULTIPLY',k.math('POWER',ed,2.5),.34))); lp=k.n('ShaderNodeLightPath'); f=k.math('MULTIPLY',f,k.math('SUBTRACT',1.,lp.outputs['Is Shadow Ray']))
    k.l(k.n('ShaderNodeMixShader',{0:f,1:k.n('ShaderNodeBsdfTransparent').outputs[0],2:k.n('ShaderNodeEmission',{'Color':(1.,.50,.16,1),'Strength':1.5}).outputs[0]}).outputs[0],out.inputs[0]); o=mesh('beam',V,F,[m]); o.visible_shadow=False; return o
n0=names(); nx,ny=48,64; W0=6.6; c=W0/nx; tiles(STGB,nx,ny,W0,h=.12); CELL=[o for o in grab(n0) if o.name.startswith('cells')][0]; sensor_base(W0,W0*ny/nx)
def paint(o,img,nx,ny,lit=None):
    a=np.asarray(img.convert('RGB').resize((nx,ny),Image.BOX)).astype(np.float32)/255; a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); a=a if lit is None else a*lit[...,None]; b=np.ones((nx*ny,36,4),np.float32); b[:,:,:3]=a.reshape(-1,1,3); o.data.color_attributes['Col'].data.foreach_set('color',b.ravel()); o.data.update()
n_,m_=9,12; ix,iy=int(round(CX*nx-n_/2)),int(round(CY*ny-m_/2)); cx_,cy_=-(ix+n_/2-nx/2)*c,-(ny/2-iy-m_/2)*c; hx,hy=n_*c/2,m_*c/2; aa=STGB.size[0]/nx; BIG=empty('big'); q0=names(); tiles(STGB.crop((int(ix*aa),int(iy*aa),int((ix+n_)*aa),int((iy+m_)*aa))),n_,m_,4.0,parent=BIG,h=.5); BC=[o for o in grab(q0) if o.name.startswith('cells')][0]
FR=[tube('fr',[(0,0,0),(1,0,0)],r_,RM) for r_ in [.06]*8+[.045]*4]; RAY=[beam()]
def seg(o,a,b): a,b=np.array(a,float),np.array(b,float); n=len(o.data.splines[0].points); o.data.splines[0].points.foreach_set('co',np.c_[np.linspace(a,b,n),np.ones(n)].astype(np.float32).ravel()); o.data.update_tag()
H0=W0*ny/nx; RC=6.15; LY=(0,-17.5,-35.); circ=lambda cx,cy,r,n=120:[(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
GRA=mat('pback',(.030,.034,.044),.36,.35,coat=.6,coat_r=.25); POL=mat('polish',(.78,.76,.73),.14,1.); SAT=mat('satin',(.42,.42,.44),.34,1.); BLK=mat('blk',(.010,.010,.012),.42,.2); COP=mat('cop',(.95,.42,.17),.24,1.)
COAT=mat('coated',(.004,.004,.012),.03,coat=1.,coat_r=.01,film=430.,film_ior=1.9)
plate('back',rr(-20.,-46.,33.,62.,8.),[rr(0,-17.5,9.6,27.1,9.6)],-1.0,1.6,.55,GRA); plate('island',rr(0,-17.5,9.4,26.9,9.4),[circ(0,y,RC+1.0) for y in LY],.9,1.0,.32,SAT); plate('floor',rr(0,-17.5,9.4,26.9,9.4),[],-1.2,.05,0,BLK)
def ring(y,par=None): 
    o=lathe('lr',[(RC-.10,.05),(RC+.02,.42),(RC+.35,.62),(RC+.85,.62),(RC+1.05,.42),(RC+1.05,-1.),(RC-.10,-1.)],seg=192,m=POL,sharp=30); o.location=(0,y,1.95); o.parent=par; return o
def eye(y,par=None):
    out=[]
    for pr,m in(([(RC-.12,.10),(RC-.12,-1.2),(4.6,-1.7),(4.6,-1.5),(5.2,-1.2),(5.2,-.9),(5.6,-.8),(5.6,-.1),(RC-.3,.10)],BLK),([(4.6,-1.6),(3.4,-1.75),(3.4,-1.65),(4.55,-1.5)],SAT),([(3.45,-1.72),(2.6,-1.38),(1.4,-1.12),(0,-1.02)],COAT)): o=lathe('ey',pr,seg=160,m=m,sharp=35); o.location=(0,y,2.0); o.parent=par; out.append(o)
    return out
for y in LY[1:]: ring(y); eye(y); o=lathe('cg0',[(RC-.12,.22),(0,.22)],seg=128,m=None); bpy.data.objects.remove(o)
ring(0); o=lathe('fl',[(1.25,.1),(1.25,.25),(1.05,.34),(0,.40)],seg=80,m=mat('flash',(.95,.86,.62),.25,coat=1.,emit=.15,ecol=(1.,.85,.6))); o.location=(13.2,-6.,.85); o=lathe('flr',[(1.22,0),(1.22,.35),(1.50,.35),(1.60,.2),(1.60,0)],seg=80,m=POL); o.location=(13.2,-6.,.80); o=lathe('micr',[(0,.02),(.35,.02),(.42,0)],seg=40,m=BLK); o.location=(13.2,-11.,.92)
q0=names(); glasslens(1.,.6,.4,(0,0,0)); [bpy.data.objects.remove(o) for o in grab(q0)]; GL=bpy.data.materials['lensg']
def part(name,z1,build):
    q0=names(); e_=empty(name); build(e_); [setattr(o,'parent',e_) for o in grab(q0) if o is not e_ and o.parent is None]; return e_,z1
def lensel(r_,t1,t2,flange=.55):
    q=np.linspace(0,1,40); a=[(r_*u,t1*(1-u*u)) for u in q]+[(r_+flange,0),(r_+flange,-.42)]+[(r_*u,-.42-t2*(1-u*u)) for u in q[::-1]]; lathe('el',a,seg=160,m=GL,sharp=25); lathe('elr',[(r_+flange-.02,-.50),(r_+flange+.22,-.50),(r_+flange+.22,.08),(r_+flange-.02,.08),(r_+flange-.02,-.50)],seg=160,m=BLK,sharp=30)
def b_cover(e_): lathe('cg',[(0,.30),(RC-.32,.30),(RC-.18,.20),(RC-.18,0),(0,0)],seg=192,m=GL,sharp=40); lathe('cgr',[(RC-.95,-.02),(RC-.2,-.02),(RC-.2,-.06),(RC-.95,-.06),(RC-.95,-.02)],seg=192,m=BLK,sharp=30)
def b_barrel(e_):
    pr=[(5.0,1.3),(5.55,1.3),(5.7,1.15),(5.7,-1.3),(5.0,-1.3),(5.0,1.3)]; lathe('ba',pr,seg=192,m=SAT,sharp=30)
    for i in range(5): lathe('bt',[(5.69,-.9+.38*i),(5.80,-.82+.38*i),(5.80,-.74+.38*i),(5.69,-.66+.38*i)],seg=192,m=SAT,sharp=30)
def b_coil(e_):
    plate('cf',rr(0,0,5.9,5.9,1.1),[circ(0,0,4.7)],0,.62,.10,BLK)
    for a in range(4):
        ax=np.array((math.cos(a*math.pi/2),math.sin(a*math.pi/2))); tx=np.array((-ax[1],ax[0]))
        for k_ in range(7): h_=.16+.055*k_; L_=2.3+.055*k_; P_=[(u,v) for u,v in rr(0,0,L_,h_+.12,h_+.1,6)]; t_=tube('co',[(*(ax*6.08+tx*u),v) for u,v in P_],.035,COP,seg=8,cyc=True)
        o=lathe('sc',[(0,.0),(.34,0),(.34,.12),(.2,.16),(.2,.06),(0,.06)],seg=40,m=POL); q_=(ax+tx)*4.75; o.location=(q_[0],q_[1],.72)
def b_filter(e_): plate('fi',rr(0,0,4.35,5.35,.35),[],0,.07,.02,bpy.data.materials.get('irf') or mat('irf',(.10,.42,.62),.02,.0,trans=1.,ior=1.2,coat=1.,film=520.,film_ior=1.8)); plate('fr_',rr(0,0,4.75,5.75,.6),[rr(0,0,4.15,5.15,.3)],0,.14,.04,BLK)
PARTS=[part('cover',1.95,b_cover),part('l1',1.25,lambda e_:lensel(3.1,1.25,.45)),part('l2',.95,lambda e_:lensel(3.5,.85,.70)),part('l3',.65,lambda e_:lensel(4.0,.70,1.0)),part('barrel',.55,b_barrel),part('coil',.45,b_coil),part('filter',.30,b_filter)]
TAGT=(.12,1.32,2.42); COVER=2.25; COINT=(.35,1.25)
LENS=[(glasslens(r_,.62,.42,(0,0,0)),z_) for z_,r_ in((4.0,1.55),(5.7,1.95),(7.6,2.45))]; sw=nbump(mat('sweep',(.016,.205,.205),.45,coat=.2,coat_r=.35),60,.08,.006); th_=np.linspace(0,math.pi/2,24); pf=[(-120.,-5.2)]+[(30+34*math.sin(q),-5.2+34*(1-math.cos(q))) for q in th_]+[(64.,150.)]; mesh('swp',[(x,y,z) for y,z in pf for x in(-170,170)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[sw]); lamp((0,0,1),(.62,.40,-.70),3.6,1.5); o=area('strip',(-26,10,20),(0,-6,0),3,5200,(1,.94,.86),30); cells(.45); SENSOR=grab(n0)
# ---- the box
n0=names(); FB,FM=[bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf') for x in(1,2)]; ground(-5.35); backdrop(22.)
rb('box',(0,0,-.9),(3.1,.80,4.45),nbump(mat('bxm',(.86,.82,.74),.6,coat=.1),50,.10,.006),.12); rb('lidl',(0,0,-3.62),(3.115,.815,.012),mat('gap',(.25,.22,.18),.8),.01)
def txt(b,x,y,z,sz,m,f): q=bpy.data.curves.new('tx','FONT'); q.body=b; q.font=f; q.size=sz; q.align_y='CENTER'; q.extrude=.010; q.bevel_depth=.004; q.materials.append(m); o=link(bpy.data.objects.new('tx',q)); o.location=(x,y,z); o.rotation_euler=(math.pi/2,0,0); return o
txt('100x',-2.55,-.808,1.95,2.3,KM,FB); txt('zoom',-2.50,-.808,.30,1.25,KM,FB); T5=txt('5x optical',-2.48,-.808,-4.35,.66,KM,FM); T5b=txt('5x optical',-2.48,-.809,-4.35,.66,RM,FB)
for x,z in((2.05,-.55),(2.05,-1.65),(2.05,-2.75)): o=lathe('cl',[(0,.06),(.32,.06),(.38,.12),(.46,.12),(.50,.06),(.50,0)],seg=64,m=bpy.data.materials['ringm'],sharp=40); o.location=(x,-.80,z); o.rotation_euler=(math.pi/2,0,0); o=lathe('cg',[(0,.13),(.2,.115),(.33,.06)],seg=64,m=mat('cgl',(.01,.03,.10),.03,coat=1.)); o.location=(x,-.80,z); o.rotation_euler=(math.pi/2,0,0)
UL=lib.rbox('ul',1,.11,.06,.05,RM,.012,4); UL.rotation_euler=(math.pi/2,0,0)
BL_=glasslens(1.35,.60,.42,(3.9,-2.6,-3.73)); BL_.rotation_euler=(math.radians(74),0,math.radians(-30)); rb('box2',(-6.4,3.4,-1.9),(2.4,.8,3.4),mat('b2',TAN,.55,coat=.15),.14); rb('box3',(6.8,4.2,-2.4),(2.3,.8,2.9),mat('b3',(.02,.035,.10),.5,coat=.2),.14)
lamp((0,0,-1),(.62,.66,-.62),3.2,1.2); area('wg2',(3,12,12),(2,22,5),4,900,(1,.62,.32)); SHOP=grab(n0)
# ---- the back of our own phone: three lenses, the bottom one is the zoom lens
def backside(P_,k=1.):
    "lens side for a phone whose screen faces +z; everything hangs off P_"
    E=empty('bk'); E.parent=P_; E.rotation_euler=(0,math.pi,0); GL_=mat('bglass',(.022,.040,.070),.42,.0,coat=.45,coat_r=.28); ISL=mat('bisl',(.018,.026,.036),.12,.2,coat=1.,coat_r=.04); L=[]; q0=names()
    plate('bk1',rr(0,0,PW/2+.02,PH/2+.02,.60),[],.345,.012,.035,GL_); plate('bk2',rr(.92,2.35,.86,1.78,.50),[],.42,.05,.045,ISL)
    for i,y in enumerate((3.48,2.35,1.22)):
        o=lathe('bl',[(.33,.02),(.35,.16),(.40,.20),(.475,.20),(.50,.16),(.50,0),(.33,0)],seg=128,m=POL,sharp=30); o.location=(.92,y,.48); o=lathe('bg',[(.36,.0),(.36,.02),(.20,.075),(0,.09)],seg=96,m=COAT); o.location=(.92,y,.52); o=lathe('bi',[(.35,.012),(.15,.012),(.15,.0),(.35,.0)],seg=96,m=BLK); o.location=(.92,y,.515)
        L.append((.92,y,.48))
    o=lathe('bf',[(0,.03),(.15,.025),(.17,0)],seg=64,m=bpy.data.materials['flash']); o.location=(-.35,3.48,.385); o=lathe('bm',[(0,.004),(.05,.004),(.055,0)],seg=32,m=BLK); o.location=(-.35,3.05,.385)
    H=lathe('halo',[(.56,.0),(.56,.06),(.64,.06),(.64,0)],seg=128,m=RM,sharp=40); H.location=(.92,1.22,.47)
    for o in grab(q0): o.parent=E
    return E,L,H
def plabel(b,sz,m,par,x,y,z,al='LEFT',f=None):
    q=bpy.data.curves.new('tx','FONT'); q.body=b; q.font=f or FB; q.size=sz; q.align_x=al; q.align_y='CENTER'; q.extrude=.004; q.offset=.004 if sz<.6 else 0; q.materials.append(m); o=link(bpy.data.objects.new('tx',q)); o.parent=par; o.location=(x,y,z); return o
# three printed tags on the desk beside the lens side of the phone
n0=names(); ground(-.35); PB=phone2(0); BK,_L,HALO=backside(PB); PB.rotation_euler=(0,math.pi,math.radians(-3)); PB.location=(-2.30,0,.02); PB_ALL=None
PAPER=nbump(mat('tagp',(.88,.84,.76),.62),70,.12,.004); TAGS=[]
for i,(nm,x_) in enumerate((('Galaxy S26 Ultra','5x'),('iPhone 18 Pro','4x'),('Pixel 11 Pro','5x'))):
    E=empty('tag'); w2,h2=2.02,1.16; plate('tg',[(-w2+.42,-h2),(w2-.12,-h2),(w2,-h2+.12),(w2,h2-.12),(w2-.12,h2),(-w2+.42,h2),(-w2,h2-.42),(-w2,-h2+.42)],[circ(-w2+.30,0,.10)],.0,.030,.012,PAPER).parent=E
    o=lathe('ey_',[(.10,.02),(.12,.05),(.17,.05),(.19,.0),(.10,0)],seg=64,m=mat('brs',(.92,.62,.24),.22,1.)); o.parent=E; o.location=(-w2+.30,0,.038)
    plabel(nm,.60,KM,E,-1.36,.72,.043); plabel(x_,1.12,RM,E,-1.40,-.10,.043); plabel('zoom lens',.46,KM,E,-1.36,-.84,.043); TAGS.append(E)
lamp((0,0,0),(.55,.45,-.70),4.0,1.15); area('tgl',(9,9,10),(1,0,0),6,300,(1.,.9,.78)); TAGSET=grab(n0)
# the test: the same phone stands on a brass turntable, a rubber cap goes over the main lens
n0=names(); BK2,LP_,H2B=backside(P); H2B.hide_render=True; TT=lathe('turn',[(0,.22),(2.3,.22),(2.42,.16),(2.46,.06),(2.42,0),(0,0)],seg=200,m=mat('ttm',(.82,.62,.36),.27,1.),sharp=40); TT.location=(0,-5.2,-1.)
SLOT=lib.rbox('slot',2.5,.95,.17,.08,BLK,.04); SLOT.location=(0,-5.2,-.80)
CAPR=lathe('capr',[(0,.92),(.30,.90),(.44,.80),(.50,.62),(.52,.10),(.60,.04),(.60,-.02),(.53,-.02),(.44,.02),(.42,.55),(0,.62)],seg=128,m=nbump(mat('capm',(1.,.17,.012),.55,sheen=.3),50,.15,.004),sharp=50); CAPR.parent=BK2
for i in range(4): o=lathe('capg',[(.505,.14+.11*i),(.53,.165+.11*i),(.505,.19+.11*i)],seg=96,m=bpy.data.materials['capm'],sharp=60); o.parent=CAPR
TEST=grab(n0); BKALL=[o for o in TEST if o not in(TT,SLOT)]
# the piggy bank
n0=names(); GLZ=mat('glaze',(1.,.20,.015),.16,coat=1.,coat_r=.05,sss=.08)
def pigf(p):
    b=ell((0,0,0),(1.55,1.18,1.12))(p); h=ell((-1.18,0,.22),(.74,.76,.72))(p); d=_smin(b,h,.55); d=_smin(d,cap((-1.7,0,.10),(-2.06,0,.06),.34,.33)(p),.16); q=p.copy(); q[:,1]=np.abs(q[:,1])
    d=_smin(d,cap((-.80,.52,-.85),(-.84,.56,-1.42),.30,.27)(q),.22); d=_smin(d,cap((.80,.52,-.85),(.84,.56,-1.42),.30,.27)(q),.22)
    ear=np.maximum(ell((-1.02,.46,.98),(.20,.30,.36),rot('x',-24)@rot('y',-22))(q),-ell((-1.20,.47,1.00),(.13,.20,.25),rot('x',-24)@rot('y',-22))(q)); d=_smin(d,ear,.12)
    d=-_smin(-d,ell((-2.44,.13,.06),(.14,.055,.09))(q),.04); return np.maximum(d,-rbox((.10,0,1.2),(.46,.075,.40),.05)(p))
from sdf import _smin
PIG=empty('pig'); o=sculpt('pigb',pigf,(-2.6,-1.4,-1.8),(1.8,1.4,1.6),.028,GLZ,PIG)
for q in(-1,1): o=lathe('pe',[(0,.05),(.05,.045),(.085,.02),(.095,-.03),(0,-.03)],seg=48,m=mat('peye',(.01,.01,.012),.1,coat=1.)); o.parent=PIG; o.location=(-1.66,q*.42,.52); o.rotation_euler=(0,math.radians(-62),math.radians(-q*36))
o=tube('ptail',[(1.50+.16*u,.16*math.sin(u*9)*min(1,u*3),.22+.16*math.cos(u*9)*min(1,u*3)+.10*u) for u in np.linspace(0,1.3,60)],.055,GLZ); o.parent=PIG
GOLDC=mat('coinm',(1.,.66,.18),.38,.85,emit=.06,ecol=(1.,.6,.15)); COINS=[]
for i in range(4):
    E=empty('coin'); o=lathe('cn',[(0,.028),(.27,.028),(.285,.045),(.33,.045),(.345,.03),(.345,-.03),(.33,-.045),(.285,-.045),(.27,-.028),(0,-.028)],seg=128,m=GOLDC,sharp=40); o.parent=E; o=plabel('1',.40,GOLDC,E,0,0,.026,'CENTER'); COINS.append(E)
PIGSET=grab(n0)
def coin(o,t):
    "drops in through the slot, edge first, with a tiny catch on the way"
    z=2.75-13*t*t if t<.30 else 1.58-(t-.30)*5.5
    return z
def explode(tl):
    "glass, lenses, barrel, coil and filter rise out one after another, hang in order, then clear the way"
    for i,(p_,z0) in enumerate(PARTS):
        u=e(tl,.18+.035*i,1.05+.035*i); v=e(tl,1.30+.03*i,2.1+.03*i); z=z0+u*(24.-3.15*i)+v*v*(46-2*i); p_.location=(-v*v*9,v*v*16,z); p_.rotation_euler=(.0,0,.5*(1-u)); k_=(1,1,.98,.94,.90,.75,.80)[i]; p_.scale=(k_,)*3; [setattr(o,'hide_render',v>.99) for o in p_.children]
def use(k):
    for L in(DESK,SENSOR,SHOP,TAGSET,TEST,PIGSET):
        for o in L: o.hide_render=True
    for o in {'desk':DESK,'sens':SENSOR,'shop':SHOP,'tags':TAGSET,'test':DESK+TEST,'pig':DESK+PIGSET}[k]: o.hide_render=False
def nostage(): [setattr(o,'hide_render',True) for o in TG.children_recursive]
def setphone(loc,rx,rz,sy=0.): P.location=loc; P.rotation_euler=(math.radians(rx),math.radians(sy),math.radians(rz)); st_.location=(loc[0]+.15,loc[1]+.9,-1.); st_.rotation_euler=(0,0,math.radians(rz))
def frame(t):
    RT[0]=t; t=old(t)
    if t<CUT[0]:
        use('desk'); sway(K_,t); z=1+(Z10-1)*(.17*e(t,.10,.34)+.83*e(t,.48,1.0)); im=soft(crop(z),int(26+190*max(0,1-(z-1)/3.2)),t) if t<.80 else smear(crop(z) if t<1.0 else kloop(t),t,int(round(26-6*e(t,.80,1.10)))); screen(ui(im,'1x' if t<.16 else '2x' if t<.52 else '10x',9+int(t)))
        setphone((-1.35,-5.2,3.62),77,13); k=e(t,-.6,3.6); shoot(mix((.6,-20.6,5.9),(.1,-19.4,5.5),k),mix((-.72,0,3.98),(-.80,0,4.05),k),43,(-1.5,-5.6,3.8),.11)
    elif t<CUT[1]:      # the phone cuts a small piece out of the picture, then blows it up
        use('desk'); sway(K_,t); tl=t-CUT[0]; im=STG.copy(); W,H=im.size; k=e(tl,.25,.95); d2=e(tl,1.45,1.95); z=Z10; w_,h_=W/z,H/z; bx=np.array((0,0,W,H))*(1-k)+np.array((CX*W-w_/2,CY*H-h_/2,CX*W+w_/2,CY*H+h_/2))*k; dim=ImageEnhance.Brightness(im).enhance(1-.6*k); dim.paste(im.crop(tuple(int(v) for v in bx)),(int(bx[0]),int(bx[1]))); ImageDraw.Draw(dim).rounded_rectangle(tuple(bx),6,outline=(255,112,28),width=10)
        if d2>0: g=bx*(1-d2)+np.array((0,0,W,H))*d2; c2=smear(crop(z),t).resize((int(g[2]-g[0]),int(g[3]-g[1])),Image.BICUBIC); dim.paste(c2,(int(g[0]),int(g[1]))); ImageDraw.Draw(dim).rounded_rectangle(tuple(g),6,outline=(255,112,28),width=int(10*(1-d2))+1)
        screen(ui(dim,'10x',12)); setphone((-1.5,-5.2,3.62),77,13); k=e(tl,-.3,2.8); shoot(mix((-4.6,-19.4,5.9),(-4.1,-18.9,5.7),k),mix((-1.20,-5.4,4.52),(-1.23,-5.4,4.56),k),43,(-1.5,-5.6,4.1),.088,-3)
    elif t<CUT[2]:      # the lens throws the picture upside down; the child is a few squares; they lift out, turn the right way up and get stretched
        use('sens'); CELL.rotation_euler=(0,0,0); CELL.location.z=0; tl=t-CUT[1]; yy,xx=np.mgrid[0:ny,0:nx]; r_=np.hypot((xx-nx/2)/nx,(yy-ny/2)/ny*1.33); lit=.05+.95*np.clip((e(tl,.25,1.3)*1.5-r_)/.25,0,1); g=e(tl,1.9,2.5); in_=((xx>=ix)&(xx<ix+n_)&(yy>=iy)&(yy<iy+m_))[::-1,::-1]; pop1=e(tl,2.25,2.95); up=e(tl,3.2,4.45); fr=e(tl,1.6,2.1)
        paint(CELL,FLIP(STGB),nx,ny,lit*np.where(in_,1.-.93*pop1,1.-.55*g))
        explode(tl)
        S0=c*n_/4.0; sc=S0+(1-S0)*up; tlt=math.radians(30)*up; turn=math.pi*(1-e(tl,3.2,4.25)); BIG.location=(cx_*(1-up)+.25*up,cy_*(1-up)+1.9*up,.13-.5*S0*.5+.62*pop1+4.0*up); BIG.rotation_euler=(tlt,0,turn); BIG.scale=(sc,)*3; BC.hide_render=pop1<=.001
        R_=np.array(Matrix.Rotation(tlt,3,'X')@Matrix.Rotation(turn,3,'Z')); pad=1+.8*(1-fr); base=[np.array((cx_+sx*hx*pad,cy_+sy*hy*pad,.19)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; top=[R_@(np.array((sx*2.0,sy*2.667,.1))*sc)+np.array(BIG.location) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
        for i in range(4): seg(FR[i],base[i],base[(i+1)%4]); seg(FR[4+i],top[i],top[(i+1)%4]); FR[i].hide_render=tl<1.6; FR[4+i].hide_render=up<=.02; FR[8+i].hide_render=True
        for h_,_ in LENS: [setattr(o,'hide_render',True) for o in h_.children]
        for o in RAY: o.hide_render=True
        a0=e(tl,-.2,1.3); a=e(tl,1.15,2.5); b=e(tl,3.1,4.6); p=mix(mix(mix((-24,-46,34),(-27,-50,27),a0),(-1.6,-8.6,9.8),a),(-3.8,-17.0,14.0),b)+np.array((.10,.45,-.35))*max(0,tl-1.2)*(1-b); q=mix(mix(mix((.5,-8.,1),(0,-1.5,10.5),a0),(.05,cy_*.6-.3,.1),a),(.1,.15,1.5),b); shoot(p,q,46,mix(mix((0,0,2),(0,0,.2),a),(.2,.9,2.9),b),.10+.02*(1-a),-6)
    elif t<CUT[3]:
        use('sens'); tl=t-CUT[2]; [setattr(o,'hide_render',True) for o in FR+[BC]+[q for p_,_ in PARTS for q in p_.children]]; z=1+(Z10-1)*e(tl,1.75,2.95); tn=e(tl,3.0,4.0); paint(CELL,FLIP(crop(z,STGB) if z<Z10-.05 else KL[0]),nx,ny); CELL.rotation_euler=(0,0,math.pi*tn); CELL.location.z=.55*math.sin(math.pi*tn)+.02*tn
        for i,(h_,z_) in enumerate(LENS): k=pop(tl,.10+.18*i,.5); d_=(-1)**i; h_.location=(d_*11*(1-k),1.2,z_); h_.rotation_euler=(0,d_*.35*(1-k),0); [setattr(o,'hide_render',tl<.10+.18*i) for o in h_.children]
        g=e(tl,.95,1.95); RAY[0].hide_render=g<=.01; bpy.data.materials['beam'].node_tree.nodes['front'].outputs[0].default_value=14.5-15.5*g
        b=e(tl,-.2,4.); shoot(mix((-5.6,-18.2,13.6),(-3.8,-17.2,13.4),b),mix((.15,.3,1.75),(.1,.2,1.45),b),46,(0,.4,1.4),.12,-4)
    elif t<CUT[4]:
        use('shop'); tl=t-CUT[3]; k=e(tl,1.95,2.95); C0,T0=np.array((-3.3+.35*tl,-17.8,.4)),np.array((.30,0,-2.35)); C1,T1=np.array((-2.6,-9.4,-3.5)),np.array((-.85,-.7,-4.0)); C_=C0*(1-k)+C1*k; T_=T0*(1-k)+T1*k; shoot(C_,T_,46,mix((0,-.8,-.5),(-1.2,-.8,-4.35),k),.10-.03*k)
        on=tl>3.55; T5.hide_render=on; T5b.hide_render=not on; u=e(tl,3.5,3.9); UL.hide_render=u<=.01; UL.scale=(max(.01,2.05*u),1,1); UL.location=(-2.48+1.03*u,-.84,-4.86)
    elif t<CUT[5]:      # three phones that have one
        use('tags'); tl=t-CUT[4]; k=e(tl,-.3,4.6); shoot(mix((-.35,-6.6,20.2),(.10,-5.6,19.4),k),mix((.12,-.85,0),(.14,-.80,0),k),44,(1.2,-.4,0),.14,0)
        for i,E in enumerate(TAGS):
            u=tl-TAGT[i]; q=e(u,0,.42); x,y,a=((2.18,2.72,-2.),(2.26,-.02,1.5),(2.16,-2.76,-1.))[i]; E.location=(x+3.2*(1-q),y-.5*(1-q),-.30+3.6*(1-q)**2+.05*math.sin(math.pi*min(1,max(0,(u-.42)/.16)))); E.rotation_euler=(math.radians(-34*(1-q)),math.radians(30*(1-q)),math.radians(a-16*(1-q))); [setattr(o,'hide_render',u<0) for o in E.children]
        h=pop(tl,.12,.4); HALO.scale=(h*1.,h*1.,1); HALO.hide_render=h<.02
    elif t<CUT[6]:      # zoom in, cover the main lens, look at the screen
        use('test'); H2B.hide_render=True; st_.hide_render=True; [setattr(o,'hide_render',True) for o in FG.children+tuple(SCW)] if isinstance(FG.children,tuple) else None; sway(K_,t); tl=t-CUT[5]; nostage()
        z=1+(Z10-1)*e(tl,.30,1.05); dark=tl>COVER+.12; im=soft(crop(z),int(26+190*max(0,1-(z-1)/3.2)),t) if tl<.85 else smear(crop(z),t,int(round(26-6*e(tl,.85,1.1)))); im=Image.new('RGB',(720,960),(9,8,9)) if dark else im; screen(ui(im,'1x' if tl<.36 else '10x',3+int(tl)))
        P.location=(0,-5.2,3.88); P.rotation_euler=(math.radians(90),0,math.radians(12-(180-26)*e(tl,1.0,1.85)-(180+26)*e(tl,COVER+.32,COVER+1.20))); TT.rotation_euler=(0,0,P.rotation_euler[2]); SLOT.rotation_euler=(0,0,P.rotation_euler[2])
        u=e(tl,COVER-.62,COVER); x,y,zz=LP_[0]; CAPR.location=(x+1.5*(1-u),y+.5*(1-u),zz+.10+3.4*(1-u)**1.5-.05*math.sin(math.pi*min(1,max(0,(tl-COVER)/.18)))); [setattr(o,'hide_render',tl<COVER-.62) for o in [CAPR]+list(CAPR.children)]
        b=e(tl,.95,1.95)*(1-e(tl,COVER+.27,COVER+1.2)); shoot(mix((-.9,-22.2,6.6),(.8,-18.8,7.6),b),mix((0,-5.2,4.25),(.05,-5.2,5.75),b),43,(0,-5.6,4.),.075)
    elif t<CUT[7]:      # close up is what every phone does well: keep the money
        use('pig'); [setattr(o,'visible_glossy',False) for o in PIGSET]; sway(K_,t); tl=t-CUT[6]; [setattr(o,'hide_render',True) for o in list(FG.children)+SCW]; nostage(); screen(ui(kloop(t),'1x',3+int(tl))); setphone((-1.75,-2.6,3.62),77,10); PIG.location=(2.05,-9.9,.56); PIG.scale=(.90,)*3; PIG.rotation_euler=(0,0,math.radians(38)); hit=sum(.035*math.exp(-(tl-c)*9)*math.sin((tl-c)*40) for c in(c_+.38 for c_ in COINT) if tl>c); PIG.location.z+=hit
        for i,E in enumerate(COINS):
            if i<len(COINT): z=coin(E,max(0,tl-COINT[i])); v=Matrix.Rotation(math.radians(38),3,'Z')@Vector((.09,0,z)); E.location=(PIG.location.x+v.x,PIG.location.y+v.y,PIG.location.z+z); E.rotation_euler=(math.pi/2,0,math.radians(38)); E.scale=(.9,)*3; [setattr(o,'hide_render',z<.55) for o in E.children]
            else: [setattr(o,'hide_render',True) for o in E.children]
        k=e(tl,-.2,2.8); shoot(mix((.7,-24.4,7.4),(.45,-23.2,7.0),k),mix((-.06,-4,3.05),(-.04,-4,3.05),k),43,(.6,-7.2,2.4),.20)
    else:               # front row: the same phone at 1x, close to the stage
        use('desk'); sway(K_,t,1.5); tl=t-CUT[7]; screen(ui(kloop(t*1.5),'1x',3+int(tl))); setphone((-1.35,-5.2,3.62),77,13); [setattr(o,'hide_render',True) for o in FG.children]; TG.location=(3.1,1.6,-.2); shoot((.8,-24.2+.4*tl,6.3),(-.48,0,4.45),43,(-1.5,-5.6,3.8),.11)
    if t<CUT[4]: TG.location=(3.7,9.,-.20)
    if t<CUT[1] or t>=CUT[4]:
        for o in SCW: o.hide_render=True
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_play'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    if os.environ.get('BL_HALF') and a[1]!='still': jobs=[(x,p) for i,(x,p) in enumerate(jobs) if not(100<=round(x*FPS)<375 and i%2)]      # quick look: every other frame of the scenes already passed
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
