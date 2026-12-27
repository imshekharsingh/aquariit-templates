"""Dark photos? You may not need a new phone. A birthday cake at night, lit by its own candles.
python3 nit.py photo <pct> <spp> | still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
FPS=24; DUR=29.0; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
n0=names()
m_=nbump(mat('swd',TEAL,.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-70.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,80.)]; SW=mesh('sw_',[(x,y,z) for y,z in pf for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m_])
lamp((0,-3,1),k=.90); area('wallglow',(6,11,10),(3,26,9),5,420,(1,.62,.32))
def show(E,on): [setattr(o,'hide_render',not on) for o in E.children_recursive]
def group(name):
    "everything made between group(name) and .done() hangs on one empty"
    E=empty(name); q=names()
    def done(): [setattr(o,'parent',E) for o in names()-q-{E} if o.parent is None]; return E
    return done
def far(tgt,az,el,wide,foc=None,fs=.9,dist=55.):
    "a long lens from far away: near and far things keep their size; wide = how much of the desk fits across"
    a_,b_=math.radians(az),math.radians(el); T_=np.array(tgt,float); shoot(T_+dist*np.array((math.sin(a_)*math.cos(b_),-math.cos(a_)*math.cos(b_),math.sin(b_))),T_,20.25*dist/wide,foc or tuple(tgt),fs)
def hop(t,a,b,n,h=.22): u=min(max((t-a)/(b-a),0),1)*n; i=min(int(u),n-1); v=u-i; w=v*v*(3-2*v); return (i+w)/n, h*4*v*(1-v)
INK=mat('ink',(.03,.04,.05),.6); CRM=sm('crm',(.90,.84,.72),.42,.25); FT_=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); GAP=mat('gap',(.004,.004,.005),.9); BLK=mat('blk',(.012,.013,.016),.10,coat=1.,coat_r=.03)
def fine(m,lo,hi,sc=3.):
    "a blasted metal or moulded surface: a grain too small to count and a shine that is not the same everywhere"
    k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; k.l(k.ramp(k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':sc,'Detail':5.}).outputs[0],[(.3,(lo,)*3),(.7,(hi,)*3)]),k.b.inputs['Roughness']); return nbump(m,260,.08,.0012)
def word(t,size,m,loc,rx=0,al='CENTER',ex=.0015):
    q=bpy.data.curves.new('wd','FONT'); q.body=t; q.font=FT_; q.size=size; q.align_x=al; q.align_y='CENTER'; q.extrude=ex; q.materials.append(m); o=link(bpy.data.objects.new('wd',q)); o.location=loc; o.rotation_euler=(rx,0,0); return o
def put(o,x,y,z,p=None):
    o.location=(x,y,z)
    if p: o.parent=p
    return o
def glow(n,c,st): m=emis(n,c,st); return m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
SHOTS=(0,3.3,8.3,11.2,16.7,20.6,24.1,29.0)
SLT=mat('slt',(.035,.05,.06),.42,coat=.3); ORG=mat('org',(1.,.17,.012),.42,coat=.3,emit=.12,ecol=(1.,.17,.012)); GLD=mat('gld',(.95,.62,.22),.25,1.); SK=mat('sk',(.88,.84,.76),.6); WL=nbump(mat('wl',(.74,.66,.53),.85),40,.10,.006)
def grain(name,a,b,sc=(1.2,9.,9.)):
    "wood: long soft streaks, two close tones"
    m=mat(name,a,.45,coat=.22,coat_r=.3); k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping',{'Vector':co}); mp.inputs['Scale'].default_value=sc; t=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':1.6,'Detail':6.}).outputs[0]
    k.l(k.ramp(t,[(.30,a),(.72,b)]),k.b.inputs['Base Color']); return m
FLR=[grain(f'flr{i}',tuple(c*q for c in (.36,.20,.10)),tuple(c*q for c in (.52,.32,.17)),(9.,.9,9.)) for i,q in enumerate((.88,1.,1.12))]
def bx(w_,d,h,r,m,loc,b=.02): o=lib.rbox('b',w_,d,h,r,m,b); o.location=loc; return o
def soft_(c,h,r,p,m,res=.045): c=np.array(c,float); q=np.array(h,float)+.2; return sculpt('so',cushion(c,h,r,p),tuple(c-q),tuple(c+q),res,m,None)
FB=woven('cl',(.10,.32,.34),(.04,.15,.17)); PL=woven('pl',(.95,.24,.05),(.55,.10,.02)); RG=woven('rgm',(.80,.72,.58),(.56,.47,.35),7.); LIN=woven('lin',(.86,.80,.70),(.66,.58,.47),10.)
# ---- night: every lamp off, a little blue from a window, the rest is candlelight
for o in list(s.objects):
    if o.type=='LIGHT': bpy.data.objects.remove(o)
SW.hide_render=True; w.inputs[0].default_value=(.10,.22,.42,1); w.inputs[1].default_value=.035
WOOD=grain('wood',(.105,.050,.024),(.20,.10,.05),(.35,6.,6.)); T_=bx(60,24,.6,.2,WOOD,(0,4,-.6),.06)
mesh('bd2',[(-60,15,-9),(60,15,-9),(60,15,50),(-60,15,50)],[(0,1,2,3)],[mat('wallm',(.012,.10,.115),.85)])
area('moon',(-13,3,11),(0,2,1),5,420,(.36,.58,1.),9); s.objects['moon'].data.energy=900
area('fill',(-3,-9,5),(1,3,1),6,480,(1.,.56,.26))      # the candles' own light coming back off the room
s.objects['fill'].visible_glossy=False
# fairy lights far behind, only ever seen as soft discs
g=np.random.default_rng(5); BK=[]; FLS=[]
for i in range(15):
    m,st=glow(f'fb{i}',(1.,.42,.10),16.*g.uniform(.6,1.3)); x=-9+i*1.35; z=9.2-1.5*math.sin((i%7)/7*math.pi)+g.uniform(-.15,.15); lathe('fl',[(0,-.09),(.07,-.05),(.09,0),(.07,.05),(0,.09)],m=m,seg=12).location=(x,14,z); FLS.append((s.collection.objects[-1],z)); BK.append(st); s.collection.objects[-1].visible_diffuse=False
FRO=nbump(mat('fro',(.90,.80,.66),.48,sss=.25,coat=.12,coat_r=.35),9,.10,.02); CHO=mat('cho',(.045,.014,.006),.20,coat=.7,coat_r=.10,sss=.05); PLA=mat('pla',(.10,.30,.31),.22,coat=.8,coat_r=.06); CR,CH=1.95,1.75
def cake():
    d=group('cake'); lathe('pl',[(0,.0),(1.3,.0),(1.4,.06),(2.5,.20),(2.62,.27),(2.58,.31),(2.4,.27),(0,.12)],m=PLA,seg=160)
    lathe('ck',[(0,.12),(CR-.03,.12),(CR,.20)]+[(CR+.012*math.sin(q*2.2),.2+q*.1) for q in range(1,14)]+[(CR-.03,CH-.12),(CR-.12,CH-.03),(CR-.25,CH),(0,CH)],m=FRO,seg=160,sharp=60)
    # chocolate poured on top, with drips of their own length
    n=360; a=np.linspace(0,2*math.pi,n,endpoint=False); r=np.random.default_rng(3); L_=np.full(n,.16); k=17
    for i in range(k):
        c=(i+r.uniform(-.22,.22))/k*2*math.pi; q=(a-c+math.pi)%(2*math.pi)-math.pi; L_+=r.uniform(.18,.78)*np.exp(-(q/.075)**4)
    pr=[(0.,0.,.07),(.6,0,.07),(.90,0,.07),(.975,0,.045),(1.02,.06,.0)]; V=[]; F=[]
    rings=[(R0*CR,CH+z0) for R0,_,z0 in pr]
    for R_,z in rings: V+=[(R_*math.cos(q),R_*math.sin(q),z) for q in a]
    for f_ in np.linspace(.15,.86,9): V+=[((CR+.055)*math.cos(q),(CR+.055)*math.sin(q),CH-.02-l*f_) for q,l in zip(a,L_)]
    for ro,f_ in((.075,.93),(.055,.985),(.0,1.0)): V+=[((CR+ro)*math.cos(q),(CR+ro)*math.sin(q),CH-.02-l*f_) for q,l in zip(a,L_)]
    m_=len(V)//n; F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m_-1) for i in range(n)]; mesh('dr',V,[tuple(reversed(q)) for q in F],[CHO],sharp=80)
    # piped cream round the edge
    for i in range(14):
        q=i/14*2*math.pi; c=np.array((1.55*math.cos(q),1.55*math.sin(q),CH+.05)); V=[]; nz=16; na=48
        for j in range(nz):
            u=j/(nz-1); R_=.27*(1-u)**.62*(1-.18*math.exp(-u*14)); 
            for b in range(na): th=b/na*2*math.pi; rr=R_*(1+.17*math.cos(7*(th+u*2.4))); V.append((c[0]+rr*math.cos(th),c[1]+rr*math.sin(th),c[2]+.40*u))
        mesh('do',V,[(j*na+b,j*na+(b+1)%na,(j+1)*na+(b+1)%na,(j+1)*na+b) for j in range(nz-1) for b in range(na)],[FRO],sharp=80)
    return d()
def flame(i,p,sc=1.):
    "a real flame: blue at the foot, nearly white in the middle, orange at the tip, see-through at its edge"
    m=bpy.data.materials.new(f'fm{i}'); m.use_nodes=True; nt=m.node_tree; [nt.nodes.remove(q) for q in list(nt.nodes)]; new,L=nt.nodes.new,nt.links.new
    ou=new('ShaderNodeOutputMaterial'); mx=new('ShaderNodeMixShader'); em=new('ShaderNodeEmission'); tr=new('ShaderNodeBsdfTransparent'); tc=new('ShaderNodeTexCoord'); sp=new('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sp.inputs[0])
    rp=new('ShaderNodeValToRGB'); mr=new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value=.62; L(sp.outputs[2],mr.inputs['Value']); L(mr.outputs[0],rp.inputs[0]); E=rp.color_ramp.elements; E[0].position=0; E[0].color=(.05,.12,.9,1); E[1].position=1; E[1].color=(1.,.20,.02,1)
    for x,c in((.14,(.9,.30,.08,1)),(.34,(1,.60,.20,1)),(.66,(1,.40,.07,1))): q=E.new(x); q.color=c
    L(rp.outputs[0],em.inputs['Color']); em.inputs['Strength'].default_value=5.5
    lw=new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; r2=new('ShaderNodeValToRGB'); L(lw.outputs['Facing'],r2.inputs[0]); r2.color_ramp.elements[0].color=(.95,)*3+(1,); r2.color_ramp.elements[1].position=.85; r2.color_ramp.elements[1].color=(0,0,0,1)
    L(r2.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(em.outputs[0],mx.inputs[2]); L(mx.outputs[0],ou.inputs['Surface'])
    pf=[(0,0)]+[(.092*math.sin(math.pi*u**.62)**.9*(1-.25*u),.62*u) for u in np.linspace(.03,.97,22)]+[(0,.62)]
    o=lathe(f'fl{i}',pf,m=m,seg=32,sharp=80); o.location=p; o.scale=(sc,sc,sc); o.visible_shadow=False; o.visible_diffuse=False
    l=bpy.data.lights.new(f'cl{i}','POINT'); l.energy=62; l.color=(1.,.50,.17); l.shadow_soft_size=.10; q=link(bpy.data.objects.new(f'cl{i}',l)); q.location=(p[0],p[1],p[2]+.30); q.visible_glossy=False; return o,q
WX=[mat(f'wx{i}',c,.42,sss=.7,coat=.2) for i,c in enumerate(((.95,.30,.08),(.92,.84,.70),(.10,.42,.42)))]
for m in WX: m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(.5,.25,.12)
CK=group('ckall'); cake(); CP=(0,0,0); r=np.random.default_rng(8); FLM=[]; WKP=[]
for i,(x,y) in enumerate(((-.85,-.25),(-.42,.55),(.05,-.62),(.45,.45),(.92,-.2))):
    h=1.05; P=(CP[0]+x,CP[1]+y,CH+.05); lathe(f'cd{i}',[(0,0),(.082,0),(.082,h-.03),(.062,h),(.03,h-.02),(0,h-.03)],m=WX[i%3],seg=32,sharp=60).location=P
    WKP.append((P[0]+.02,P[1],P[2]+h+.10)); tube('wk',[(P[0],P[1],P[2]+h-.03),(P[0]+.01,P[1],P[2]+h+.05),(P[0]+.03,P[1],P[2]+h+.10)],.011,INK); FLM.append(flame(i,(P[0]+.01,P[1],P[2]+h+.03),r.uniform(.92,1.12)))

CK=CK()
# smoke of a candle that has just gone out: a thin pale thread that curls as it climbs
SMK=bpy.data.materials.new('smk'); SMK.use_nodes=True; nt=SMK.node_tree; [nt.nodes.remove(q) for q in list(nt.nodes)]; new,L=nt.nodes.new,nt.links.new
ou=new('ShaderNodeOutputMaterial'); mx=new('ShaderNodeMixShader'); em=new('ShaderNodeEmission'); tr=new('ShaderNodeBsdfTransparent'); em.inputs['Color'].default_value=(.42,.60,.95,1); em.inputs['Strength'].default_value=.42
lw=new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; r2=new('ShaderNodeMapRange'); r2.name='fade'; r2.interpolation_type='SMOOTHSTEP'; r2.inputs['To Min'].default_value=.42; r2.inputs['To Max'].default_value=0.; r2.inputs['From Max'].default_value=.95; L(lw.outputs['Facing'],r2.inputs['Value'])
tc=new('ShaderNodeTexCoord'); sp=new('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sp.inputs[0]); r3=new('ShaderNodeMapRange'); r3.interpolation_type='SMOOTHSTEP'; r3.inputs['From Min'].default_value=.1; r3.inputs['From Max'].default_value=2.5; r3.inputs['To Min'].default_value=1.; r3.inputs['To Max'].default_value=0.; L(sp.outputs[2],r3.inputs['Value'])
mu=new('ShaderNodeMath'); mu.operation='MULTIPLY'; L(r2.outputs[0],mu.inputs[0]); L(r3.outputs[0],mu.inputs[1]); L(mu.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(em.outputs[0],mx.inputs[2]); L(mx.outputs[0],ou.inputs['Surface'])
SMK2=SMK.copy(); SMK.node_tree.nodes['fade'].inputs['To Min'].default_value=.34; SMK2.node_tree.nodes['fade'].inputs['To Min'].default_value=.075
SM=[]
for i in range(5):
    Q=[]
    for R_,m in((.020,SMK),(.075,SMK2)): q=tube('sm',[(0,0,k*.12) for k in range(40)],R_,m,seg=16); q.parent=CK; q.location=WKP[i]; q.visible_shadow=False; Q.append(q)
    SM.append(Q)
MUG=mat('mug',(.80,.24,.06),.28,coat=.7,coat_r=.08)
d=group('mug'); lathe('mg',[(0,.0),(.78,.0),(.90,.10),(.94,2.45),(.90,2.50),(.85,2.45),(.80,.2),(0,.16)],m=MUG,seg=96); tube('hd',[(-.80-.74*math.sin(q)**.8,0,1.32+.72*math.cos(q)) for q in np.linspace(0,math.pi,40)],.115,MUG); MG=d()
# ---- the picture on the phone: one render, seen dark and grainy, smeared, and clear after a few seconds of light
PIC=os.path.join(HERE,'..','nit_photo.jpg') if os.path.exists(os.path.join(HERE,'..','nit_photo.jpg')) else '/tmp/bl/nit_photo.jpg'
def screens():
    im=Image.open(PIC).convert('RGB').resize((1080,2300),Image.LANCZOS); A=lambda q:np.asarray(q,np.float32)/255; a=A(im); gg=np.random.default_rng(1)
    noise=lambda k,b:A(Image.fromarray((gg.normal(.5,.16,(2300//k,1080//k,3)).clip(0,1)*255).astype(np.uint8)).resize((1080,2300),b))-.5
    dk=(A(im.filter(ImageFilter.GaussianBlur(5)))**1.2*.66+noise(4,Image.BICUBIC)*.10+.022).clip(0,1)
    hot=Image.fromarray(((a.min(2)>.72)[...,None]*a*255).astype(np.uint8)).resize((270,575)).filter(ImageFilter.GaussianBlur(9)).resize((1080,2300),Image.BICUBIC)
    cl=(a+A(hot)*np.array((.9,.55,.25))+noise(2,Image.BILINEAR)*.035).clip(0,1)                      # honest: the flames bloom, a little grain stays
    n=26; pd=np.pad(a,((80,80),(100,100),(0,0)),'edge'); sh=[(80-int(70*math.sin(k/(n-1)*4.2)),100-int(-90+180*k/(n-1))) for k in range(n)]; cut=lambda q:pd[q[0]:q[0]+2300,q[1]:q[1]+1080]
    sm=np.zeros_like(a); mx=np.zeros_like(a)
    for q in sh: c=cut(q); sm+=c/n; np.maximum(mx,c,out=mx)
    sm=(sm*.75+mx*.25+noise(3,Image.BICUBIC)*.06).clip(0,1)
    D='/tmp/nit_ui'; os.makedirs(D,exist_ok=True); [Image.fromarray((q*255).astype(np.uint8)).save(f'{D}/{n_}{os.getpid()}.png',compress_level=1) for n_,q in(('dark',dk),('clear',cl),('smear',sm))]; return [f'{D}/{n_}{os.getpid()}.png' for n_ in('dark','smear','clear')]
GRY=mat('gry',(.62,.64,.66),.30,1.); LNS=mat('lns',(.004,.005,.012),.03,coat=1.,coat_r=.01); BKM=mat('bkm',(.035,.12,.13),.24,coat=.6,coat_r=.10); WHT,_=glow('wht',(1.,.97,.92),1.5); OGL,_=glow('ogl',(1.,.22,.02),2.6); PAN=mat('pan',(.010,.012,.016),.4)
class Phone:
    def __init__(k,pics,old=False):
        d=group('ph'); k.P=P=phone2(None,pics) if not old else empty('oldp'); m=mat('scr',(0,0,0),.10,coat=.5,coat_r=.03); q=N(m); im=[q.n('ShaderNodeTexImage') for _ in pics_]
        for a,f in zip(im,pics_): a.image=bpy.data.images.load(f)
        def mix2(a,b): z=q.n('ShaderNodeMix'); z.data_type='RGBA'; q.l(a,z.inputs[6]); q.l(b,z.inputs[7]); return z
        k.a=mix2(im[0].outputs[0],im[1].outputs[0]); k.b=mix2(k.a.outputs[2],im[2].outputs[0]); q.l(k.b.outputs[2],q.b.inputs['Emission Color']); q.b.inputs['Emission Strength'].default_value=1.0; k.st=q.b.inputs['Emission Strength']
        if old:
            fr=lib.rbox('of',PW+.5,PH-.2,.55,.62,CRM,.12,14,-.55); fr.parent=P; g=lib.rbox('og',PW-.10,PH-2.4,.02,.06,PAN,.005,6,-.004); g.parent=P; W_,H_=PW-.3,PH-2.7
            o=mesh('os',[(-W_/2,-H_/2,.022),(W_/2,-H_/2,.022),(W_/2,H_/2,.022),(-W_/2,H_/2,.022)],[(0,1,2,3)],[m],smooth=False); uv=o.data.uv_layers.new(); v0=.16; hh=(H_/W_)*(1080/2300)
            for l in o.data.loops: v=o.data.vertices[l.vertex_index].co; uv.data[l.index].uv=(v.x/W_+.5,v0+(v.y/H_+.5)*hh)
            o.parent=P; b=lib.rbox('hb',1.25,.44,.03,.20,GRY,.012); b.parent=P; b.location=(0,-PH/2+.72,.005); e_=lib.rbox('ear',.9,.09,.012,.04,PAN,.002); e_.parent=P; e_.location=(0,PH/2-.62,.0)
        else:
            s.objects[[o.name for o in P.children if o.name.startswith('pscreen')][0]].data.materials[0]=m
            k.sh=[lathe('sh',[(.36,.012),(.42,.012),(.42,.016),(.36,.016)],m=WHT,seg=64),lathe('sh2',[(0,.012),(.31,.012),(.31,.016),(0,.016)],m=WHT,seg=64)]
            for o in k.sh: o.parent=P; o.location=(0,-PH/2+1.15,0)
            # the moon that shows night mode is on (drawn by us)
            k.mo=lathe('mo',[(0,.024),(.30,.024),(.30,.026),(0,.026)],m=OGL,seg=64); k.mc=lathe('mc',[(0,.028),(.25,.028),(.25,.030),(0,.030)],m=PAN,seg=64); k.mb=lathe('mb',[(0,.014),(.50,.014),(.50,.02),(0,.02)],m=PAN,seg=64)
            for o in(k.mo,k.mb,k.mc): o.parent=P; o.location=(-PW/2+.85+(.13 if o is k.mc else 0),PH/2-.98+(.09 if o is k.mc else 0),0)
            # the timer: ticks slide under one orange needle
            k.dl=empty('dl'); k.dl.parent=P; k.dl.location=(0,-PH/2+2.25,0); o=lib.rbox('dp',3.5,1.05,.01,.3,PAN,.003); o.parent=k.dl; o.location=(0,0,.01); k.tk=[]
            for i in range(21): o=lib.rbox('tk',.035,.34 if i%5 else .52,.008,.012,WHT,0); o.parent=k.dl; k.tk.append(o)
            o=lib.rbox('nd',.07,.80,.012,.03,OGL,0); o.parent=k.dl; o.location=(0,0,.03); k.w1=word('3 s',.62,WHT,(0,1.05,.03)); k.w2=word('Max',.62,OGL,(0,1.05,.03)); k.wb=lib.rbox('wb',1.75,.92,.01,.40,PAN,.003); k.wb.location=(0,1.03,.01)
            for o in(k.w1,k.w2,k.wb): o.parent=k.dl
            # its back: glass, one raised camera island, two lenses
            o=lib.rbox('bk',PW+.10,PH+.10,.03,.44,BKM,.012,14,-.40); o.parent=P; o=lib.rbox('il',1.5,2.9,.14,.55,GRY,.05,14,-.53); o.parent=P; o.location=(1.05,PH/2-1.85,0); k.L=[]
            for y in(.68,-.68):
                E=empty('le'); E.parent=P; E.location=(1.05,PH/2-1.85+y,-.53); E.rotation_euler=(math.pi,0,0)
                for o in(lathe('lr',[(.40,0),(.52,0),(.54,.03),(.54,.10),(.50,.13),(.44,.12),(.40,.04)],m=GRY,seg=72),lathe('lg',[(0,.10),(.15,.095),(.30,.075),(.42,.03)],m=LNS,seg=72),): o.parent=E
                k.L.append(E)
        k.P.scale=(.5,)*3; k.E=d()
    def pose(k,x,y,lean=13,yaw=9,lift=0,roll=0):
        c=math.radians(lean); k.P.location=(x,y,2.295*math.cos(c)+.20*math.sin(c)+lift); k.P.rotation_euler=(math.radians(90-lean),math.radians(roll),math.radians(yaw))
    def pic(k,smear=0.,clear=0.): k.a.inputs[0].default_value=smear; k.b.inputs[0].default_value=clear
    def ui(k,moon=0.,dial=None,tap=0.):
        for o in(k.mo,k.mb,k.mc): o.scale=(max(moon,.001),)*3; o.hide_render=moon<.01
        for o in k.dl.children_recursive: o.hide_render=dial is None
        k.sh[1].scale=(1-.22*tap,)*2+(1,)
        if dial is not None:
            for i,o in enumerate(k.tk): x=i*.20-dial*4.0; o.location=(x,0,.022); o.hide_render=abs(x)>1.6
            k.w1.hide_render=dial>.85; k.w2.hide_render=dial<=.85
if ARGV[1]!='photo':
    pics_=screens(); import desk; desk.scrmat=lambda *_: mat('screen',(0,0,0),.10)      # Phone() puts its own picture on the glass, so the zoom reel's screen image (made at run time, not in the repo) is not needed
    PH1=Phone('zoom'); PH2=Phone('zoom',True)
# specks of light on their way from the flames into the lens
class Rays:
    ico=np.array([(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)) for a in np.linspace(.01,math.pi-.01,6) for b in np.linspace(0,2*math.pi,8,endpoint=False)]); fi=[(j*8+b,j*8+(b+1)%8,(j+1)*8+(b+1)%8,(j+1)*8+b) for j in range(5) for b in range(8)]
    def __init__(k,n=95):
        g=np.random.default_rng(6); k.n=n; k.src=g.integers(0,5,n); k.ph=g.uniform(0,1,n); k.of=g.normal(0,1,(n,3)); k.sp=g.uniform(.36,.50,n); k.r=g.uniform(.012,.026,n); m,_=glow('ray',(1.,.55,.16),9.); k.o=mesh('rays',np.zeros((n*48,3)).tolist(),[tuple(48*i+c for c in f) for i in range(n) for f in k.fi],[m],smooth=False); k.o.visible_shadow=False
    def at(k,t,src,dst,amt):
        u=(k.ph+t*k.sp)%1.; v=u*u*(3-2*u); A=src[k.src]; p=A*(1-v)[:,None]+np.array(dst)[None]*v[:,None]+k.of*(np.array((.55,.35,.45))*(np.sin(math.pi*u)**1.0*(1-u))[:,None]); p[:,2]+=.7*np.sin(math.pi*u); r=k.r*np.minimum(1,np.minimum(u*8,(1-u)*7))*(np.linspace(0,1,k.n)<amt); k.o.data.vertices.foreach_set('co',(p[:,None,:]+r[:,None,None]*k.ico[None]).astype(np.float32).ravel()); k.o.data.update()
RY=Rays(); FILL=s.objects['fill']; MOON=s.objects['moon']; ROOM=area('room',(-6,-8,14),(0,2,1),7,0,(1.,.84,.66)); RIM=area('rim',(-7,5,7),(-1,0,2.5),2.5,1000,(.50,.72,1.),5); BW=mesh('bd3',[(-60,-24,-9),(60,-24,-9),(60,-24,50),(-60,-24,50)],[(0,1,2,3)],[s.objects['bd2'].data.materials[0]])
g=np.random.default_rng(11); FP=g.uniform(0,6.3,(5,4)); OUTAT=[9.]*5
def flames(t,out=None):
    "each flame leans and breathes on its own; out[i] = seconds since it was blown out"
    for i,(o,l) in enumerate(FLM):
        n=.5*math.sin(7.3*t+FP[i,0])+.3*math.sin(12.1*t+FP[i,1])+.2*math.sin(19.7*t+FP[i,2]); m=math.sin(2.1*t+FP[i,3]); x=None if out is None else out[i]; k=1.; wd=0.
        if x is not None: wd=.9*e(x,-.30,-.02); k=1-e(x,-.05,.10)
        o.scale=(1+.05*n,1+.05*n,(1+.09*n+.05*m)*max(k,.01)); o.rotation_euler=(.05*m,.07*n+.06*m+wd,0); o.hide_render=l.hide_render=k<.02; l.data.energy=62*k*(1+.10*n+.05*m)
        for S_ in SM[i]:
            S_.hide_render=x is None or x<.03
            if S_.hide_render: continue
            pts=S_.data.splines[0].points; hh=min(1,x/1.25)
            for j,q in enumerate(pts):
                f=j/(len(pts)-1); z=f*2.6*hh; a=min(1,z/.6); q.co=(a*(.05*z*math.sin(2.3*z-2.6*x+.35*i)+.025*z*math.sin(5.2*z-4.4*x+.9*i))+.10*z,a*.05*z*math.cos(2.1*z-2.2*x+.4*i),z,1); q.radius=(.55+1.5*z)*math.sqrt(max(0.,1-f**4))*min(1,x*4)
DZ={}
def lights(i):
    "the string of lights hangs just under the words in every shot: its top lamp sits 455 px from the top"
    if i not in DZ:
        from bpy_extras.object_utils import world_to_camera_view as W; bpy.context.view_layer.update(); y=lambda z:(1-W(s,cam,Vector((0,14,z))).y)*1920; a,b=y(0),y(10); DZ[i]=(455-a)/(b-a)*10-9.25
    for o,z in FLS: o.location.z=z+DZ[i]; o.hide_render=i==2
def cakeat(x,y): CK.location=(x,y,0)
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; L=SHOTS[i+1]-SHOTS[i]; q=e(tl,-.4,L+.2)
    show(PH1.E,True); show(PH2.E,i==5); show(MG,i in(3,4)); show(CK,True); PH1.ui(0.); flames(t); RY.o.hide_render=i!=2; BW.hide_render=i!=2; ROOM.data.energy=0; MOON.data.energy=900; FILL.data.energy=480; FILL.location=(-3,-9,5); cakeat(1.15,3.2); PH1.st.default_value=1.05
    if i==0:
        PH1.pose(-1.02,-.15); PH1.pic(0,e(t,.7,2.7)); shoot(mix((.75,-19.8,4.7),(.35,-18.4,4.4),q),mix((.12,1.4,2.75),(.10,1.4,2.75),q),66,(-.9,-.1,2.4),.55)
    elif i==1:
        T=T_OFF-SHOTS[1]; k=e(tl,T+.35,T+.62); PH1.pose(-.55,-.15); PH1.pic(0,e(tl,T+.55,T+1.75)); PH1.ui(k*(1+.25*math.sin(math.pi*min(1,max(0,(tl-T-.35)/.45))))); shoot(mix((-1.1,-15.6,5.0),(-.9,-14.4,4.7),q),(.25,1.0,2.62),66,(-.5,-.1,3.2),.6)
    elif i==2:
        cakeat(1.6,3.6); PH1.pose(-.30,-.6,8,4); FILL.data.energy=0; bpy.context.view_layer.update(); D=np.array(PH1.L[0].matrix_world.translation); src=np.array([(1.6+x,3.6+y,z+.35) for x,y,z in WKP]); RY.at(t,src,D+np.array((0,.08,0)),e(tl,.1,1.2))
        shoot(mix((-3.3,13.2,5.6),(-2.6,12.4,5.4),q),mix((.0,1.2,2.75),(-.05,1.0,2.85),q),58,tuple(D),1.1)
    elif i==3:
        k=e(tl,T_CUP-SHOTS[3],T_CUP-SHOTS[3]+.75); z=1-k; sh=z*min(1,tl*4+.4); PH1.pose(-.15+.16*sh*math.sin(8.3*tl),-.15+.10*sh*math.sin(5.1*tl),4+9*k+2.5*sh*math.sin(6.4*tl),5+5*sh*math.sin(4.7*tl),.34*z+.07*sh*math.sin(9.7*tl),3.5*sh*math.sin(7.1*tl)); a=e(tl,T_CUP-SHOTS[3]-.45,T_CUP-SHOTS[3]+.25); MG.location=(-.95-6.5*(1-a),1.12,0); show(MG,a>.01); x=tl-(T_TAP-SHOTS[3]); tap=math.sin(math.pi*min(1,max(0,x/.28))); PH1.ui(1.,None,tap); PH1.pic(1-e(x,.1,.12),e(x,.25,1.5)); cakeat(2.45,4.0)
        shoot(mix((.5,-19.5,4.6),(.3,-18.6,4.4),q),(.15,1.4,2.7),64,(-.15,-.1,2.4),.7)
    elif i==4:
        a=e(tl,T_MAX-SHOTS[4],T_MAX-SHOTS[4]+.95); MG.location=(-1.55,1.12,0); cakeat(2.5,4.2); PH1.pose(-.15,-.15); PH1.ui(1.,a); PH1.pic(0,.12+.88*e(tl,T_MAX-SHOTS[4]+.35,T_MAX-SHOTS[4]+1.6)); shoot(mix((.9,-13.6,3.8),(.5,-13.0,3.5),q),mix((-.1,0,2.72),(-.1,0,2.72),q),66,(-.15,-.2,1.6),1.2)
    elif i==5:
        cakeat(.15,6.2); PH2.pose(-1.32,.10,11,8,-.10); u=float(np.clip((tl-(T_NEW-SHOTS[5]))/.55,0,1)); w_=6.2*(1-u)**3; PH1.pose(1.30+w_,-.10,11,-7-20*(1-u)**2); show(PH1.E,u>0); PH1.ui(1.); PH2.pic(0,0); PH1.pic(0,e(tl,T_NEW-SHOTS[5]+.45,T_NEW-SHOTS[5]+1.5)); ROOM.data.energy=200; shoot(mix((.4,-20.2,5.4),(.1,-19.,5.0),q),(0,.6,2.75),64,(0,-.1,2.4),1.)
    else:
        out=[t-(T_OUT+.17*j) for j in(0,1,2,3,4)]; flames(t,out); k=e(t,T_OUT,T_OUT+.9); cakeat(1.0,2.6); FILL.data.energy=480*(1-.93*k); MOON.data.energy=900+1300*k; PH1.pose(-1.45,-.3,13,12); PH1.pic(0,1); PH1.ui(1.); shoot(mix((.6,-17.8,5.2),(.4,-17.0,4.9),q),(.05,1.3,2.9),62,(.6,1.8,2.6),1.)
_fr=frame
def frame(t): _fr(t); lights(min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2))
T_OFF,T_CUP,T_TAP,T_MAX,T_NEW,T_OUT=6.3,13.45,14.85,18.7,22.1,26.5
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl'); s.cycles.max_bounces=9; s.cycles.transparent_max_bounces=16; s.view_settings.exposure=.45
    if a[1]=='photo':
        show(MG,False); RY.o.hide_render=BW.hide_render=True; RIM.hide_render=True; flames(1.3); cakeat(1.15,3.2); FILL.data.energy=700; s.render.resolution_x,s.render.resolution_y=1080,2300; shoot((-.55,-6.8,3.1),(1.0,3.2,2.0),39,(1.15,2.6,2.),5.6); s.view_settings.exposure=1.25; s.render.filepath='/tmp/bl/photo2.png'; s.cycles.samples=int(a[3]); s.render.resolution_percentage=int(a[2]); bpy.ops.render.render(write_still=True); Image.open('/tmp/bl/photo2.png').convert('RGB').save('/tmp/bl/nit_photo.jpg',quality=92); sys.exit()
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_nit'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
