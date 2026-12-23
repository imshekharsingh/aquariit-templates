from lib import *
S=reset(720,1280); END=5.7; NF=int(END*FPS)+2; UI=os.environ.get('BL_UI',os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui'))
K=66/393.; SW,SH=66,852*K
def pos(x,y): return ((x-196.5)*K,(426-y)*K)     # css px -> mm on the screen
def tex(name,w,h,rough=.28,edge=None,coat=.6):
    m=mat(name,(1,1,1),rough,0,coat=coat,coat_r=.06); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']
    mp=k.n('ShaderNodeMapping',{'Vector':tc,'Location':(.5,.5,0),'Scale':(1/w,1/h,1)}).outputs[0]
    im=k.n('ShaderNodeTexImage',{'Vector':mp},extension='EXTEND'); im.image=bpy.data.images.load(f'{UI}/{name}.png'); k.l(im.outputs[0],k.b.inputs['Base Color']); return m
def slab(name,x,y,w,h,r,th,side,rough=.28):
    "one app layer: a thick coloured acrylic slab with the interface on its top face"
    W,H=w*K,h*K; o=rbox(name,W,H,th,r*K,side,.22,seg=14); o.data.materials.append(tex(name,W,H,rough))
    for p in o.data.polygons:
        if p.normal.z>.9: p.material_index=1
    o.modifiers['b'].material=0; e=empty('E'+name); o.parent=e; cx,cy=pos(x+w/2,y+h/2); e.location=(cx,cy,0); return e
def acr(n,c): return mat(n,c,.12,0,trans=.45,ior=1.3,coat=1.,coat_r=.03)
PH=empty('PH')
green=acr('green',(.02,.20,.15)); cream=acr('cream',(.93,.84,.68)); oran=acr('oran',(.95,.12,.012)); gre2=acr('gre2',(.02,.40,.18))
BG=slab('bg',0,0,393,852,44,.5,cream); HE=slab('hero',24,136,345,276,26,1.5,green); IT=slab('items',24,430,345,264,26,1.5,cream)
PA=slab('pay',24,744,345,66,22,1.7,oran); DN=slab('done',24,744,345,66,22,1.7,gre2)
for e in(BG,HE,IT,PA,DN): e.parent=PH
# phone body
rail=mat('rail',(.78,.72,.66),.22,1); blk=mat('blk',(.01,.01,.012),.15,coat=1.)
b=rbox('body',SW+7,SH+7,7.6,10.5,rail,1.1,seg=16,z0=-8.1); b.parent=PH; b=rbox('bez',SW+4.6,SH+4.6,.5,9.4,blk,.12,seg=16,z0=-.52); b.parent=PH
for y,l in((22,11),(4,18)):
    b=rbox('btn',1.2,l,2.2,.5,rail,.2,z0=-5.4); b.location=(SW/2+3.7,y,0); b.parent=PH
# ---- the food: real little objects that belong to their cards
china=mat('china',(.90,.86,.78),.16,coat=1.,coat_r=.03); coffee=mat('coffee',(.23,.085,.025),.2,coat=.8); foam=mat('foam',(.93,.80,.60),.5); 
CUP=empty('CUP',HE); cx,cy=0,4.2; CUP.location=(cx,cy,1.5)
def C(o,p,loc=(0,0,0)): o.parent=p; o.location=loc; return o
C(lathe('saucer',[(0,0),(6,0),(6.6,.35),(14.2,1.9),(14.5,2.2),(14.2,2.35),(8.2,1.3),(0,1.0)],m=china,seg=96),CUP)
C(lathe('cup',[(0,1),(4.6,1),(5.0,1.5),(8.6,5.5),(10,10),(10.2,12.4),(9.8,12.7),(9.45,12.4),(9.2,10),(8,6),(4.4,2.2),(0,2.0)],m=china,seg=96),CUP)
C(lathe('cof',[(0,10.6),(9.3,10.6),(9.3,10.9),(0,10.95)],m=coffee,seg=96),CUP)
C(tube('handle',[(9.4+4.6*math.sin(a),0,7.6+3.0*math.cos(a)) for a in np.linspace(.12,math.pi-.25,24)],.85,china),CUP)
def heart(s,z,dy):
    p=[]
    for a in np.linspace(0,2*math.pi,60)[:-1]: p.append((s*.062*16*math.sin(a)**3,dy+s*.062*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)),z))
    o=mesh('heart',p,[tuple(range(len(p)))[::-1]],[foam],smooth=False); return o
for i,s in enumerate((6.4,)): C(heart(s,10.98,.6),CUP)
C(heart(3.7,11.0,.9),CUP).data.materials[0]=coffee; C(heart(2.4,11.02,1.0),CUP)
cook=noise=mat('cook',(.62,.32,.11),.75); k=N(cook); tc=k.n('ShaderNodeTexCoord').outputs['Object']; nz=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.9,'Detail':4.}).outputs[0]; k.bump(nz,.6,.35); k.l(k.ramp(nz,[(.35,(.44,.19,.05)),(.65,(.74,.43,.17))]),k.b.inputs['Base Color'])
chip=mat('chip',(.07,.025,.01),.3,coat=.4); COO=empty('COO',IT); JUI=empty('JUI',IT); ix,iy=pos(24+345/2,430+132)
def onitem(px,py): x,y=pos(24+px,430+py); return (x-ix,y-iy,1.5)
COO.location=onitem(48,84); JUI.location=onitem(44,168)
C(lathe('cookie',[(0,0),(3.5,0),(4.1,.5),(3.9,1.2),(2.8,1.65),(0,1.85)],m=cook,seg=64),COO)
rng=np.random.default_rng(6)
for a,r in((.3,1.1),(1.7,2.3),(2.9,1.6),(4.1,2.6),(5.2,1.9),(5.9,2.9),(3.5,.3)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.55); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(chip); o.scale=(1,.8,.6); C(o,COO,(r*math.cos(a),r*math.sin(a),1.62-.12*r))
gls=mat('gls',(.96,.98,1),.02,trans=1.,ior=1.3); juice=mat('juice',(1.,.36,.01),.3,coat=.4,emit=.15,ecol=(1.,.3,.01))
C(lathe('tumbler',[(0,0),(2.7,0),(3.3,8.2),(3.1,8.25),(2.5,.6),(0,.6)],m=gls,seg=64),JUI); C(lathe('ju',[(0,.65),(2.46,.65),(2.95,6.6),(0,6.6)],m=juice,seg=64),JUI)
o=C(lathe('slice',[(0,0),(2.4,0),(2.6,.2),(2.4,.5),(0,.5)],m=mat('orange',(1.,.36,.02),.35,coat=.5),seg=48),JUI,(2.9,0,8.0)); o.rotation_euler=(math.radians(80),0,.4)
straw=C(tube('straw',[(-1.6,0,1),(1.3,1.4,11.5)],.32,mat('straw',(.92,.25,.12),.35)),JUI)
# ---- morning desk
cloth=mat('desk',(.80,.60,.42),.6,coat=.15,coat_r=.3); k=N(cloth); tc=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping',{'Vector':tc,'Scale':(.004,.055,1)}).outputs[0]; nz=k.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.3,'Detail':4.,'Distortion':.7}).outputs[0]; k.l(k.ramp(nz,[(.3,(.52,.30,.15)),(.55,(.70,.45,.25)),(.75,(.80,.56,.34))]),k.b.inputs['Base Color'])
DZ=-8.4; mesh('desk',[(-900,-600,DZ),(900,-600,DZ),(900,900,DZ),(-900,900,DZ)],[(0,1,2,3)],[cloth]); mesh('wall',[(-1400,620,-50),(1400,620,-50),(1400,620,1200),(-1400,620,1200)],[(0,1,2,3)],[mat('wall',(.70,.62,.50),.9)]).visible_shadow=False
def D(o,x,y,s=1,z=DZ): o.location=(x,y,z); o.scale=(s,)*3; return o
D(lathe('mug',[(0,0),(30,0),(36,5),(39,78),(36,80),(33,8),(0,6)],m=mat('mugm',(.10,.30,.27),.25,coat=.8),bevel=.8),92,185); D(lathe('mugc',[(0,66),(36,66),(36,66.5),(0,66.5)],m=coffee),92,185)
D(lathe('pot',[(0,0),(42,0),(56,84),(58,96),(52,96),(48,84),(0,82)],m=mat('terra',(.62,.22,.10),.75),bevel=1.),-118,265)
leafm=mat('leaf',(.05,.22,.07),.4,coat=.3)
def leaf(base,ang,tilt,L,W,z0):
    v=[];n=14
    for i in range(n+1):
        u=i/n; r=L*u; w=W*math.sin(math.pi*u**.8)**.9; h=z0+L*(math.sin(tilt)*u-.55*u*u); rr=r*math.cos(tilt)
        for s in(-1,-.5,0,.5,1): v.append((base[0]+rr*math.cos(ang)-s*w*math.sin(ang),base[1]+rr*math.sin(ang)+s*w*math.cos(ang),h+abs(s)*w*.35))
    f=[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(n) for j in range(4)]; return mesh('leaf',v,f,[leafm],sharp=80)
for i in range(15): leaf((-118,265),i*2.4+.3,rng.uniform(.75,1.35),rng.uniform(110,190),rng.uniform(17,27),80)
nb=rbox('book',150,205,12,4,mat('nb',(.80,.34,.12),.6,sheen=.3),.8); nb.location=(-142,20,DZ); nb.rotation_euler=(0,0,.22); pg=rbox('pages',147,201,9,3,mat('pgs',(.9,.84,.72),.8),0); pg.location=(-140,19,DZ+1.5); pg.rotation_euler=(0,0,.22)
# sun through a window with leaves in front of it: soft moving shadows on the desk
sun=bpy.data.lights.new('sun','SUN'); sun.energy=7.5; sun.angle=.018; sun.color=(1,.80,.56); so=link(bpy.data.objects.new('sun',sun)); SD=Vector((.62,-.50,-.62)).normalized(); so.rotation_mode='QUATERNION'; so.rotation_quaternion=SD.to_track_quat('-Z','Y')
gob=mat('gob',(0,0,0),1); GO=empty('GO'); gc=-SD*420; GO.location=gc
gu=SD.cross(Vector((0,0,1))).normalized(); gv=gu.cross(SD)
def bar(u0,u1,v0,v1): o=mesh('bar',[gu*a+gv*c for a,c in((u0,v0),(u1,v0),(u1,v1),(u0,v1))],[(0,1,2,3)],[gob]); o.parent=GO; o.visible_camera=o.visible_glossy=o.visible_diffuse=False; return o
bar(-150,-118,-500,500); bar(112,150,-500,500); bar(-600,600,120,138); bar(150,700,-500,500)
for i in range(26):
    a,c=rng.uniform(-300,-165),rng.uniform(-170,190); r=rng.uniform(16,40); th_=rng.uniform(0,3); p=[gu*(a+r*math.cos(q)*math.cos(th_)-r*.32*math.sin(q)*math.sin(th_))+gv*(c+r*math.cos(q)*math.sin(th_)+r*.32*math.sin(q)*math.cos(th_)) for q in np.linspace(0,2*math.pi,18)[:-1]]
    o=mesh('g',p,[tuple(range(17))],[gob]); o.parent=GO; o.visible_camera=o.visible_glossy=o.visible_diffuse=False
bg=S.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.62,.76,1.,1); bg.inputs[1].default_value=.38
area('soft',(180,-160,260),(0,0,0),190,.40e6,(.80,.90,1.)); area('back',(-60,420,260),(0,0,10),260,.55e6,(1,.88,.72))
# ---- motion.  z of every layer, lifted apart then stacked back one by one
def ease(t,a,b): return smooth(t,a,b)
def drop(t,a,d):   # falls, touches at a+d, tiny bounce
    if t<a: return 1.
    u=(t-a)/d
    if u<1: return 1-u*u
    w=t-a-d; return .035*math.exp(-w*13)*abs(math.sin(w*26))
WY=(744-674)*K        # the button starts this far too high, under the card
OUT,CL=1.95,3.42      # button leaves / button lands
DI,DH=2.98,3.72       # when the items card and the hero card fall
def state(t):
    up=ease(t,.45,1.55); fl=.25*math.sin(t*2.1)
    zi=.5+ up*(33+fl)*(drop(t,DI,.28) if t>=DI else 1); zh=.5+ up*(45-fl)*(drop(t,DH,.30) if t>=DH else 1)
    BG.location.z=-.02; IT.location.z=zi+1.85*(1-ease(t,2.0,2.6)); HE.location.z=zh
    # button: squeezed between the screen and the card, slides out, flies over, clicks into its slot
    a=ease(t,OUT,OUT+.62); b=1-drop(t,CL-.30,.30) if t>=CL-.30 else 0; zb=.5+up*13; peak=.5+30
    z=zb+(peak-zb)*ease(t,OUT+.18,OUT+.95); z=z if t<CL-.30 else .5+(peak-.5)*(1-b)
    y0=pos(0,777)[1]; press=1.15*math.exp(-((t-4.45)/.075)**2)
    PA.location=(0,y0+WY*(1-a)-9*math.sin(math.pi*a)*.5,z-press); PA.rotation_euler=(-.30*math.sin(math.pi*ease(t,OUT,CL-.1)),.10*math.sin(math.pi*ease(t,OUT+.1,CL)),0)
    q=ease(t,4.50,4.86); PA.location.z-=0; DN.location=(0,y0,.5+.06-press*0-2.2*(1-q)) ; 
    # paid: the button turns over like a tile
    if t>=4.46: PA.rotation_euler=(math.pi*ease(t,4.50,4.95),0,0); DN.rotation_euler=(math.pi*ease(t,4.50,4.95)-math.pi,0,0); h=7*math.sin(math.pi*ease(t,4.50,4.95)); c=math.pi*ease(t,4.50,4.95); m=.85; PA.location=(0,y0+m*math.sin(c),.5+h+m-m*math.cos(c)-press); DN.location=(0,y0+m*math.sin(c-math.pi),.5+h+m-m*math.cos(c-math.pi)-press)
    s=.03+.97*(ease(t,.55,1.5)); s2=.03+.97*ease(t,.65,1.6)
    for o,v in((CUP,s),(COO,s2),(JUI,s2)): o.scale=(.74,.74,.55*v) if o is JUI else (1,1,v)
KP=spline([0,.45,1.5,2.4,3.2,4.0,5.7],[(4,-88,258),(3,-96,248),(-112,-196,122),(-62,-214,112),(44,-204,136),(62,-184,172),(40,-164,204)])
KT=spline([0,.45,1.5,2.4,3.2,4.0,5.7],[(0,-4,0),(0,-5,0),(4,4,17),(3,-6,17),(0,-10,12),(3,-4,4),(3,-3,2)])
cam=camera(46); cd=cam.data; cd.dof.use_dof=True; cd.clip_start=1; cd.clip_end=6000
def cams(t):
    a,b=KP(t),KT(t); aim(cam,a,b,float(np.interp(t,[0,.45,1.5,3.2,4.2],[-5,-5,3,-2,-4]))); d=(Vector(b)-Vector(a)).length; cd.dof.focus_distance=d-12*smooth(t,.6,1.5)
    cd.dof.aperture_fstop=cd.lens/1000/float(np.interp(t,[0,.5,1.5,3.4,4.6],[4,4,6,6,4.5]))
PH.rotation_euler=(0,0,0)
for f in range(NF):
    t=f/FPS; state(t); cams(t)
    for o in(BG,HE,IT,PA,DN): key(o,f,'location','rotation_euler')
    for o in(CUP,COO,JUI): key(o,f,'scale')
    turned=ease(t,4.50,4.95)>.5; DN.children[0].hide_render=not turned; PA.children[0].hide_render=turned; DN.children[0].keyframe_insert('hide_render',frame=f); PA.children[0].keyframe_insert('hide_render',frame=f)
    GO.location=gc+gu*3*math.sin(t*1.1)+gv*2*math.sin(t*1.7); key(GO,f,'location'); key(cam,f,'location','rotation_quaternion'); cd.dof.keyframe_insert('focus_distance',frame=f); cd.dof.keyframe_insert('aperture_fstop',frame=f)
S.render.use_motion_blur=True; S.render.motion_blur_shutter=.5
if __name__=='__main__': main(None,'web')
