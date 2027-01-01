# "My sister steals my first bite" (One Last Thing): two children, one bowl of soup, one plain colour. Everything is driven by t (seconds), so any picture renders alone.
#   python scripts/blender/story_bite.py stills 1.0,4.5 <samples>                 -> $BL_OUT/s_<t>.png
#   python scripts/blender/story_bite.py anim 0 <frames> <samples> [part parts]   -> $BL_OUT/fr_story_bite/f%04d.png   436 frames
# The words are drawn into the pictures. story_clean_body.py gives the one-piece jumpers, elbows and hands.
import sys, os, math, time, random
RB=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, RB)
from lib import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT=os.environ.get('BL_OUT','/tmp/w'); os.makedirs(OUT,exist_ok=True); TEX=OUT; HERE=RB+'/story_papa/'
S=reset(); S.cycles.max_bounces=3; S.render.use_persistent_data=False; S.view_settings.exposure=.25
def ss(t,a,b): u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def lin(t,a,b): return min(1,max(0,(t-a)/(b-a)))
mix=lambda a,b,u:a+(b-a)*u
V=Vector; rad=math.radians
def noise(m,*a,**k): return m
def cloth(name,col,sc=30.,st=.35): return mat(name,col,.95)
src=open(HERE+'people.py').read(); brass=mat('brass',(.7,.5,.2),.3,1.)
i0=src.index('skinP = mat'); exec(src[:i0]); j0=src.index('def shoes('); k0=src.index('class Sit:'); l0=src.index('class Stand:'); m0=src.index('PF = dict'); exec(src[j0:k0]); exec(src[l0:m0])
S.cycles.transparent_max_bounces=48; FPS=24
# ---- one plain ground, one plain colour
BG=(.88,.53,.32); W=S.world.node_tree.nodes['Background']; W.inputs[0].default_value=(.90,.84,.78,1); W.inputs[1].default_value=.72
nt=S.world.node_tree; lp=nt.nodes.new('ShaderNodeLightPath'); b2=nt.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value=(*BG,1); ms=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lp.outputs['Is Camera Ray'],ms.inputs[0]); nt.links.new(W.outputs[0],ms.inputs[1]); nt.links.new(b2.outputs[0],ms.inputs[2]); nt.links.new(ms.outputs[0],nt.nodes['World Output'].inputs[0])
TZ=8.; tab=mat('tab',(.80,.74,.66),.6); o=rbox('table',60,7.2,9,.5,tab,.35,8); o.location=(0,5.2,TZ-9)
# ---- the two of them
skin=mat('skin',(.46,.235,.135),.55); skinS=mat('skinS',(.46,.235,.135),.55); hairm=mat('hairm',(.035,.016,.010),.5); redm=mat('mouth',(.16,.02,.02),.6); teeth=mat('teeth',(.85,.82,.76),.5); dark=mat('dk',(.05,.07,.10),.9); boot=mat('boot',(.05,.03,.02),.6)
topB=mat('topB',(.50,.31,.10),.95); topS=mat('topS',(.15,.25,.42),.95); tie=mat('tie',(.80,.74,.60),.8); tong=mat('tong',(.86,.34,.32),.45); wat=mat('wat',(.6,.82,.95),.08,emit=.12,ecol=(.8,.92,1.))
_ai=Arm.__init__
def _arm(s,par,sh,r,m,skin_): _ai(s,par,sh,r,m,skin_); s.r_=r
Arm.__init__=_arm
BO=Stand('boy',topB,dark,boot,skin,hairm,.92,.80,r=1.86,back=1.75,front=.72); SI=Stand('sis',topS,dark,boot,skinS,hairm,.86,1.0,r=1.55,back=2.0,front=.84)
for i_,(x,y,a) in enumerate(((-.30,.15,1),(.0,.22,1),(.25,.05,1))): limb('tuft',bow((x,y,1.02),(x+.28,y+.05,1.30),(-.08,0,.06)),(.15,.035),hairm,BO.H)
TAIL=[]
for sg in (-1,1):
    e=empty('tail',SI.H); e.location=(sg*1.02,-.25,.38); ball('tie',.20,(0,0,0),(1,1,1),tie,e,20); ps=np.array([(sg*.10,0,0),(sg*.45,-.02,.02),(sg*.68,-.05,-.35),(sg*.66,-.06,-.95),(sg*.50,-.06,-1.35)]); uu=np.linspace(0,4,26); w_=np.ones(5)/5; sm=lambda v: np.convolve(np.pad(np.interp(uu,range(5),v),2,mode='edge'),w_,'valid'); q=limb('pony',[tuple(c) for c in np.stack([sm(ps[:,i]) for i in range(3)],1)],1.,hairm,e); q.data.splines[0].points.foreach_set('radius',[float(c) for c in sm([.16,.36,.44,.33,.04])]); TAIL.append(e)
for p,z in ((BO,-.56),(SI,-.56)):
    F=p.F; F.lg=ball('laugh',.30,(0,.86,z),(1.1,.42,.78),redm,p.H,24); F.te=ball('teeth',.22,(0,.935,z+.10),(1.15,.35,.35),teeth,p.H,24); F.oo=ball('oh',.15,(0,.93,z-.02),(1.,.35,1.05),redm,p.H,20); F.to=ball('tongue',.17,(0,1.05,z-.13),(1.15,1.7,.5),tong,p.H,24)
    for b in F.brow: b.data.bevel_depth=.05
[(h.data.materials.clear(),h.data.materials.append(skin)) for h in (SI.R.h,SI.L.h)]
F=SI.F; F.tear=[ball('tear',.062,(sg*.50,.925,-.20),(1,.6,1.25),wat,SI.H,20) for sg in (-1,1)]; F.cheek=[ball('puff',.50,(sg*.44,.50,-.38),(1,.75,.9),skinS,SI.H,40) for sg in (-1,1)]
F.sq=[]                                                        # eyes squeezed shut: > <
for sg in (-1,1): q=tube('sq',[(sg*.56,.90,.10),(sg*.25,.975,-.02),(sg*.56,.90,-.14)],.034,eye,10); q.parent=SI.H; F.sq.append(q)
def tilt(F,ang,up=0.):
    for o,sg in zip(F.brow,(-1,1)): c=V((sg*.37,.93,.36)); M=Euler((0,rad(ang*sg),0)).to_matrix(); o.rotation_euler=(0,rad(ang*sg),0); o.location=c-M@c+V((0,-.03,up))
def mood(p,eyes='open',mouth='smile',brow=0.,up=0.,cheek=0.):
    F=p.F
    for k,L in (('open',F.eyes),('smile',F.smile),('shut',F.shut),('sq',getattr(F,'sq',[]))):
        for o in L: o.hide_render=k!=eyes
    F.mouth.hide_render=mouth not in('smile','small','flat','cross','wave'); F.mouth.scale={'smile':(1.35,1,1),'small':(.9,1,.8),'cross':(1.,1,-1.2)}.get(mouth,(.8,1,.1)); F.mouth.location.z={'smile':0.,'small':-.1,'cross':-1.30}.get(mouth,-.5); F.mouth.location.y=.03 if mouth=='cross' else 0
    F.lg.hide_render=mouth not in('laugh','tongue'); F.te.hide_render=mouth!='laugh'; F.oo.hide_render=mouth not in('oh','blow'); F.oo.scale=(1,.35,1.05) if mouth=='oh' else (.85,.6,.8); F.to.hide_render=mouth!='tongue'; tilt(F,brow,up)
    if p is SI:
        if mouth=='oh' and 6.6<NOW<8.6: F.oo.scale=(1.35,.4,1.6)
        for o in F.cheek: o.hide_render=cheek<.05; o.scale=(.9*max(cheek,.05),.75*max(cheek,.05),.85*max(cheek,.05))
# ---- bowl, soup, spoon
BX,BY=-.35,5.0; cream=mat('bowl',(.80,.77,.68),.35,coat=.4); soup=mat('soup',(.80,.09,.012),.22,emit=.22,ecol=(.95,.12,.01)); metal=mat('metal',(.75,.74,.70),.28,1.)
BOW=empty('bowlE'); BOW.location=(BX,BY,TZ); q=lathe('bowl',[(0,.25),(.9,.25),(.95,0),(1.15,0),(1.2,.3),(1.95,.85),(2.35,1.75),(2.38,1.95),(2.25,1.95),(2.15,1.75),(1.7,.95),(0,.6)],m=cream,seg=96,sharp=60); q.parent=BOW; q.modifiers.new('u','SUBSURF').render_levels=2
q=lathe('soup',[(0,1.74),(2.13,1.74),(2.0,1.30),(0,1.3)],m=soup,seg=96,sharp=60); q.parent=BOW
SPN=empty('spoon'); SPN.rotation_mode='QUATERNION'; ball('sbowl',.46,(0,0,0),(1.,.8,.34),metal,SPN,32); LOAD=ball('sload',.38,(0,0,.10),(1.,.78,.42),soup,SPN,32)
tube('shank',[(.30,0,.02),(.8,0,.16),(1.9,0,.20),(3.9,0,.16)],.115,metal,12).parent=SPN                # handle along +x
HL=3.3
def spoon(T,d): SPN.location=T; d=V(d).normalized(); x=d; z=(V((0,0,1))-x*x.z); z=z.normalized() if z.length>.05 else V((0,1,0)); y=z.cross(x); SPN.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion(); return V(T)+d*GRIP()
# ---- steam: soft round puffs that face the camera, each with its own strength
pm=bpy.data.materials.new('steam'); pm.use_nodes=True; nt=pm.node_tree; nt.nodes.clear(); N_=lambda t,**k:(lambda x:([setattr(x,a,b) for a,b in k.items()],x)[1])(nt.nodes.new(t)); uv=N_('ShaderNodeUVMap'); ln=N_('ShaderNodeVectorMath',operation='DISTANCE'); ln.inputs[1].default_value=(.5,.5,0); nt.links.new(uv.outputs[0],ln.inputs[0]); mr=N_('ShaderNodeMapRange',interpolation_type='SMOOTHERSTEP'); nt.links.new(ln.outputs['Value'],mr.inputs[0]); [setattr(mr.inputs[i],'default_value',v) for i,v in ((1,.5),(2,0.),(3,0.),(4,1.))]
at=N_('ShaderNodeAttribute',attribute_name='st'); mu=N_('ShaderNodeMath',operation='MULTIPLY'); nt.links.new(mr.outputs[0],mu.inputs[0]); nt.links.new(at.outputs['Fac'],mu.inputs[1]); em=N_('ShaderNodeEmission'); em.inputs[0].default_value=(1,.985,.95,1); em.inputs[1].default_value=1.15; tr=N_('ShaderNodeBsdfTransparent'); mx=N_('ShaderNodeMixShader'); nt.links.new(mu.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],N_('ShaderNodeOutputMaterial').inputs[0])
ST=None
def puffs(P,cam,tgt):
    global ST
    if ST: bpy.data.meshes.remove(ST.data)
    f=(V(tgt)-V(cam)).normalized(); rx=f.cross(V((0,0,1))).normalized(); uy=rx.cross(f); Vs=[];Fs=[];UV=[];A=[]
    for (x,y,z,r,a) in P:
        if a<.004: continue
        c=V((x,y,z)); k=len(Vs); Vs+=[c-rx*r-uy*r,c+rx*r-uy*r,c+rx*r+uy*r,c-rx*r+uy*r]; Fs.append((k,k+1,k+2,k+3)); UV+=[(0,0),(1,0),(1,1),(0,1)]; A+=[a]*4
    if not Vs: Vs=[V((0,0,-50)),V((.1,0,-50)),V((0,.1,-50))]; Fs=[(0,1,2)]; UV=[(0,0)]*3; A=[0]*3
    me=bpy.data.meshes.new('steam'); me.from_pydata([tuple(v) for v in Vs],[],Fs); me.materials.append(pm); l=me.uv_layers.new(); [setattr(l.data[i],'uv',UV[lp.vertex_index]) for i,lp in enumerate(me.loops)]; at_=me.attributes.new('st','FLOAT','POINT'); at_.data.foreach_set('value',A); ST=link(bpy.data.objects.new('steam',me)); ST.visible_shadow=False
rs=np.random.RandomState(3); R_=rs.uniform(0,1,(200,5)); RG=None; rgm=mat('rg',(.90,.22,.04),.3,emit=.25,ecol=(1,.25,.05))
def rings(L):
    global RG
    if RG: bpy.data.meshes.remove(RG.data)
    Vs=[];Fs=[];n=40
    for x,y,z,r,w in L:
        if r>2.0: r=2.0
        k=len(Vs)
        for i in range(n): a=2*math.pi*i/n; Vs.extend([(x+r*math.cos(a),y+r*math.sin(a),z),(x+max(0,r-w)*math.cos(a),y+max(0,r-w)*math.sin(a),z)])
        for i in range(n): a=k+2*i; b=k+2*((i+1)%n); Fs.append((a,a+1,b+1,b))
    if not Vs: Vs=[(0,0,-50),(.1,0,-50),(0,.1,-50)]; Fs=[(0,1,2)]
    RG=mesh('rings',Vs,Fs,[rgm],smooth=False)
def tc(k,w='Object',sc=(1,1,1)): return k.n('ShaderNodeMapping',{'Vector':k.n('ShaderNodeTexCoord').outputs[w],'Scale':sc}).outputs[0]
def nz(k,v,sc,d=3.): return k.n('ShaderNodeTexNoise',{'Vector':v,'Scale':sc,'Detail':d}).outputs[0]
def knit(m,ribs=30.,rows=2.6,st=.55,sheen=.35):                # rows of stitches round the body, loose fibres on top
    k=N(m); x=k.n('ShaderNodeSeparateXYZ',{0:tc(k)}); a=k.math('MULTIPLY',k.math('ARCTAN2',x.outputs[1],x.outputs[0]),ribs); z=k.math('MULTIPLY',x.outputs[2],rows*2*math.pi)
    z2=k.math('ADD',z,k.math('MULTIPLY',k.math('ABSOLUTE',k.math('SINE',a)),2.2)); h=k.math('MULTIPLY',k.math('ABSOLUTE',k.math('SINE',a)),k.math('ADD',.62,k.math('MULTIPLY',k.math('SINE',z2),.38))); h=k.math('ADD',h,k.math('MULTIPLY',nz(k,tc(k),9.,4.),.35)); k.bump(h,st,.055); k.b.inputs['Sheen Weight'].default_value=sheen; k.b.inputs['Sheen Roughness'].default_value=.45
def felt(m,st=.4,sheen=.4): k=N(m); k.bump(k.math('ADD',nz(k,tc(k),14.,5.),k.math('MULTIPLY',nz(k,tc(k),2.2,2.),.6)),st,.05); k.b.inputs['Sheen Weight'].default_value=sheen; k.b.inputs['Sheen Roughness'].default_value=.5
def strands(m,st=.55): k=N(m); k.bump(nz(k,tc(k,sc=(13,13,1.1)),2.0,4.),st,.05); k.b.inputs['Specular IOR Level'].default_value=.6
# ---- BODY: one-piece garments, arms with elbows, hands with fingers and a thumb (used by both films)

exec(open(RB+'/story_clean_body.py').read())


BO.skin_=SI.skin_=skin; onepiece(BO,'b',topB,26,2.6); onepiece(SI,'s',topS,30,2.7)
for p_,m_ in ((BO,topB),(SI,topS)):
    m2=m_.copy(); knit(m2,16.,2.6,.5)
    for o in [o for o in p_.E.children if o.name.split('.')[0] in('collar','cuff')]: o.data.materials.clear(); o.data.materials.append(m2)
knit2(topB,.5,.4); knit2(topS,.55,.35); strands(hairm,.5); felt(dark,.3,.2)
for m in (skin,skinS): k=N(m); k.bump(nz(k,tc(k),26.,3.),.10,.02); k.b.inputs['Subsurface Weight'].default_value=.18; k.b.inputs['Subsurface Radius'].default_value=(.35,.12,.06); k.b.inputs['Roughness'].default_value=.42; k.b.inputs['Coat Weight'].default_value=.10
# blush: soft spots on cheeks and nose, in head space, strength driven by time
k=N(skinS); tx_=k.n('ShaderNodeTexCoord',object=SI.H).outputs['Object']; BV=k.n('ShaderNodeValue').outputs[0]; BLUSH=BV; tot=None
for c_,r_ in (((.52,.80,-.34),.55),((-.52,.80,-.34),.55),((0,1.06,-.28),.34),((1.05,.06,-.05),.34),((-1.05,.06,-.05),.34)):
    dn=k.n('ShaderNodeVectorMath',{0:tx_,1:c_},operation='DISTANCE'); q=k.n('ShaderNodeMapRange',{0:dn.outputs['Value'],1:r_,2:r_*.25,3:0.,4:1.},interpolation_type='SMOOTHSTEP').outputs[0]; tot=q if tot is None else k.math('MAXIMUM',tot,q)
bcol=k.n('ShaderNodeRGB'); BASE=bcol.outputs[0]; BASE.default_value=(.46,.235,.135,1); mxx=k.n('ShaderNodeMix',data_type='RGBA'); k.l(k.math('MULTIPLY',tot,k.math('MULTIPLY',BV,.80)),mxx.inputs[0]); k.l(BASE,mxx.inputs[6]); mxx.inputs[7].default_value=(.66,.13,.095,1); k.l(mxx.outputs[2],k.b.inputs['Base Color'])
for p_,st_ in ((BO,.10),(SI,.12)):
    c_=next(o for o in p_.E.children if o.name.startswith('coat')); t_=bpy.data.textures.new('fold','CLOUDS'); t_.noise_scale=1.5; d_=c_.modifiers.new('f','DISPLACE'); d_.texture=t_; d_.strength=st_; d_.mid_level=.5; c_.modifiers['s'].levels=2
# stoneware bowl with a hand-made rim, a little oil and herbs on the soup, a linen tablecloth
k=N(cream); v_=tc(k); k.bump(nz(k,v_,1.6,2.),.25,.06); sp=k.n('ShaderNodeTexNoise',{'Vector':v_,'Scale':16.,'Detail':2.}).outputs[0]; k.l(k.ramp(sp,[(0,(.075,.125,.22)),(.64,(.085,.14,.24)),(.76,(.22,.30,.42))]),k.b.inputs['Base Color'])
k=N(soup); v_=tc(k); k.bump(nz(k,v_,2.4,2.),.25,.05); k.l(k.ramp(nz(k,v_,1.5,3.),[(.3,(.66,.055,.008)),(.55,(.84,.10,.012)),(.78,(.95,.24,.03))]),k.b.inputs['Base Color']); k.b.inputs['Roughness'].default_value=.42; k.b.inputs['Coat Weight'].default_value=.0; k.b.inputs['Specular IOR Level'].default_value=.25
herb=mat('herb',(.07,.19,.03),.5); rh=np.random.RandomState(4)
for i in range(17): a_=rh.uniform(0,6.28); q_=1.75*rh.uniform(0,1)**.5; q=ball('herb',.075*rh.uniform(.7,1.4),(q_*math.cos(a_),q_*math.sin(a_),1.755),(1.5,.8,.22),herb,BOW,12); q.rotation_euler=(0,0,a_*2)
k=N(tab); v_=tc(k); sx=k.n('ShaderNodeSeparateXYZ',{0:v_}); we=k.math('MULTIPLY',k.math('SINE',k.math('MULTIPLY',sx.outputs[0],38.)),k.math('SINE',k.math('MULTIPLY',k.math('ADD',sx.outputs[1],sx.outputs[2]),38.))); k.bump(k.math('ADD',we,k.math('MULTIPLY',nz(k,v_,1.2,3.),2.)),.28,.05); k.b.inputs['Sheen Weight'].default_value=.3
S.view_settings.exposure=.25
BT=(-.55,4.7,11.55)
# ---- time
GRAB=2.55; _g,CLOSE,EARS,LOW,GIVE,DUR=2.55,4.1,6.6,9.3,12.9,18.2; BLOW=(9.95,10.9,11.85); BANG=3.68
def shotof(t): return 'both' if t<CLOSE else 'brave' if t<EARS else 'ears' if t<LOW else 'blow' if t<GIVE else 'end'
def kf(t,K):                                                   # soft keys: (time, value or vector)
    if t<=K[0][0]: return V(K[0][1])
    for (a,p),(b,q) in zip(K,K[1:]):
        if t<=b: return V(p).lerp(V(q),ss(t,a,b))
    return V(K[-1][1])
def loc(p,w): return Euler(p.E.rotation_euler).to_matrix().inverted()@(V(w)-p.E.location)/p.E.scale.x
def steam_left(t): return 1-sum(w*ss(t,b+.05,b+.6) for b,w in zip(BLOW,(.3,.33,.37)))
CAM=camera(48); KEYL=area('key',(7,26,27),(-1,0,11),15,7200,(1.,.95,.86)); area('rim',(-14,-12,24),(-1,0,12),10,3000,(.9,.97,1.))
XA=13.4-.7                                                     # she tastes again: base time stands still for 1.3 s
def GRIP(): t=NOW; return 2.15+1.15*(ss(t,0,.01)*(1-ss(t,2.9,3.3))+ss(t,9.6,9.9)*(1-ss(t,12.5,12.9))+ss(t,13.5,14.0))      # where along the handle she holds it
def warp(t):                                                   # film time -> story time, and how far into the second taste
    b=t if t<7.2 else 7.2+(t-7.2)*1.5 if t<8.6 else t+.7
    return (b,0.) if t<XA else (13.4,t-XA) if t<XA+1.3 else (b-1.3,0.)
def pose(tt):
    global NOW; t,X=warp(tt); NOW=t
    sh=shotof(t); br=.05*math.sin(t*2.2); HOP=lambda q:max(0,math.sin((q-6.75)*8.6))*(ss(q,6.75,6.95)*(1-ss(q,8.5,8.9)))
    bang=math.exp(-7*(t-BANG))*(t>BANG); hop=HOP(t); hl=HOP(t-.10)
    lean=ss(t,1.85,2.25)*(1-ss(t,2.8,3.3)); bend=ss(t,9.35,9.8)*(1-ss(t,12.5,13.0)); giv=ss(t,13.0,13.5)*(1-ss(t,14.1,14.6)); bl=max([ss(t,b,b+.1)*(1-ss(t,b+.5,b+.62)) for b in BLOW]); inh=max([ss(t,b-.3,b-.05)*(1-ss(t,b,b+.1)) for b in BLOW])
    BO.E.location=(2.65,0,1.2+br*.4); SI.E.location=V((mix(-3.4,-2.85,lean),0,0))+V((-.55,-.55,-.35))*bend+V((0,0,.9*hop+br*.5))
    roll=7*lean+7*bend+4*giv+2.5*math.sin((t-6.7)*17)*(ss(t,6.7,6.9)*(1-ss(t,8.4,8.8))); pit=-8*bend-4*lean+3*inh*bend-3*bl*bend; SI.E.rotation_euler=(rad(pit),rad(roll),0); BO.E.rotation_euler=(rad(-3*bang),0,0)
    Hs=[2,0,-30]; Hb=[2,0,0]; mood(BO); mood(SI,'open','small'); red=ss(t,5.75,6.7)*(1-.6*ss(t,12.6,17.)); tears=ss(t,6.9,7.3)*(1-ss(t,14.2,15))
    # ---- the spoon: where its bowl is, and where the handle points
    lick=ss(t,5.25,5.5)*(1-ss(t,5.95,6.25)); bite=ss(t,14.85,15.05)*(1-ss(t,15.3,15.5))
    T=kf(t,[(0,(.8,4.6,10.8)),(.55,(.8,4.6,10.8)),(.95,(.1,5.0,9.9)),(1.25,(-.4,5.0,9.75)),(1.5,(.6,4.7,10.9)),(2.0,(2.25,3.1,11.2)),(2.8,(2.3,3.0,11.25)),(3.15,(-.3,4.2,12.2)),(3.45,(-2.3,3.5,12.4)),(4.9,(-2.5,3.3,12.3)),(5.35,(-3.25,1.72,13.18)),(5.85,(-3.25,1.72,13.18)),(6.3,(-2.3,3.6,11.6)),(7.2,(-2.2,3.8,10.6)),(9.0,(-2.2,3.8,10.6)),(9.3,(-.9,5.0,9.8)),(9.45,(-.5,5.0,9.75)),(9.8,BT),(12.4,BT),(12.9,(-1.9,3.6,12.2)),(13.4,(-1.7,3.6,12.0)),(13.9,(1.0,3.9,11.3)),(14.5,(2.25,3.0,11.25)),(14.95,(2.6,1.75,11.5)),(15.3,(2.6,1.75,11.5)),(15.65,(1.1,3.9,11.4)),(16.1,(.55,3.8,13.0)),(18,(.4,3.7,13.4))])
    tst=ss(X,0,.45)*(1-ss(X,.85,1.3)); T=T.lerp(V((-3.05,1.80,13.28)),tst)
    if t<.9: T.z+=.25*math.sin(t*9)*(1-ss(t,.4,.7))
    d=kf(t,[(0,(-.42,-.15,1.0)),(.5,(-.42,-.15,1.0)),(.9,(-.35,-.15,1.0)),(1.3,(-.35,-.15,1.0)),(1.62,(.05,.95,.35)),(2.0,(-.94,.22,.02)),(2.8,(-.94,.22,.02)),(3.1,(-.75,.45,.05)),(5.0,(-.9,.35,.0)),(9.0,(-.9,.35,.1)),(9.3,(-.62,-.15,.95)),(9.5,(-.62,-.15,.95)),(9.85,(-.93,.02,-.33)),(12.4,(-.93,.02,-.33)),(13.0,(-.8,.45,.0)),(14.3,(-.94,.22,.02)),(15.35,(-.94,.22,.02)),(15.65,(-.86,.2,-.42)),(16.1,(-.38,.05,-1))]); d=d.lerp(V((-.9,.35,0)),tst); hand=spoon(T,d)
    LOAD.hide_render=not((1.1<t<5.55) or (9.35<t<15.05)); his=t<GRAB+.05 or t>14.2
    if sh=='both':
        a=ss(t,1.75,1.95)*(1-ss(t,3.05,3.15)); Hb=[mix(2,-3,ss(t,.6,1)),0,-4]; mood(BO,'open' if t<.1 or t>.9 else 'smile','smile' if t<1.3 else 'oh' if a>.5 else 'smile'); Hs=[-2,0,-34]; q=ss(t,1.5,1.8); Hs=[-2-5*q,0,-34-8*q]; mood(SI,'open','small' if t<1.55 else 'flat',2+18*q,.08*q)
        if t>3.1: k=ss(t,3.1,3.4); Hb=[4-5*bang,0,mix(0,40,k)]; mood(BO,'open','flat' if t<3.4 else 'cross',mix(0,-24,ss(t,3.35,3.5)),-.07*ss(t,3.35,3.5)); Hs=[0,0,-10]
    elif sh=='brave':
        g=ss(t,4.65,4.85)*(1-ss(t,5.05,5.2)); Hs=[-5+6*g-8*lick,0,mix(-12,-46,g)]; Hb=[4,0,40]; mood(BO,'open','cross',-24,-.07)
        if t<5.15: mood(SI,'open','wave',20,.06)
        elif t<6.0: mood(SI,'sq','oh' if t<5.42 else 'flat',-10,-.05,.55*ss(t,5.5,5.7))
        else: mood(SI,'sq' if t<6.3 else 'open','flat',18,.14*ss(t,6.3,6.4),1.*ss(t,5.5,6.3))
    elif sh=='ears':
        Hs=[4+6*math.sin((t-6.7)*17)*ss(t,6.7,6.9)*(1-ss(t,8.4,8.8)),0,-14]; mood(SI,'open','oh' if t<8.5 else 'flat',20,.16,.9*(1-ss(t,6.8,7.0)))
        l=ss(t,7.55,7.7); Hb=[mix(4,12,l)+5*math.sin(t*14)*l,0,mix(40,34,l)]; mood(BO,'smile' if l>.5 else 'open','laugh' if l>.5 else 'oh' if t>6.95 else 'cross',mix(-24,6,ss(t,6.9,7.1)),.10*ss(t,6.9,7.1))
    elif sh=='blow':
        Hs=[2*bend+6*inh,0,-40*bend-14*(1-bend)]; mood(SI,'open' if t<9.8 or t>12.4 else 'open','blow' if 9.75<t<12.45 else 'small',16,.05,.85*inh+.25*bl)
        r=ss(t,10.5,10.8); Hb=[mix(6,-10,r)+4*math.sin(t*14)*(1-r),0,mix(34,8,r)]; mood(BO,'smile' if t<10.55 else 'open','laugh' if t<10.55 else 'flat' if t<11.3 else 'small',mix(5,12,r),.05*r)
        if t>12.1: q=ss(t,12.1,12.35); Hb=[mix(-10,6,q),0,mix(8,42,q)]
    else:
        fan=ss(t,14.5,14.8); Hs=[2,0,mix(-38,-26,fan)]; gr=ss(t,16.3,16.45); mood(SI,'open' if t<14.5 else 'shut' if 15.2<t<15.35 else 'open','small' if t<14.5 else 'smile' if gr<.5 else 'laugh',12*(1-gr),.05); eat=ss(t,14.5,14.8)
        Hb=[2-4*eat+2*math.sin(t*9)*ss(t,15.4,15.6)*(1-ss(t,16.1,16.3)),0,mix(36,2,ss(t,13.9,14.4))+40*ss(t,16.0,16.3)]; mood(BO,'open' if t<15.05 else 'smile','small' if t<14.6 else 'oh' if t<15.05 else 'flat' if t<15.5 and False else 'smile' if t<16.2 else 'laugh',6,.04)
        if gr>.5: mood(SI,'smile','laugh',4,.05); Hs=[6,-6,-24]
    if X>0:
        Hs=[2-7*tst-6*math.sin(max(0,X-.8)*12)*(X>.8),0,mix(-38,-16,tst)]; mood(SI,'open' if X<.45 else 'shut' if X<.78 else 'smile','oh' if .25<X<.45 else 'flat' if X<.78 else 'smile',10,.05)
    BO.H.rotation_euler=[rad(a) for a in Hb]; SI.H.rotation_euler=[rad(a) for a in Hs]
    for o,sg in zip(TAIL,(-1,1)): o.rotation_euler=(rad(30*bl*bend*0+14*pit/15*0),rad(-sg*(58*hl+8*math.sin(t*2+sg))-.9*roll*0+10*(SI_v(t))),0)
    bpy.context.view_layer.update(); BLUSH.default_value=red
    for x in SI.F.tear: x.hide_render=tears<.1; x.scale=(max(.1,tears),.6*max(.1,tears),1.25*max(.1,tears)); 
    rc=(.60,.085,.05); BASE.default_value=(*[mix(a,b,(.10*red)) for a,b in zip((.46,.235,.135),(.66,.16,.11))],1)
    # ---- hands
    fist=lambda x:V((2.65+x,3.0,8.75+.9*(ss(t,BANG-.22,BANG-.05)*(1-ss(t,BANG-.05,BANG)))))
    rs_=ss(t,2.75,3.05)*(1-ss(t,14.1,14.4)); slap=ss(t,7.7,7.9)*(1-ss(t,9.3,9.6)); up_=lambda o:V((0,0,.55*abs(math.sin(t*11+o))*slap))
    BO.L.to(loc(BO,(V(T)+d.normalized()*1.65).lerp(fist(-.25)+up_(0),rs_)),V((.5,.2,.5)).lerp(V((.3,.2,-.5)),rs_),'fist'); BO.R.to(loc(BO,fist(1.75)+up_(1)),(.5,0,-.3),'fist')
    rest=V((-3.45,3.1,8.8)); g=ss(t,1.9,2.3)*(1-ss(t,14.25,14.6)); rw=rest.lerp(hand,g)+V((-.3,.3,.9))*4*g*(1-g); SI.R.to(loc(SI,rw),V((.3,.2,-.7)).lerp(V((-1.0,-.5,1.0)),g*max(ss(t,1.9,2.2)*(1-ss(t,2.9,3.2)),ss(t,9.6,9.9)*(1-ss(t,12.5,12.9)),ss(t,13.6,14.0))),'fist' if g>.75 else 'open' if g>.05 else 'rest',(0,.3,1))
    fan=0.; lw=V((-4.95,3.,8.8)).lerp(V((-5.0,3.3,12.0+.9*math.sin(t*19))),fan); pan=ss(t,6.75,6.95)*(1-ss(t,8.5,8.9)); lw=lw.lerp(V((-6.0,2.4,12.7+.8*math.sin(t*26))),pan); mv_=max(fan,pan); SI.L.to(loc(SI,lw),(-.5,.2,-.5),'open' if mv_>.03 else 'rest',V((0,.3,1)).lerp(V((.8,.5,0)),mv_),V((-5.6,1.2,9.6)),mv_); grow(BO); grow(SI)
    # ---- steam
    P=[]; L=steam_left(t); J=.9*math.exp(-3*(t-BANG))*(t>BANG)
    def sway(a,z): return .35*math.sin(z*1.1-a*2.3)+.18*math.sin(z*2.3-a*3.1)
    for i in range(64):
        k=(t*.42+R_[i,0])%1; b=t-k/.42; z=8.2*k; x0=(R_[i,1]-.5)*1.5; y0=(R_[i,2]-.5)*1.6
        x=BX-.35*k+x0*(1-.45*k)+.9*sway(t,z)*(.3+k); y=BY+y0-9.5*min(1,k*4)
        q=max(0,math.sin(math.pi*lin(t,1.3,2.7))); x+=.9*q*(k<.5)*k*(T.x-BX+.3); x-=.35*math.exp(-((z+9.5-T.z)/1.8)**2)*ss(t,GRAB,3.0)*(1-ss(t,3.0,3.7))*.7       # drawn along by the spoon
        fade=1.
        for bt in BLOW:
            w=ss(t,bt,bt+.25)*(1-ss(t,bt+.6,bt+1.0)); x+=w*(.5+.6*R_[i,3])*min(1,.25+1.6*k); z*=1-.78*w; y-=1.0*w; fade=min(fade,1-.90*w*min(1,2.4*k))
        P.append((x,y,TZ+1.8+z+J*(1-k),.30+.62*k,(.12 if 6.6<t<9.2 else .34*(1-.9*ss(t,1.7,2.1)*(1-ss(t,3.1,3.6))*(k<.3)))*fade*L*min(1,k*7)*(1-k)**.8))
    if 1.3<t<5.3 or 9.5<t<12.6:                                # on the spoon: a small curl of its own
        bw=max([ss(t,bt,bt+.2)*(1-ss(t,bt+.6,bt+.9)) for bt in BLOW]); sl=(1-ss(t,4.95,5.25)) if t<6 else ss(t,9.5,9.8)*max(0,L-.02)
        for i in range(22): k=(t*.8+R_[i,4])%1; P.append((T.x+(2.8*k if 3<t<6 else 0)+(R_[i,1]-.5)*.35+.22*math.sin(k*6-t*3)*k*2+bw*.8*k,T.y-.5-2.2*k,T.z+.2+2.3*k*(1-.55*bw),.17+.30*k,(.34 if t<6 else .60*(1-.6*bw))*sl*(1-.85*ss(t,1.7,2.0)*(1-ss(t,3.2,3.6)))*min(1,k*6)*(1-k)))
    if 6.6<t<9.2:                                              # out of her ears
        for sg in (-1,1):
            e=SI.H.matrix_world@V((sg*1.2,.05,0))
            for i in range(110):
                b=6.68+1.75*i/110; k=(t-b)/(.65+.3*R_[i,1])
                if 0<k<1: P.append((e.x+sg*(.1+2.3*(1-(1-k)**2)),e.y+1.5,e.z+.05+2.2*k*k+.5*(R_[i,2]-.5)*k,.22+.70*k,1.0*min(1,k*8)*(1-k)**.8))
    for bt in BLOW:                                            # her breath
        m=SI.H.matrix_world@V((0,1.1,-.58))
        for i in range(26):
            k=(t-bt-(.02*i))/.35
            if 0<k<1: q=m.lerp(V((BT[0]+.9,BT[1],BT[2]-.35)),k); P.append((q.x,q.y+.2,q.z,.16+.50*k,.50*(1-k)))
    c={'both':((-.4,31,16.9),(-.45,0,14.5),57),'brave':((-2.7,mix(17,14.8,ss(t,4.1,6.4)),14.0),(-3.4,0,13.9),46),'ears':((-1.8,29,16.9),(-2.25,0,13.9),52),'blow':((-.8,27,16.4),(-.85,0,13.9),56),'end':((-.4,31,16.9),(-.45,0,14.5),57)}[sh]
    CAM.data.lens=c[2]; aim(CAM,V(c[0]),V(c[1])); puffs(P,c[0],c[1])
    RL=[]
    for t0,pw in ((1.0,1),(1.28,.8),(BANG,1.3),(13.15,1),(13.35,.8)):
        for j in (0,.14):
            k=(t-t0-j)/.9
            if 0<k<1: RL.append((BX+(0 if t0==BANG else -.0),BY,TZ+1.757,.3+2.*k,.16*(1-k)*pw))
    rings(RL); BOW.location.z=TZ+.10*bang*abs(math.sin((t-BANG)*26))
def SI_v(t): return 0.
FNT=lambda z:(lambda f:(f.set_variation_by_axes([700]),f)[1])(ImageFont.truetype(HERE+'CormorantGaramond_wght.ttf',int(z)))
LINES=[(-1,3.5,('My sister always','steals my first bite.')),(15.8,99,('So I never','get burnt.'))]
def finish(path,t):
    im=Image.open(path).convert('RGB'); w,h=im.size; k=w/1080; A_=np.asarray(im,'f')/255
    gl_=np.asarray(im.resize((w//4,h//4)).filter(ImageFilter.GaussianBlur(9*k)).resize((w,h)),'f')/255; A_=1-(1-A_)*(1-.10*gl_**2)                     # a little bloom
    yy,xx=np.mgrid[0:h,0:w]; vg=((xx/w-.5)**2*1.1+(yy/h-.5)**2); A_=A_*(1-.34*vg[...,None]); A_=A_+np.random.RandomState(int(t*24)).normal(0,.008,(h,w,1)).astype('f')
    for a,b,ls in LINES:
        o=ss(t,a,a+.3)*(1-ss(t,b-.25,b))
        if o<=0: continue
        m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m); [d.text((540*k,(262+i*104)*k),l,font=FNT((104 if len(ls)>1 else 124)*k),fill=255,anchor='mm') for i,l in enumerate(ls)]
        q=np.minimum(1,np.asarray(m.filter(ImageFilter.GaussianBlur(36*k)),'f')[...,None]/255*2.2)*.6*o; A_=A_+(np.array((.20,.09,.04))-A_)*q; q=np.asarray(m,'f')[...,None]/255*o; A_=A_+(np.array((1,.96,.86))-A_)*q
    Image.fromarray((np.clip(A_,0,1)*255+.5).astype('uint8')).save(path)
def shot(t,path,spp): pose(t); S.cycles.samples=spp; S.render.filepath=path; bpy.ops.render.render(write_still=True); finish(path,t)
if os.environ.get('TH'): S.render.threads_mode='FIXED'; S.render.threads=int(os.environ['TH'])
if __name__=='__main__' and len(sys.argv)>2:
    a=sys.argv[1:]
    if a[0]=='stills':
        for t in a[1].split(','): t0=time.time(); shot(round(float(t)*FPS)/FPS,f'{OUT}/s_{float(t):05.2f}.png',int(a[2])); print('FRAME',t,round(time.time()-t0,1),flush=True)
    else:
        p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); st_=int(os.environ.get('BL_STEP','1')); o=f'{OUT}/fr_story_bite'; os.makedirs(o,exist_ok=True)
        for f in range(int(a[1])+p*st_,int(a[2]),m*st_): q=time.time(); shot(f/FPS,f'{o}/f{f:04d}.png',int(a[3])); print('FR',f,round(time.time()-q,1),flush=True)
