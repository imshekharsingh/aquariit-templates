# "Grandpa likes the rain" (One Last Thing): two people, one yellow umbrella, rain, one plain colour. Everything is driven by t (seconds), so any picture renders alone.
#   python scripts/blender/story_rain.py stills 1.0,4.5 <samples>                 -> $BL_OUT/s_<t>.png
#   python scripts/blender/story_rain.py anim 0 <frames> <samples> [part parts]   -> $BL_OUT/fr_story_rain/f%04d.png   448 frames
# The words are drawn into the pictures. The people start from story_papa/people.py; story_clean_body.py gives them one-piece jumpers, elbows and hands.
import sys, os, math, time, random
RB=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, RB)
from lib import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT=os.environ.get('BL_OUT','/tmp/w'); os.makedirs(OUT,exist_ok=True); TEX=OUT; HERE=RB+'/story_papa/'
S=reset(); S.cycles.max_bounces=3; S.render.use_persistent_data=False; S.view_settings.exposure=.30
def ss(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def lin(t,a,b): return min(1,max(0,(t-a)/(b-a)))
mix=lambda a,b,u:a+(b-a)*u
V=Vector; rad=math.radians
def noise(m,*a,**k): return m
def cloth(name,col,sc=30.,st=.35): return mat(name,col,.95)
src=open(HERE+'people.py').read(); brass=mat('brass',(.7,.5,.2),.3,1.)
i0=src.index('skinP = mat'); exec(src[:i0]); j0=src.index('def shoes('); k0=src.index('class Sit:'); l0=src.index('class Stand:'); m0=src.index('PF = dict'); exec(src[j0:k0]); exec(src[l0:m0])
STREET=True; exec(compile(open(RB+'/story_rain_street.py').read(),'story_rain_street.py','exec'))
# ---- the two of them
skin=mat('skin',(.46,.235,.135),.55); white=mat('white',(.72,.72,.70),.7); brown=mat('brown',(.09,.040,.018),.6); redm=mat('mouth',(.20,.02,.02),.6); teeth=mat('teeth',(.85,.82,.76),.5)
LV={}
def wetcoat(name,dry,wet):
    m=mat(name,dry,.9); k=N(m); z=k.n('ShaderNodeSeparateXYZ',{0:k.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]; nz=k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Scale':.9}).outputs[0]
    v=k.n('ShaderNodeValue'); LV[name]=v.outputs[0]; u=k.math('ADD',k.math('SUBTRACT',z,v.outputs[0]),k.math('ADD',k.math('MULTIPLY',nz,3.4),k.math('MULTIPLY',k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.2,'Detail':4.}).outputs[0],1.2))); u=k.n('ShaderNodeMapRange',{0:u,1:1.2,2:3.6},interpolation_type='SMOOTHSTEP').outputs[0]
    k.l(k.ramp(u,[(0,dry),(1,wet)]),k.b.inputs['Base Color']); k.l(k.math('SUBTRACT',.92,k.math('MULTIPLY',u,.42)),k.b.inputs['Roughness']); return m
coatG=wetcoat('coatG',(.125,.23,.365),(.08,.155,.265)); coatH=wetcoat('coatH',(.70,.33,.22),(.38,.115,.07)); trG=mat('trG',(.055,.055,.075),.9); trH=mat('trH',(.03,.055,.12),.9); boot=mat('boot',(.05,.025,.015),.5); scarf=mat('scarf',(.74,.66,.52),.9); yel=mat('yel',(.90,.50,.03),.55,emit=.30,ecol=(.95,.42,.02)); yel2=mat('yel2',(.78,.38,.02),.55,emit=.26,ecol=(.9,.34,.01)); drop=mat('drop',(.85,.94,1.),.2,emit=.55,ecol=(.8,.92,1.)); rainm=mat('rain',(.85,.94,1.),.3,emit=.42,ecol=(.78,.90,1.),alpha=.8)
exec(compile(open(RB+'/story_rain_body.py').read().split('def arm_to2')[0],'story_rain_body.py','exec'))
_ai=Arm.__init__
def _arm(s,par,sh,r,m,skin_): _ai(s,par,sh,r,m,skin_); s.r_=r; par_skin[par.name]=skin_
par_skin={}; Arm.__init__=_arm
GP=Stand('gp',coatG,trG,boot,skin,white,1.06,1.0,long=5.4,back=2.1,front=.62); HE=Stand('he',coatH,trH,mat('welly',(.035,.05,.13),.16,coat=.6),skin,brown,.94,.95,long=5.0,old=False,back=2.0,front=.86)
H=GP.H
for sg in (-1,1): o=limb('tache',[(sg*x,.99-.20*x*x,-.46-.17*x**2+.05*math.sin(3*x)) for x in np.linspace(0,.62,14)],1.,white,H); o.data.splines[0].points.foreach_set('radius',[.145*(1-.8*u**2.2) for u in np.linspace(0,1,14)])
# her long hair, her scarf
HAIR=empty('hairE',HE.H)
for x,y,z,r,sc in ((0,-.42,-.55,1.0,(1.12,.72,1.35)),(.82,-.12,-.75,.42,(.8,.9,2.0)),(-.82,-.12,-.75,.42,(.8,.9,2.0))): ball('hairb',r,(x,y,z),sc,brown,HAIR,32)
limb('scarf',[(1.15*math.cos(a),1.10*math.sin(a),12.25) for a in np.linspace(0,2*math.pi,40)],.42,scarf,HE.E); SCE=empty('sce',HE.E); SCE.location=(.5,1.1,12.1); ER=36; [limb('scarfe',[(x+.10*math.sin(u*5+x*3),.12+.62*min(1,u*3)+.05*math.sin(u*9+x*6),-3.5*u) for u in np.linspace(0,1,14)],.17,scarf,SCE) for x in np.linspace(-.46,.46,6)]; [limb('fringe',[(x,.72,-3.4),(x+.03,.74,-3.95)],.055,scarf,SCE) for x in np.linspace(-.52,.52,9)]
cheek=mat('cheek',(.50,.20,.125),.5); CHK=[ball('cheek',.27,(sg*.57,.80,-.30),(1.05,.62,.80),cheek,H,28) for sg in(-1,1)]
COAT=[next(o for o in p.E.children if o.name.startswith('coat')) for p in (GP,HE)]
for p,z in ((GP,-.66),(HE,-.56)):
    F=p.F; F.lg=ball('laugh',.30,(0,.86,z),(1.1,.42,.78),redm,p.H,24); F.te=ball('teeth',.22,(0,.935,z+.10),(1.15,.35,.35),teeth,p.H,24); F.oo=ball('oh',.13,(0,.90 if p is GP else .95,z+(.0 if p is GP else 0)),(1.15,.25,.95),mat('ohm',(.050,.014,.012),.9),p.H,24)
    for b in F.brow: b.data.bevel_depth=.055 if p is GP else .042
def tilt(F,ang,up=0.):
    for o,sg in zip(F.brow,(-1,1)): c=V((sg*.37,.93,.36)); M=Euler((0,rad(ang*sg),0)).to_matrix(); o.rotation_euler=(0,rad(ang*sg),0); o.location=c-M@c+V((0,-.03,up))
def mood(p,eyes='open',mouth='smile',brow=0.,up=0.):
    F=p.F
    if p is GP:
        for c,sg in zip(CHK,(-1,1)): u=1. if mouth in('laugh','beam') else 0.; c.location=(sg*.57,.74+.07*u,-.36+.08*u); c.scale=(1.05,.62,.80) if u else (.9,.45,.7)
    for k,L in (('open',F.eyes),('smile',F.smile),('shut',F.shut)):
        for o in L: o.hide_render=k!=eyes
    F.mouth.hide_render=mouth not in('smile','small','flat') or p is GP and mouth!='laugh'; F.mouth.scale=(1.35,1,1) if mouth=='smile' else (.9,1,.8) if mouth=='small' else (.85,1,.5); F.mouth.location.z=0. if mouth!='flat' else -.28
    bm=mouth=='beam'; F.lg.scale=(1.12,.42,.44) if bm else (1.1,.42,.78); F.lg.location.z=(-.68 if bm else -.66) if p is GP else -.56; F.lg.hide_render=F.te.hide_render=mouth not in('laugh','beam'); F.oo.hide_render=mouth!='oh'; tilt(F,brow,up)
# ---- the umbrella
UE=empty('umb'); UE.rotation_mode='QUATERNION'; R0=4.9
prof=[(R0*math.sin(a),3.1*(math.cos(a)-math.cos(1.35))/(1-math.cos(1.35))) for a in np.linspace(0,1.35,14)]; prof=[(r*R0/prof[-1][0],z) for r,z in prof]
v=[];f=[];ix=[];n=48
for r,z in prof:
    for i in range(n): a=2*math.pi*i/n; s=1-.10*(r/R0)**3*abs(math.sin(4*a)); v.append((r*s*math.cos(a),r*s*math.sin(a),z+.35*(r/R0)**4*abs(math.sin(4*a))))
for j in range(len(prof)-1):
    for i in range(n): f.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n)); ix.append((i*8//n)%2)
o=mesh('canopy',v,f,[yel,yel2],ix); o.modifiers.new('s','SOLIDIFY').thickness=.06; o.parent=UE; CAN=o
tube('tip',[(0,0,3.0),(0,0,3.8)],.10,pole,10).parent=UE
SHF=tube('shaft',[(0,0,0),(0,0,1)],.13,pole,12); GRP=tube('grip',[(0,0,0),(0,0,1)],.24,boot,12); GRB=ball('gripb',.25,(0,0,0),(1,1,1),boot,None,20)
def line(o,a,b):
    for p,q in zip(o.data.splines[0].points,(a,b)): p.co=(*q,1.)
# ---- rain and drops, a new mesh for every picture
RN=None; rs=np.random.RandomState(7); NR=1500; RX=rs.uniform(-17,17,NR); RY=rs.uniform(-14,26,NR); RZ=rs.uniform(0,1,NR); RV=rs.uniform(78,95,NR)
NS=300; SX=rs.uniform(0,1,(NS,4))
ALF=[]
def quadv(P,w,cam,Vs,Fs,ln):                                   # a thin upright strip turned to the camera
    x,y,z0,z1=P; d=V((cam.x-x,cam.y-y,0)); ds=d.length; d.normalize(); w*=ds*.022; s=V((-d.y,d.x,0))*w; k=len(Vs); zm=z0+.22*(z1-z0); s=s*.72; Vs+=[(x-s.x*.4,y-s.y*.4,z0),(x+s.x*.4,y+s.y*.4,z0),(x+s.x,y+s.y,zm),(x-s.x,y-s.y,zm),(x+s.x*.3,y+s.y*.3,z1),(x-s.x*.3,y-s.y*.3,z1)]; Fs+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4,k+5)]; ALF.extend((.15,.15,1.,1.,0.,0.) if z1-z0>1.2 else (.8,.8,1.,1.,.5,.5))
def rain(t,cam,c0,U,ppl):
    global RN
    if RN: bpy.data.meshes.remove(RN.data)
    Vs=[];Fs=[]; LEN=3.4; ALF.clear()
    for i in range(NR):
        x=RX[i]; y=c0+RY[i]; z=(RZ[i]*46-RV[i]*t)%46-3; 
        if (V((x,y,z))-cam).length<(12.5 if 5.2<t<7.2 or 10.4<t<11.8 else 9): continue
        if (cam.y-y)*(cam.y-U.y)>0 and abs(cam.y-y)<abs(cam.y-U.y)+R0:    # nothing in front of the dry place
            k=(cam.y-U.y)/(cam.y-y); px=cam.x+(x-cam.x)*k; pz=cam.z+(z+1.5-cam.z)*k
            if abs(px-U.x)<R0*.93 and pz<U.z+3.: continue
        end=0.; d=math.hypot(x-U.x,y-U.y)
        if d<R0: end=U.z+3.1*math.cos(d/R0*1.35)+.05
        else:
            for p in ppl:
                e=math.hypot(x-p.x,y-p.y)
                if e<1.6: end=max(end,p.z+15.6)
                elif e<2.6: end=max(end,p.z+11.6)
        a=max(z,end); b=z+LEN
        if b>a: quadv((x,y,a,b),.042,cam,Vs,Fs,1)
        if end<z+LEN and z<end+4 and z<end:                    # a splash where it hits
            k=(end-z)/4
            for q in range(3): an=q*2.1+i; r=.15+.55*k; quadv((x+r*math.cos(an),y+r*math.sin(an),end+.5*k*(1-k)*3,end+.5*k*(1-k)*3+.16),.05,cam,Vs,Fs,1)
    for i in range(88):                                        # water off the edge of the umbrella
        a=2*math.pi*i/44; k=(t*1.25+SX[i,0])%1; r=R0+.06; e0=UE.matrix_basis@V((r*math.cos(a),r*math.sin(a),0)); low=(U.z-e0.z); z=e0.z-.1-18*k*k
        if SX[i,3]>.55+low*.5 or math.sin(a)*(1 if cam.y>U.y else -1)>.35: continue
        if z>0: quadv((e0.x,e0.y,z,z+1.0),.06,cam,Vs,Fs,1)
    for p,w,hd in ppl_w:
        if w<.15: continue
        for i in range(int(46*w)):                              # water running off hair, nose, shoulders
            a=2*math.pi*SX[i,1]; r=(1.62,1.62,2.75)[i%3]; z0=(14.3,13.2,10.8)[i%3]; k=(t*(.9+.5*SX[i,2])+SX[i,0])%1; z=p.z+z0-(5 if i%3<2 else 9)*k*k; quadv((p.x+r*math.cos(a),p.y+r*math.sin(a)*.95,z,z+.5),.045,cam,Vs,Fs,1)
    def ring(x,y,z,r,w): WAVES.append((x,y,r,min(1.,w*(5. if z<.055 else 3.2))))
    for i in range(210):                                       # rings where drops land, none in the dry patch
        q=t*1.7+SX[i,0]; n_=int(q); k=q-n_; rr=np.random.RandomState(i*977+n_); x=rr.uniform(-12.5,12.5); y=yw(max(0,(n_-SX[i,0])/1.7))+rr.uniform(-12,24)
        if math.hypot(x-U.x,y-U.y)>R0-.3: ring(x,y,.05,.12+.75*k,.07*(1-k)+.012)
    if t<3.4 and shotof(t)=='walk':                            # from the edge of the umbrella straight onto his head, all the way through the first picture
        e0=UE.matrix_basis@V((R0*.99,0,0))
        for i in range(34):
            k=(t*2.6+SX[i,0])%1; x=e0.x+.15+.75*SX[i,1]; y=e0.y+1.5*(SX[i,2]-.5); z=e0.z-.1-(e0.z-15.7)*k*k; quadv((x,y,z,z+.9),.055,cam,Vs,Fs,1)
            k=(t*2.6+SX[i,3])%1; a=2*math.pi*SX[i,1]; d_=.9+1.9*k; quadv((3.05+d_*math.cos(a),c0+d_*math.sin(a),15.5+2.6*k*(1-k)-.9*k,15.78+2.6*k*(1-k)-.9*k),.045,cam,Vs,Fs,1)
    if .8<t<1.75:                                              # the water the tilted umbrella lets go, onto his head
        for i in range(46):
            k=(t-.8-.35*SX[i,0])/.42
            if 0<k<1: x=e0.x+.1+.9*SX[i,1]; y=c0+.4+2.6*(SX[i,2]-.5); z=U.z-.6-(U.z-15.2)*k*k; quadv((x,y,z,z+1.3),.055,cam,Vs,Fs,1)
            k=(t-1.12-.4*SX[i,0])/.45
            if 0<k<1: a=2*math.pi*SX[i,3]; d_=1.2+2.6*k; quadv((3.05+d_*math.cos(a),c0+d_*math.sin(a),15.4+3.0*k*(1-k)-1.2*k,15.7+3.0*k*(1-k)-1.2*k),.05,cam,Vs,Fs,1)
    for x,y,t0 in FEET:                                        # every step: a ring and a little splash
        k=(t-t0)/.55
        if 0<k<1:
            ring(x,y,.06,.7+2.2*k,.2*(1-k)+.03)
            for q in range(7): a=q*.9+x; quadv((x+(.7+1.3*k)*math.cos(a),y+(.7+1.3*k)*math.sin(a),3.4*k*(1-k),3.4*k*(1-k)+.28),.05,cam,Vs,Fs,1)
    for i,(x,y) in enumerate(DRIP):
        k=(t*.9+SX[i,1])%1; z=12.2-12.2*k*k; quadv((x,y,z,z+.7),.05,cam,Vs,Fs,1)
    RN=mesh('rain',Vs,Fs,[rainm],smooth=False); at_=RN.data.attributes.new('st','FLOAT','POINT'); at_.data.foreach_set('value',ALF); RN.visible_shadow=False; waves(c0)
# ---- FINISH: real surfaces on the same shapes
def tc(k,w='Object',sc=(1,1,1)): return k.n('ShaderNodeMapping',{'Vector':k.n('ShaderNodeTexCoord').outputs[w],'Scale':sc}).outputs[0]
def nz(k,v,sc,d=3.): return k.n('ShaderNodeTexNoise',{'Vector':v,'Scale':sc,'Detail':d}).outputs[0]
def knit(m,ribs=30.,rows=2.6,st=.55,sheen=.35):                # rows of stitches round the body, loose fibres on top
    k=N(m); x=k.n('ShaderNodeSeparateXYZ',{0:tc(k)}); a=k.math('MULTIPLY',k.math('ARCTAN2',x.outputs[1],x.outputs[0]),ribs); z=k.math('MULTIPLY',x.outputs[2],rows*2*math.pi)
    z2=k.math('ADD',z,k.math('MULTIPLY',k.math('ABSOLUTE',k.math('SINE',a)),2.2)); h=k.math('MULTIPLY',k.math('ABSOLUTE',k.math('SINE',a)),k.math('ADD',.62,k.math('MULTIPLY',k.math('SINE',z2),.38))); h=k.math('ADD',h,k.math('MULTIPLY',nz(k,tc(k),9.,4.),.35)); k.bump(h,st,.055); k.b.inputs['Sheen Weight'].default_value=sheen; k.b.inputs['Sheen Roughness'].default_value=.45
def felt(m,st=.4,sheen=.4): k=N(m); k.bump(k.math('ADD',nz(k,tc(k),14.,5.),k.math('MULTIPLY',nz(k,tc(k),2.2,2.),.6)),st,.05); k.b.inputs['Sheen Weight'].default_value=sheen; k.b.inputs['Sheen Roughness'].default_value=.5
def strands(m,st=.55): k=N(m); k.bump(nz(k,tc(k,sc=(13,13,1.1)),2.0,4.),st,.05); k.b.inputs['Specular IOR Level'].default_value=.6
exec(compile(open(RB+'/story_clean_body.py').read().replace('else .07','else .17').replace('k=sum(len(v) for v in Vs); Vs.append(c)','c=drape(p,c) if o is p.body else c; k=sum(len(v) for v in Vs); Vs.append(c)'),'story_clean_body.py','exec'))
exec(compile('def arm_to2'+open(RB+'/story_rain_body.py').read().split('def arm_to2')[1],'story_rain_body.py','exec'))
_hi=Hand.__init__
def _h2(s,par,r,m): _hi(s,par,r*1.22,m)
Hand.__init__=_h2
GP.skin_=HE.skin_=skin; onepiece(GP,'g',coatG,30,2.6); onepiece(HE,'h',coatH,30,2.6)
coatG2=coatG.copy(); LV['coatG2']=next(n for n in coatG2.node_tree.nodes if n.type=='VALUE').outputs[0]; knit(coatG2,16.,2.6,.5)
for o in [o for o in GP.E.children if o.name.split('.')[0] in('collar','cuff')]: o.data.materials.clear(); o.data.materials.append(coatG2)
knit2(coatG); felt(coatH); felt(trG,.3,.2); felt(trH,.3,.2); knit(scarf,16.,2.2,.7,.5); strands(white); strands(brown); brown.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.18
for m in (skin,): k=N(m); k.bump(nz(k,tc(k),26.,3.),.10,.02); k.b.inputs['Subsurface Weight'].default_value=.18; k.b.inputs['Subsurface Radius'].default_value=(.35,.12,.06); k.b.inputs['Roughness'].default_value=.42; k.b.inputs['Coat Weight'].default_value=.12
for c_,st_ in zip(COAT,(.14,.09)):                              # soft folds
    t_=bpy.data.textures.new('fold','CLOUDS'); t_.noise_scale=1.5; d_=c_.modifiers.new('f','DISPLACE'); d_.texture=t_; d_.strength=st_; d_.mid_level=.5; c_.modifiers['s'].levels=2
# her coat: buttons, a seam, pockets. His jumper: a ribbed hem
but=mat('but',(.16,.06,.035),.3,coat=.5)
def onbody(o_,x,z,w,ysc=1.02,R=2.10): return V((x,ysc*math.sqrt(max(0,(R*w)**2-x*x)),z))
for z_ in (6.6,8.1,9.6): q=ball('button',.17,onbody(0,.38,z_,.86),(1,.45,1),but,COAT[1],20)
tube('seam',[onbody(0,.02,z_,.86)+V((0,.03,0)) for z_ in np.linspace(5.4,10.6,16)],.035,coatH,8).parent=COAT[1]
for sg in (-1,1): limb('pocket',[onbody(0,sg*(.55+.75*u),7.0,.86)+V((0,.02,-.10*u)) for u in np.linspace(0,1,8)],.10,coatH,COAT[1])
limb('hem',[(2.0*1.06*.93*math.cos(a),2.0*1.06*.93*math.sin(a),5.52) for a in np.linspace(0,2*math.pi,60)],.20,coatG2,COAT[0])
# the umbrella: woven cloth that lets light through, ribs, stretchers, a crook, beads of water
for m in (yel,yel2):
    k=N(m); v_=tc(k); k.bump(k.math('ADD',k.math('SINE',k.math('MULTIPLY',k.n('ShaderNodeSeparateXYZ',{0:v_}).outputs[0],70.)),k.math('SINE',k.math('MULTIPLY',k.n('ShaderNodeSeparateXYZ',{0:v_}).outputs[1],70.))),.06,.01); col=m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value; t2=k.n('ShaderNodeBsdfTranslucent',{0:tuple(col)}); mx=k.n('ShaderNodeMixShader',{0:.45}); k.l(k.b.outputs[0],mx.inputs[1]); k.l(t2.outputs[0],mx.inputs[2]); k.l(mx.outputs[0],k.t.nodes['Material Output'].inputs[0]); k.b.inputs['Emission Strength'].default_value=.10; k.b.inputs['Roughness'].default_value=.38; k.b.inputs['Coat Weight'].default_value=.25
def can(a_,u): th=u*1.35; r_=R0*math.sin(th)/math.sin(1.35); r_*=1-.10*u**3*abs(math.sin(4*a_)); return V((r_*math.cos(a_),r_*math.sin(a_),3.1*(math.cos(th)-math.cos(1.35))/(1-math.cos(1.35))+.35*u**4*abs(math.sin(4*a_))))
rib=mat('rib',(.55,.55,.53),.25,1.)
for i in range(8):
    a_=i*math.pi/4; tube('rib',[can(a_,u)+V((0,0,-.07)) for u in np.linspace(.03,1.0,14)],.040,rib,8).parent=UE; tube('str',[(0,0,1.1),can(a_,.52)+V((0,0,-.10))],.034,rib,8).parent=UE; ball('tipb',.09,can(a_,1.0),(1,1,1),rib,UE,12)
q=lathe('runner',[(0,.85),(.24,.85),(.24,1.25),(0,1.25)],m=rib,seg=24); q.parent=UE
bead=mat('bead',(.95,.98,1.),.03,trans=1.,ior=1.33); rb=np.random.RandomState(5); bV=[];bF=[]
bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=1); q=bpy.context.object; v0=[v.co.copy() for v in q.data.vertices]; f0=[tuple(p.vertices) for p in q.data.polygons]; bpy.data.objects.remove(q)
for i in range(420):
    a_=rb.uniform(0,2*math.pi); u=rb.uniform(.12,.99)**.6; p_=can(a_,u); n_=V((p_.x*.5,p_.y*.5,1.6)).normalized(); r_=rb.uniform(.03,.085); qn=V((0,0,1)).rotation_difference(n_); k0=len(bV); bV+=[p_+n_*.03+qn@V((v.x*r_,v.y*r_,v.z*r_*.6)) for v in v0]; bF+=[tuple(k0+j for j in f) for f in f0]
q=mesh('beads',bV,bF,[bead]); q.parent=UE; q.visible_shadow=q.visible_diffuse=q.visible_transmission=q.visible_glossy=False
# the wet ground: a thin sheet of water whose rings are real waves, drawn new for every picture
GW=56.; GN=1400; gk=N(gm); gimg=bpy.data.images.new('waves',GN,GN,float_buffer=True,is_data=True); gmp=gk.n('ShaderNodeMapping',{'Vector':gk.n('ShaderNodeTexCoord').outputs['Object']}); GMAP=gmp; gt=gk.n('ShaderNodeTexImage',{'Vector':gmp.outputs[0]},image=gimg,extension='EXTEND'); gmp.inputs['Scale'].default_value=(1/GW,1/GW,1)
b_=gk.n('ShaderNodeBump',{'Height':gt.outputs[0],'Strength':.9,'Distance':.30}); gk.l(b_.outputs[0],gk.b.inputs['Normal']); gk.b.inputs['Roughness'].default_value=.07; gk.b.inputs['Specular IOR Level'].default_value=.65
WAVES=[]
def waves(c0):
    H_=np.zeros((GN,GN),'f'); px=GW/GN; x0=-GW/2; y0=c0+8-GW/2
    for x,y,rr_,amp in WAVES:
        ix,iy=(x-x0)/px,(y-y0)/px; R_p=int((rr_+.9)/px)+1; ax,bx_=max(0,int(ix)-R_p),min(GN,int(ix)+R_p); ay,by=max(0,int(iy)-R_p),min(GN,int(iy)+R_p)
        if ax>=bx_ or ay>=by: continue
        X=(np.arange(ax,bx_)-ix)*px; Y=(np.arange(ay,by)-iy)*px; D=np.sqrt(X[None]**2+Y[:,None]**2)-rr_; H_[ay:by,ax:bx_]+=amp*np.exp(-(D/.30)**2)*np.cos(D*9.5)
    out=np.ones((GN,GN,4),'f'); out[...,0]=out[...,1]=out[...,2]=H_; gimg.pixels.foreach_set(out.ravel()); gimg.update(); GMAP.inputs['Location'].default_value=(.5,.5-(c0+8)/GW,0); WAVES.clear()
# rain: each streak fades at both ends
rk=N(rainm); fa=rk.n('ShaderNodeAttribute',attribute_name='st'); rk.l(rk.math('MULTIPLY',fa.outputs['Fac'],.62),rk.b.inputs['Alpha'])
# ---- time
A,B,C,D_,E_,F_1,F_2,G_,DUR=0,3.4,5.2,7.2,10.4,11.8,14.4,16.2,18.7
STOP=5.7; SP=7.5
def yw(t): return SP*(t if t<STOP-.8 else STOP-.8+.8*(lin(t,STOP-.8,STOP)-.5*lin(t,STOP-.8,STOP)**2)) if t<G_ else Y1+SP*(t-G_)
Y1=SP*(STOP-.8+.4)
def shotof(t): return next(n for n,b in (('walk',B),('his',C),('her',D_),('turn',E_),('caught',F_1),('arms',F_2),('hug',G_),('away',99)) if t<b)
CAM=camera(35)
def loc(p,w): return Euler(p.E.rotation_euler).to_matrix().inverted()@(V(w)-p.E.location)/p.E.scale.x
FEET=[]
for p0,ofs in ((3.05,0),(-3.0,.6)):
    n_=0
    while True:
        tt=(math.pi*n_-ofs)/7.2
        if tt>DUR: break
        if 0<=tt<STOP-.3 or tt>G_: FEET.append(((p0 if tt<G_ else (1.95 if p0>0 else -1.45))+(.9 if n_%2 else -.9),yw(tt)+1.9,tt))
        n_+=1
ppl_w=[]
def wetm(m,dry,wet,k): b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*[mix(a,c,k) for a,c in zip(dry,wet)],1); b.inputs['Roughness'].default_value=mix(.95,.32,k)
def swing(t):                                                  # how hard the body has just been moved, felt a little later and dying away
    def jerk(a,b,amp): return amp*math.exp(-2.6*(t-b))*math.sin((t-b)*7.5) if t>b else 0
    return jerk(STOP-.6,STOP-.15,-13)+jerk(11.9,12.25,12)+jerk(14.5,15.1,9)
def pose(t):
    global ppl_w
    sh=shotof(t); y=yw(t); mv=1-ss(t,STOP-.6,STOP)+(t>=G_); ph=t*7.2; mvU=ss(t,8.0,9.9); hug=ss(t,14.6,15.4)
    gx=mix(3.05,1.95,hug); hx=mix(-3.0-2.35*ss(t,11.85,12.3),-1.45,hug); bob=.16*abs(math.sin(ph))*mv
    GP.E.location=(gx,y,bob); HE.E.location=(hx,y-.1,.16*abs(math.sin(ph+.6))*mv); GP.walk(ph,24*mv); HE.walk(ph+.6,24*mv)
    gr=[0,1.8*math.sin(ph)*mv,0]; hr=[0,1.8*math.sin(ph+.6)*mv,0]; G=[0,0,0]; Hh=[0,0,0]                    # body roll; head (pitch up, roll, yaw)
    wetG=1-.75*ss(t,9.3,12); wetH=ss(t,9.0,10.6)
    # the umbrella: over her, over him, in the middle
    sway=.18*math.sin(t*3.6)*mv; U=V((mix(mix(mix(-2.1,-2.9,ss(t,.45,1.0)),3.25,mvU),.05,hug)+sway,y+.5,mix(mix(17.0,17.3,mvU),16.9,hug)+.9*math.sin(math.pi*mvU)+.1*math.sin(ph*2)*mv)); hd=V((mix(mix(mix(.30,.42,ss(t,.45,1.0)),.30,mvU),.15,hug),y+mix(2.55,2.35,hug),mix(11.0,11.2,mvU)))
    if sh=='hug': hd.x+=.30*ss(t,14.5,15.1); hd.y+=.35*ss(t,14.5,15.1)
    mood(GP,'open','smile',4,.02); mood(HE,'open','smile')
    if sh=='her': U.x=-2.9; hd.x=1.5
    if sh=='arms': U.x=3.5; hd.x=.0; U.z+=.8
    if sh=='caught': hd.x=-.5; U.x=3.3
    if sh=='walk':
        sk=ss(t,1.05,1.25)*(1-ss(t,2.0,2.2)); lk=1-ss(t,2.2,2.7); G=[3-8*sk,0,6+20*math.sin((t-1.1)*16)*sk+12*lk]; mood(GP,'shut' if 1.05<t<1.95 else 'smile','beam',-3,.07); Hh=[2,0,-6-42*ss(t,2.7,3.2)]
    elif sh=='his': k=ss(t,3.75,4.1)*(1-ss(t,4.6,4.9)); G=[2+20*k,0,mix(34,8,k)]; Hh=[2,0,-58]; mood(GP,'shut' if .5<k else 'smile','beam',0,.06)
    elif sh=='her':
        up=ss(t,5.85,6.1)*(1-ss(t,6.45,6.7)); Hh=[mix(3,26,up),0,mix(-40,-14,up)]; to=ss(t,6.6,6.8); mood(HE,'open','small' if t>6.7 else 'flat',mix(6,20,ss(t,5.5,5.7)),.05); G=[2,0,30]
    elif sh=='turn':
        k=ss(t,8.3,8.8)*(1-ss(t,9.9,10.2)); G=[mix(2,20,k),0,mix(34,6,k)+22*ss(t,10.0,10.3)]; mood(GP,'open','oh' if t>8.5 else 'smile',mix(4,14,ss(t,8.2,8.5)),.10*ss(t,8.2,8.5)); q=ss(t,9.95,10.15); Hh=[mix(4,10,k),0,mix(-36,-26,k)]; mood(HE,'shut' if t>9.9 else 'open','smile',8)
    elif sh=='caught':
        k=1-ss(t,10.9,11.15); G=[mix(2,24,k),0,mix(26,6,k)]; mood(GP,'open','oh',14,.12); Hh=[4,0,-36]; mood(HE,'open','smile')
    elif sh=='arms':
        u=ss(t,11.9,12.3); Hh=[mix(2,20,u)+3*math.sin(t*9)*u,4*math.sin(t*5)*u,-14+10*math.sin(t*3)*u]; hr=[-4*u,4*math.sin(t*5)*u,8*math.sin(t*2.6)*u]; HE.E.location.z+=.45*abs(math.sin(t*6.2))*u; mood(HE,'smile','laugh',4,.06); l=ss(t,13.2,13.4); G=[4,0,42]; mood(GP,'smile' if l>.5 else 'open','laugh' if l>.5 else 'oh',10,.1)
    elif sh=='hug':
        j=.10*abs(math.sin(t*9)); gr=[0,4*hug,26*hug]; hr=[0,-6*hug,-12*hug]; G=[2+3*math.sin(t*9),8*hug,8]; Hh=[2+3*math.sin(t*9+1),-14*hug,-20]; mood(GP,'smile','laugh',6,.05); mood(HE,'smile','laugh',6,.05); GP.E.location.z+=j*.5
    else: gr=[0,3,0]; hr=[0,-4,0]; G=[2,8,16]; Hh=[2,-12,-10]; mood(GP,'smile','laugh'); mood(HE,'smile','laugh')
    GP.E.rotation_euler=[rad(a) for a in gr]; HE.E.rotation_euler=[rad(a) for a in hr]; GP.H.rotation_euler=[rad(a) for a in G]; HE.H.rotation_euler=[rad(a) for a in Hh]; bpy.context.view_layer.update()
    lag=ph-.9; sw2=swing(t); hop=math.sin(t*6.2-1.0)*ss(t,11.9,12.3)*(1-ss(t,14.1,14.5))
    SCE.rotation_euler=(rad(8*math.sin(2*lag)*mv-sw2+14*max(0,hop)+4*math.sin(t*2)),rad(7*math.sin(lag)*mv+.5*sw2),0); HAIR.rotation_euler=(rad(3*math.sin(2*lag)*mv-.5*sw2+6*hop-.85*max(0,Hh[0])),rad(4*math.sin(lag)*mv+.3*sw2),0)
    for o,la in zip(COAT,(0,.6)):
        a=rad(2.2*math.sin(lag+la)*mv+.18*sw2+(3*hop if la else 0)); b=rad(2.0*math.sin(2*(lag+la))*mv-.15*sw2); M=Euler((b,a,0)).to_matrix(); o.rotation_euler=(b,a,0); c_=V((0,0,11.5)); o.location=c_-M@c_
    street(t)
    # hands: his on the handle from the first picture on
    GP.R.pole=V((.55,-1.,-.1)).lerp(V((.9,1.0,-.75)),ss(t,14.3,14.9)) if sh=='hug' else V((.55,-1.,-.1)); SHH=lambda: HE.E.location+Euler(HE.E.rotation_euler).to_matrix()@V((-1.50,-.42,10.95) if sh=='away' else (-1.62,.42,10.95))*.95
    HAIR.scale=(1.1,1.12,1.) if sh=='away' else (1,1,1); GP.R.len=2.62 if sh=='hug' else 2.42; GP.L.hdir=None; GP.L.len=mix(2.42,2.80,ss(t,14.5,15.1)); GP.L.pole=V((-.55,-1.,-.1)).lerp(V((0,-1.,.75 if sh!='away' else .15)),ss(t,14.5,15.1)); fist=(0,1,0); sw=.9*math.sin(ph)*mv
    GP.L.to(loc(GP,hd),(0,.5,-1.0),'fist'); tR=V((2.15,.7+sw,6.5)); GP.R.to(tR,(.5,-.2,0),'rest')
    tk=ss(t,7.35,7.95)*(1-ss(t,10.7,11.2)); ar=ss(t,11.85,12.45)*(1-ss(t,14.3,14.9)); restR=V((1.8,.7-sw,6.6)); restL=V((-1.8,.7+sw,6.6))
    hw=loc(HE,hd+V((-.15,.25,1.35))); wv=.35*math.sin(t*6.2); fwd=1.7*math.sin(math.pi*min(1,max(0,ar)))          # they come up in front of her, palms open to the rain
    gk2=ss(t,14.5,15.2); rr=restR.lerp(hw,tk).lerp(V((1.55,.75,6.5)),gk2); hs='fist' if .55<tk else 'rest' if gk2>.15 else 'open' if ar>.02 or tk>.1 else 'rest'
    up=V((3.15,1.3,14.0+wv)); ul=V((-3.15,1.3,13.7-wv)); HE.R.to(rr.lerp(up,ar)+V((.9*fwd,.5*fwd,0)),(.3,0,-.3),hs,V((0,1,0)).lerp(V((-1,.25,0)),ar),V((3.0,.5,10.6)),ar); HE.L.to(restL.lerp(ul,ar)+V((-.9*fwd,.5*fwd,0)),(-.3,0,0),'open' if ar>.02 else 'rest',V((0,1,0)).lerp(V((1,.25,0)),ar),V((-3.0,.5,10.4)),ar)
    if sh=='hug':
        k=ss(t,14.5,15.1); GP.R.to(loc(GP,hd),(.9,.9,-1.3),'fist'); GP.L.hdir=V((-1,0,0)).lerp(V((.22,.55,-.80)),k); GP.L.to(V((-2.0,-.4,8.2)).lerp(loc(GP,SHH()),k)+V((0,-2.2*math.sin(math.pi*k),0)),(0,0,0),'rest',(1,.75,.15))
    if sh=='away': GP.R.to(loc(GP,V((.15,y+2.2,12.9))),(.9,.9,-1.),'fist'); GP.L.hdir=V((-.42,.62,-.66)); GP.L.to(loc(GP,SHH()),(0,0,0),'rest',(.2,.3,1)); HE.R.to(V((1.55,.7+.5*sw,6.5)),(0,0,0),'rest'); hd=V((.15,y+2.2,12.9))
    grow(GP); grow(HE)
    UE.location=U; U.y=y+1.5; U.z+=.5; UE.location=U; ax=(U-hd).normalized(); UE.rotation_quaternion=V((0,0,1)).rotation_difference(ax); top=U+ax*2.95; line(SHF,hd-ax*.6,top); line(GRP,hd-ax*1.9,hd+ax*.9); GRB.location=hd-ax*1.9
    LV['coatG2'].default_value=LV['coatG'].default_value=mix(13.2,3.5,lin(t,0,3.0)**.9); LV['coatH'].default_value=mix(15.5,.6,lin(t,8.7,11.0)**.9); wetm(white,(.78,.77,.74),(.36,.39,.41),.35+.55*ss(t,1.1,1.9)); wetm(brown,(.12,.050,.022),(.060,.026,.013),ss(t,8.8,9.5)); brown.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.55
    ppl_w=[(GP.E.location.copy(),wetG*(1-hug*.5),0),(HE.E.location.copy(),wetH*(1-hug*.5),0)]
    # ---- the camera of each picture
    c=V((0,y,0)); L=35; lean=0
    if sh=='walk': p=c+V((-.6+.25*math.sin(t*1.3),32-1.2*lin(t,0,3.4),12.4)); q=c+V((-.1,0,12.3)); L=34
    elif sh=='his': p=c+V((-3.4,13.5,14.9)); q=c+V((2.5,0,14.5)); L=42
    elif sh=='her': z=ss(t,5.2,7.2); p=c+V((1.4,mix(16.0,13.4,z),13.6)); q=c+V((-2.6,0,mix(14.6,14.3,z))); L=44
    elif sh=='turn': p=c+V((0,31,11.6)); q=c+V((0,0,14.4)); L=37
    elif sh=='caught': p=c+V((1.6,15.5,12.9)); q=c+V((2.3,0,14.8)); L=42
    elif sh=='arms': z=lin(t,11.8,14.2); p=c+V((-1.2,mix(31,29.5,z),5.2)); q=c+V((-.5,0,13.3)); L=31
    elif sh=='hug': z=ss(t,14.2,16); p=c+V((.4,mix(27,24.5,z),12.0)); q=c+V((mix(-1.3,.1,ss(t,14.5,15.3)),0,14.0)); L=mix(34,37,ss(t,14.5,15.5))
    else: p=V((1.0,Y1-20,10.5)); q=V((0,Y1+30,12.9)); L=36
    CAM.data.lens=L; aim(CAM,p,q); D_f=CAM.data.dof; D_f.use_dof=sh in('his','her','caught'); D_f.focus_distance=(V((gx if sh!='her' else hx,y+1.3,14))-p).length; D_f.aperture_fstop=L/1000/.15; rain(t,p,y,U,[GP.E.location,HE.E.location]); W.inputs[1].default_value=.36
RIM=area('rimf',(0,0,0),(0,0,1),14,9000,(.62,.78,1.)); KEYL=area('key',(0,0,0),(0,0,0),20,4300,(1.,.93,.86)); KEYL.visible_glossy=RIM.visible_glossy=False
FNT=lambda z:(lambda f:(f.set_variation_by_axes([700]),f)[1])(ImageFont.truetype(HERE+'CormorantGaramond_wght.ttf',int(z)))
LINES=[(-1,3.3,('Grandpa always says','he likes the rain.')),(12.05,14.35,('“So do I.”',))]
def finish(path,t):
    im=Image.open(path).convert('RGB'); w,h=im.size; k=w/1080; A_=np.asarray(im,'f')/255
    gl_=np.asarray(im.resize((w//4,h//4)).filter(ImageFilter.GaussianBlur(9*k)).resize((w,h)),'f')/255; A_=1-(1-A_)*(1-.10*gl_**2)                     # a little bloom
    yy,xx=np.mgrid[0:h,0:w]; vg=((xx/w-.5)**2*1.1+(yy/h-.5)**2); A_=A_*(1-.34*vg[...,None]); A_=A_+np.random.RandomState(int(t*24)).normal(0,.008,(h,w,1)).astype('f')
    for a,b,ls in LINES:
        o=ss(t,a,a+.3)*(1-ss(t,b-.25,b))
        if o<=0: continue
        m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m); [d.text((540*k,(262+i*104)*k),l,font=FNT((104 if len(ls)>1 else 124)*k),fill=255,anchor='mm') for i,l in enumerate(ls)]
        q=np.minimum(1,np.asarray(m.filter(ImageFilter.GaussianBlur(36*k)),'f')[...,None]/255*2.2)*.6*o; A_=A_+(np.array((.03,.07,.11))-A_)*q; q=np.asarray(m,'f')[...,None]/255*o; A_=A_+(np.array((1,.96,.86))-A_)*q
    Image.fromarray((np.clip(A_,0,1)*255+.5).astype('uint8')).save(path)
def shot(t,path,spp):
    pose(t); y=yw(t); back=shotof(t)=='away'; aim(RIM,V((-15,y+(-16 if not back else 16),24)),V((0,y,11))); KEYL.data.energy=4300*(.16 if back else 1.); aim(KEYL,V((6,y+(26 if not back else -16),30)),V((0,y,11))); S.cycles.samples=spp; S.render.filepath=path; bpy.ops.render.render(write_still=True); finish(path,t)
if os.environ.get('TH'): S.render.threads_mode='FIXED'; S.render.threads=int(os.environ['TH'])
if __name__=='__main__' and len(sys.argv)>2:
    a=sys.argv[1:]
    if a[0]=='stills':
        for t in a[1].split(','): t0=time.time(); shot(round(float(t)*FPS)/FPS,f'{OUT}/s_{float(t):05.2f}.png',int(a[2])); print('FRAME',t,round(time.time()-t0,1),flush=True)
    else:
        p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); st_=int(os.environ.get('BL_STEP','1')); o=f'{OUT}/fr_story_rain'; os.makedirs(o,exist_ok=True)
        for f in range(int(a[1])+p*st_,int(a[2]),m*st_): q=time.time(); shot(f/FPS,f'{o}/f{f:04d}.png',int(a[3])); print('FR',f,round(time.time()-q,1),flush=True)
