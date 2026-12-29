"""Tired eyes after a day on the laptop?  python3 ey.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
from sdf import _smin
FPS=24; DUR=24.; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
n0=names()
m_=nbump(mat('swd',(.075,.020,.092),.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-70.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,80.)]; SW=mesh('sw_',[(x,y,z) for y,z in pf for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m_])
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
SHOTS=(0,2.4,4.1,8.25,12.55,16.5,24.)
SLT=mat('slt',(.035,.045,.06),.42,coat=.3); ORG=mat('org',(1.,.17,.012),.36,coat=.6,emit=.12,ecol=(1.,.17,.012)); GRY=mat('gry',(.10,.13,.17),.36,coat=.6)
def grain(name,a,b,sc=(1.2,9.,9.)):
    "wood: long soft streaks, two close tones"
    m=mat(name,a,.45,coat=.22,coat_r=.3); k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping',{'Vector':co}); mp.inputs['Scale'].default_value=sc; t=k.n('ShaderNodeTexNoise',{'Vector':mp.outputs[0],'Scale':1.6,'Detail':6.}).outputs[0]
    k.l(k.ramp(t,[(.30,a),(.72,b)]),k.b.inputs['Base Color']); return m
def bx(w_,d,h,r,m,loc,b=.02): o=lib.rbox('b',w_,d,h,r,m,b); o.location=loc; return o
WOD=grain('wod',(.42,.24,.12),(.60,.38,.20),(1.2,8.,8.))
# ---- one eye: a glazed ball with a coloured iris under a clear dome, two soft lids, a wooden ring to sit in
LIDM=nbump(mat('lidm',(.80,.60,.44),.62,coat=.08),60,.10,.004); IRM=[]
def ball_m(name):
    "white glaze; fine red threads come up round the edge when the eye is dry"
    m=mat(name,(.93,.90,.84),.10,coat=1.,coat_r=.04); k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; w=k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':1.6,'Detail':4.}).outputs['Color']
    mv=k.n('ShaderNodeVectorMath',{0:co,1:w},operation='ADD').outputs[0]; v=k.n('ShaderNodeTexVoronoi',{'Vector':mv,'Scale':2.6},feature='DISTANCE_TO_EDGE').outputs[0]; th_=k.ramp(v,[(0,(1,1,1)),(.022,(0,0,0))])
    red=k.n('ShaderNodeValue'); red.outputs[0].default_value=0.; f=k.math('MULTIPLY',th_,red.outputs[0]); mx=k.n('ShaderNodeMix',{'Factor':f,'A':(.93,.90,.84,1),'B':(.80,.10,.07,1)},data_type='RGBA'); k.l(mx.outputs['Result'],k.b.inputs['Base Color']); return m,red.outputs[0]
def iris_m():
    "threads running out from the pupil, a dark rim"
    m=mat('iris',(.03,.30,.32),.35); k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; sp=k.n('ShaderNodeSeparateXYZ',{'Vector':co}); a=k.n('ShaderNodeMath',{0:sp.outputs[2],1:sp.outputs[0]},operation='ARCTAN2').outputs[0]; r=k.math('POWER',k.math('ADD',k.math('MULTIPLY',sp.outputs[0],sp.outputs[0]),k.math('MULTIPLY',sp.outputs[2],sp.outputs[2])),.5)
    cb=k.n('ShaderNodeCombineXYZ',{0:k.math('SINE',a),1:k.math('COSINE',a),2:k.math('MULTIPLY',r,.25)}).outputs[0]; n=k.n('ShaderNodeTexNoise',{'Vector':cb,'Scale':9.,'Detail':5.}).outputs[0]; c=k.ramp(n,[(.32,(.010,.12,.14)),(.55,(.03,.36,.36)),(.72,(.30,.62,.50))])
    e_=k.ramp(r,[(.40,(1,1,1)),(.52,(.10,.10,.10))]); mx=k.n('ShaderNodeMix',{'Factor':1.,'A':c,'B':e_},data_type='RGBA',blend_type='MULTIPLY'); k.l(mx.outputs['Result'],k.b.inputs['Base Color']); return m
IRI=iris_m(); PUP=mat('pup',(.004,.004,.005),.3)
def clear(name,tint=(1,1,1),gl=.06):
    lm=bpy.data.materials.new(name); lm.use_nodes=True; nt=lm.node_tree; [nt.nodes.remove(n) for n in list(nt.nodes)]; tr=nt.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*tint,1); g=nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.02; fr=nt.nodes.new('ShaderNodeLayerWeight'); fr.inputs['Blend'].default_value=.25; mt=nt.nodes.new('ShaderNodeMath'); mt.operation='MULTIPLY_ADD'; mt.inputs[1].default_value=.6; mt.inputs[2].default_value=gl; mx=nt.nodes.new('ShaderNodeMixShader'); ou=nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(fr.outputs['Fresnel'],mt.inputs[0]); nt.links.new(mt.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(g.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],ou.inputs[0]); return lm
COR=clear('cor')
def shell(ro,ri,n=40):
    "half a hollow ball, open side at z=0 with a round lip"
    c=(ro+ri)/2; h=(ro-ri)/2; f=np.linspace(math.pi/2,0,n); L=[(ro*math.cos(a),ro*math.sin(a)) for a in f]+[(c+h*math.cos(a),-h*math.sin(a)) for a in np.linspace(.2,math.pi-.2,9)]+[(ri*math.cos(a),ri*math.sin(a)) for a in f[::-1]]; L[0]=(0,ro); L[-1]=(0,ri); return L
class Eye:
    def __init__(k,name):
        d=group(name); q=names(); M,k.red=ball_m('w'+name); f=np.linspace(-math.pi/2,math.radians(58),60)
        cut=math.cos(math.radians(32)); o=lathe('wh',[(math.cos(a),math.sin(a)) for a in f],m=M,seg=128,sharp=60); a_=math.radians(58); R_,Z_=math.cos(a_),math.sin(a_)
        p=lathe('ir',[(0,Z_-.05),(.22,Z_-.05),(R_,Z_)][::-1],m=IRI,seg=128,sharp=80); u=lathe('pu',[(0,Z_-.040),(.215,Z_-.040),(.225,Z_-.055)][::-1],m=PUP,seg=64)
        cz=.72; R2=math.hypot(R_,Z_-.10); c=lathe('co',[(R2*math.cos(a),.10+R2*math.sin(a)) for a in np.linspace(math.atan2(Z_-.10,R_),math.pi/2,24)],m=COR,seg=96)
        for x in(o,p,u,c):
            for v in x.data.vertices: v.co=(v.co.x,-v.co.z,v.co.y)                                   # look towards -y
            x.data.update()
        G=empty('g'+name); [setattr(x,'parent',G) for x in(o,p,u,c)]; k.G=G
        k.U=lathe('ul',shell(1.115,1.03),m=LIDM,seg=128,sharp=70); k.L=lathe('ll',shell(1.10,1.03),m=LIDM,seg=128,sharp=70)
        s_=lathe('st',[(.52,-1.42),(.80,-1.42),(.88,-1.36),(.86,-1.02),(.78,-.96),(.70,-1.0),(.55,-1.2)],m=WOD,seg=128,sharp=40); k.E=d()
    def set(k,loc,s=1.,yaw=0.,look=(0,0),up=40.,lo=34.,tilt=0.,red=0.,roll=0.):
        "look = degrees (to our right, up); up / lo = how far each lid is open, 0 = middle of the eye"
        k.E.location=loc; k.E.scale=(s,)*3; k.E.rotation_euler=(0,math.radians(roll),math.radians(yaw)); k.G.rotation_euler=(math.radians(-look[1]),0,math.radians(look[0])); k.U.rotation_euler=(math.radians(-up),math.radians(tilt),0); k.L.rotation_euler=(math.pi+math.radians(lo),0,0); k.red.default_value=red
EL,ER,EM,EN=Eye('a'),Eye('b'),Eye('c'),Eye('d')
# ---- two pairs of glasses, the same but for the tint
def glasses(name,fm,lm):
    d=group(name)
    for sx in(-1,1):
        pts=[(sx*1.32+1.12*math.copysign(abs(math.cos(a))**.72,math.cos(a)),0,.98*math.copysign(abs(math.sin(a))**.72,math.sin(a))) for a in np.linspace(0,2*math.pi,96,endpoint=False)]
        tube('rim',pts,.105,fm,seg=20,cyc=True); mesh('ln',pts,[tuple(range(96))],[lm],smooth=False)
        tube('tm',[(sx*2.42,.02,.40),(sx*2.60,.15,.40),(sx*2.62,1.6,.38),(sx*2.60,2.5,.22),(sx*2.58,3.0,-.25)],.085,fm,seg=16)
    tube('bd',[(-.24,0,.20),(-.12,-.02,.34),(.12,-.02,.34),(.24,0,.20)],.095,fm,seg=16); return d()
GA,GB=glasses('ga',ORG,clear('amb',(1.,.80,.42),.05)),glasses('gb',GRY,clear('cle',(.97,.98,.98),.05))
# ---- the laptop: a slab with a bright page on it, hinged at y=0
def page():
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(1200,1700),(196,220,255)); D=ImageDraw.Draw(im); r_=np.random.default_rng(3)
    for j in range(4):
        y=60+j*410; D.rounded_rectangle((80,y,1120,y+360),36,fill=(238,246,255)); D.rounded_rectangle((130,y+44,130+(620,520,700,560)[j],y+84),18,fill=(40,84,165)); [D.rounded_rectangle((130,y+128+i*58,130+int(r_.integers(520,900)),y+154+i*58),13,fill=(130,168,222)) for i in range(4)]
    im=bpy_img('page',im); m=mat('page',(0,0,0),.25); k=N(m); uv=k.n('ShaderNodeTexCoord').outputs['UV']; mp=k.n('ShaderNodeMapping',{'Vector':uv}); t=k.n('ShaderNodeTexImage',{'Vector':mp.outputs[0]}); t.image=im; k.l(t.outputs[0],k.b.inputs['Emission Color']); return m,mp.inputs['Location'],k.b.inputs['Emission Strength']
def bpy_img(n,im):
    a=np.asarray(im.convert('RGBA'),np.float32)/255.; i=bpy.data.images.new(n,im.width,im.height); i.pixels.foreach_set(a[::-1].ravel()); i.pack(); return i
PG,PGL,PGS=page()
d=group('lap'); b=bx(9.4,6.0,.26,.35,SLT,(0,-3.1,.14),.08); KY=mat('ky',(.012,.015,.02),.5); [bx(.66,.52,.10,.09,KY,(x*.78,-1.1-r*.66,.30),.03) for r in range(4) for x in range(-5,6)]
LDM=nbump(mat('ldm',(.34,.37,.42),.40,.55),260,.05,.0008); dl=group('lid'); bx(9.4,6.1,.18,.35,LDM,(0,-3.05,-.09),.07)
ZS=min(v.co.z for q in names() if q.name.startswith('b') and q.parent is None and q.type=='MESH' and q.location.z<0 for v in q.data.vertices)-.098; o=mesh('sc',[(-4.5,-5.9,ZS),(4.5,-5.9,ZS),(4.5,-.25,ZS),(-4.5,-.25,ZS)],[(0,1,2,3)],[PG],smooth=False); uv=o.data.uv_layers.new(name='UVMap'); [setattr(uv.data[i],'uv',c) for i,c in enumerate(((0,1),(1,1),(1,.44),(0,.44)))]
o=lathe('mk',[(0,.0),(.50,.0),(.52,-.02),(.52,-.06)][::-1],m=CRM,seg=96,sharp=60); o.location=(0,-3.05,-.09+.18+.02); LID=dl(); LAP=d(); LID.location=(0,0,.28)
def lid(a): "0 = shut, 100 = open"; LID.rotation_euler=(-math.radians(a) if 0 else math.radians(180-a) if 0 else -math.radians(a),0,0)
# ---- far away: two soft hills and a tree
HIL=nbump(mat('hil',(.16,.34,.20),.8),30,.12,.01); HI2=nbump(mat('hi2',(.10,.24,.22),.8),30,.12,.01); d=group('far')
for x,y,r,h,m in((-3.2,3,5.2,3.4,HI2),(2.6,0,5.4,2.7,HIL)): f=np.linspace(0,1,40); o=lathe('hill',[(r*u,h*(1-u*u)**1.5) for u in f][::-1],m=m,seg=128,sharp=60); o.location=(x,y,0)
o=lathe('tr',[(0,0),(.16,0),(.12,1.3),(0,1.4)][::-1],m=WOD,seg=32); o.location=(2.3,0,2.6)
for c,r in(((2.3,0,4.6),.95),((1.75,-.2,4.1),.68),((2.9,-.1,4.15),.70)): f=np.linspace(-math.pi/2,math.pi/2,40); o=lathe('lf',[(r*math.cos(a),r*math.sin(a)) for a in f],m=ORG,seg=64); o.location=c
FAR=d()
# ---- a shelf for the second pair
d=group('shelf'); bx(8.2,3.2,.36,.3,WOD,(0,0,-.18),.06); bx(7.2,2.6,3.0,.3,CRM,(0,.1,-3.4),.06) if 0 else None; SHF=d()
def plate(t,w):
    d=group('plate'); bx(w,.22,.86,.14,CRM,(0,0,.0),.03); o=word(t,.56,INK,(0,-.135,.0),math.pi/2); o.location.z=.43; return d()
PLA,PLB=plate('BLUE LIGHT',4.3),plate('PLAIN',2.5)
COOL=area('cool',(0,-3.2,5.4),(0,0,7.8),5,0,(.45,.68,1.)); COOL.visible_camera=False; COOL.visible_glossy=False
ALL=(PLA,PLB,EL.E,ER.E,EM.E,EN.E,GA,GB,LAP,FAR,SHF)
bell=lambda t,a,b,f=.12: e(t,a,a+f)*(1-e(t,b-f,b))
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; L=SHOTS[i+1]-SHOTS[i]; q=e(tl,-.3,L); on={0:(EL.E,ER.E,LAP),1:(EL.E,ER.E,GA),2:(EL.E,ER.E,EM.E,EN.E,GA,GB,SHF,PLA,PLB),3:(EL.E,ER.E,LAP),4:(LAP,FAR),5:(EL.E,ER.E)}[i]
    for E in ALL: show(E,E in on)
    PGL.default_value=(0,-.06*t%.5,0); PGS.default_value=1.; COOL.data.energy=0
    droop=lambda k,ph=0: 24-13*k-9*k*max(0,math.sin(1.9*t+ph))**2
    if i==0:
        COOL.data.energy=160; k=e(tl,.1,1.4); u=droop(k)-30*bell(tl,1.75,2.05); EL.set((-1.65,0,7.3),1.6,0,(4,-14),u,26-8*k,-8*k,0); ER.set((1.65,0,7.25-.12*k),1.6,0,(-4,-14),droop(k,.5)-30*bell(tl,1.85,2.2)-3*k,26-8*k,10*k,0.); LAP.location=(0,-3.4,0); LAP.rotation_euler=(0,0,math.pi); lid(103)
        far((0,0,mix(6.2,6.4,q)),mix(-9,-3,q),mix(9,8,q),mix(9.4,8.8,q),(0,-1.4,7.5),2.6)
    else: frame2(i,t,tl,L,q,droop)
def frame2(i,t,tl,L,q,droop):
    if i==1:                                                      # the tinted pair comes down over the tired eyes; nothing gets better
        k=min(1,max(0,(tl-.15)/.34)); b_=.16*abs(math.sin(11*max(0,tl-.49)))*math.exp(-6*max(0,tl-.49)); GA.location=(0,-1.62,2.16+6*(1-k)**2+b_); GA.scale=(1.18,)*3; GA.rotation_euler=(math.radians(4*b_*6),0,0)
        w=10*bell(tl,.42,0.); EL.set((-1.56,0,1.94),1.36,0,(5,-3),droop(1.)+w-10*e(tl,1.2,1.8),18,-8,0.); ER.set((1.56,0,1.94),1.36,0,(-5,-3),droop(1.,.5)+w-12*e(tl,1.4,2.0),18,8,0.)
        far((0,0,mix(2.5,2.35,q)),mix(9,4,q),mix(12,10,q),mix(8.8,8.2,q),(0,-1.5,2.),2.6)
    elif i==2:                                                    # the same tired eyes behind tinted and plain glasses: they close together
        Z=6.9; SHF.location=(0,3.6,Z-1.42); c=e(tl,1.2,3.3); u=droop(1.)*(1-c)-4*c
        for A,B,G,y,z,ph in((EL,ER,GA,3.4,Z,0.),(EM,EN,GB,0.,1.42,.0)):
            A.set((-1.56,y,z),1.0 if 0 else 1.0*1.0,0,(5,-3),u,16,-8,0.); B.set((1.56,y,z),1.0,0,(-5,-3),u-2,16,8,0.); G.scale=(1.1,)*3; G.location=(0,y-1.42,z+.12)
        PLA.location=(0,1.86,Z-1.42-.98); PLB.location=(0,-2.7,.0); A_=1.36
        for A,B,G,y,z in((EL,ER,GA,3.4,Z),(EM,EN,GB,0.,1.94)):
            for o,sx in((A,-1),(B,1)): o.E.scale=(A_,)*3; o.E.location=(sx*1.56,y,z+(.52 if o in(EL,ER) else 0))
            G.scale=(1.18,)*3; G.location=(0,y-1.62,z+(.52 if G is GA else 0)+.22)
        far((0,1.5,mix(4.9,5.0,q)),mix(-12,-5,q),mix(9,8,q),mix(9.8,9.3,q),(0,0,4.6),4.5)
    elif i==3:                                                    # staring: from above the lid, both wide open, no blink; then one long blink
        w_=e(tl,.15,.6); bl=bell(tl,3.55,4.2,.2); COOL.data.energy=190; jx=1.6*math.sin(3.1*t)
        for E_,sx in((EL,-1),(ER,1)): E_.set((sx*1.65,0,6.35),1.6,0,(-sx*4+jx,-12),(mix(26,60,w_))*(1-bl)-6*bl,mix(24,44,w_)*(1-bl),0,0.)
        LAP.location=(0,-3.4,0); LAP.rotation_euler=(0,0,math.pi); lid(103)
        far((0,0,mix(6.0,6.1,q)),mix(21,13,q),mix(16,14,q),mix(8.6,7.6,q),(0,-1.5,6.4),2.6)
    elif i==4:                                                    # what the eyes see: the page sharp, the hill a blur; then the lid goes down and the hill is sharp
        k=e(tl,1.5,2.4); c=e(tl,1.25,2.05); LAP.location=(0,4.4,0); LAP.rotation_euler=(0,0,0); lid(mix(104,2,c)); PGL.default_value=(0,-(.10*tl)%.5,0); FAR.location=(.1,13.2,0); FAR.scale=(1.55,.55,1.75); FAR.rotation_euler=(0,0,0)
        far((0,4,mix(4.6,5.0,e(tl,1.2,2.8))),mix(-3,0,q),mix(6,4,q),mix(10.4,8.6,e(tl,1.2,2.8)),(0,float(mix(4.4,15,k)),3.5),.13,dist=20.)
    else:                                                         # look up; and down again too soon
        a=e(tl,1.0,1.45); p=e(tl,3.35,3.7); u2=e(tl,4.3,4.6); b=a*(1-p); d2=bell(tl,.12,.42,.1); d3=bell(tl,6.35,6.65,.1); gx=7*math.sin(1.1*tl)*b
        for E_,sx in((EL,-1),(ER,1)):
            sq=(1-.0*sx)*u2; up_=mix(30,62,b)*(1-d2)*(1-d3)-6*(d2+d3)-(9 if sx<0 else 20)*sq; E_.set((sx*1.72,0,2.2+.12*b),1.55,0,(-sx*4*(1-b)+gx,mix(-2,38,b)),float(up_),float(mix(30,22,b)-(4 if sx<0 else 12)*sq)*(1-d2)*(1-d3),(-6 if sx<0 else 9)*sq*0-sx*0+(12*sq if sx>0 else -6*sq),.0)
        far((0,0,mix(2.7,2.6,q)),mix(-6,3,q),mix(11,9,q),mix(8.8,8.2,q),(0,-1.5,2.3),2.6)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_ey'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
