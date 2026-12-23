from lib import *; import cat, random
from PIL import Image
IMG=os.environ.get('BL_OUT','/tmp/w')+'/img'
S=reset(720,1280); rng=np.random.default_rng(2); END=5.6; NF=int(END*FPS)+2
CROP=(52,60,668,1155); NX,NY=90,160
ZS=-62.; HIT=2.55   # sensor plane, moment the light lands
# ---------- picture on the sensor: rotated half a turn, revealed as a wave from the middle
os.makedirs(IMG+'/sens',exist_ok=True)
gx,gy=np.meshgrid((np.arange(NX)+.5)/NX-.5,((np.arange(NY)+.5)/NY-.5)*16/9); RR=np.hypot(gx,gy)
for f in range(NF):
    t=f/FPS; im=cat.frame(t).crop(CROP).resize((NX,NY),Image.BOX).rotate(180); a=np.asarray(im)/255.
    if t<HIT: g=np.zeros_like(RR)
    else:
        w=(t-HIT)*1.75; g=np.clip((w-RR)/.10,0,1); ring=np.exp(-((RR-w)/.05)**2); g=g+0*ring; a=a+ring[...,None]*np.array([1.,.8,.5])*1.1*max(0,1-(t-HIT)); g=np.maximum(g,ring)
    Image.fromarray(np.clip(a*g[...,None]*255,0,255).astype('uint8')).save(IMG+f'/sens/s{f:04d}.png')
cat.frame(.3).crop(CROP).save(IMG+'/window.png')
# ---------- materials
def noise_bump(m,sc,st,d,det=2.):
    k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; k.bump(k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':sc,'Detail':det}).outputs[0],st,d); return m
back=noise_bump(mat('back',(.012,.055,.26),.34,.35,coat=.35,coat_r=.22),9.,.12,.05)
rail=mat('rail',(.80,.62,.42),.2,1); isl=mat('isl',(.02,.07,.27),.10,.3,coat=1.,coat_r=.02)
gold=mat('gold',(.90,.60,.30),.18,1); blk=mat('blk',(.012,.012,.018),.32,.4); 
barrel=mat('barrel',(.035,.035,.075),.30,.75); seat=mat('seat',(.55,.33,.17),.24,1)
def glass(n,edge,mid,strength=1.):
    "see-through element: clear in the middle, coated colour towards the rim, sharp reflections"
    m=bpy.data.materials.new(n); m.use_nodes=True; k=N(m); t=k.t; out=t.nodes['Material Output']; t.nodes.remove(t.nodes['Principled BSDF'])
    lw=k.n('ShaderNodeLayerWeight',{'Blend':.35}); tr=k.n('ShaderNodeBsdfTransparent'); col=k.ramp(lw.outputs['Facing'],[(0,mid),(.55,edge),(1,(1,1,1))])
    gl=k.n('ShaderNodeBsdfGlossy',{'Color':col,'Roughness':.015}); fac=k.ramp(lw.outputs['Facing'],[(0,(.05*strength,)*3),(.5,(.13*strength,)*3),(.9,(.75,)*3)])
    mx=k.n('ShaderNodeMixShader',{0:fac,1:tr.outputs[0],2:gl.outputs[0]})
    sheen=k.ramp(lw.outputs['Facing'],[(0,(0,0,0)),(.10,(0,0,0)),(.30,tuple(c*.30 for c in mid)),(.55,tuple(c*.9 for c in edge)),(.85,(0,0,0))])
    es=k.n('ShaderNodeEmission',{'Color':sheen,'Strength':.10*strength}); ad=k.n('ShaderNodeAddShader',{0:mx.outputs[0],1:es.outputs[0]}); k.l(ad.outputs[0],out.inputs[0]); return m
# ---------- phone (lens axis = +z, up = +y, main lens at the origin)
PW,PH=78,160; CX,CY=19,-52
# body with a hole for the lens
def plate(name,w,h,r,z0,z1,cx,cy,holes,m,b):
    "rounded slab with round holes, via curve fill"
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=(z1-z0)/2-b; c.bevel_depth=b; c.bevel_resolution=4
    def add(p): s=c.splines.new('POLY'); s.points.add(len(p)-1); s.points.foreach_set('co',[q for x,y in p for q in(x,y,0,1)]); s.use_cyclic_u=True
    p=[]
    for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(25):
            a=math.radians(a0+90*i/24); e=.82; ca,sa=math.cos(a),math.sin(a); p.append((cx+sx*(w/2-r)+r*math.copysign(abs(ca)**e,ca),cy+sy*(h/2-r)+r*math.copysign(abs(sa)**e,sa)))
    add(p)
    for hx,hy,hr in holes: add([(hx+hr*math.cos(a),hy+hr*math.sin(a)) for a in np.linspace(0,2*math.pi,121)[:-1]])
    c.materials.append(m); o=link(bpy.data.objects.new(name,c)); o.location=(0,0,(z0+z1)/2); return o
L2=(0,-31); FL=(23.5,-3)
plate('rail',PW,PH,14,-8.6,-.6,CX,CY,[(0,0,9)],rail,1.2)
plate('back',PW-1.6,PH-1.6,13.2,-3,0,CX,CY,[(0,0,9)],back,.7)
plate('island',31,62.5,15.5,-.5,2.4,0,-15.5,[(0,0,10.2),(*L2,9.2)],isl,.6)
lathe('fring',[(3.0,-.4),(3.0,.7),(3.3,.95),(4.1,.95),(4.4,.6),(4.4,-.4)],m=gold,bevel=.08).location=(*FL,0)
for (x,y),r in(((0,0),11.6),(L2,10.4)):
    o=lathe('ring',[(r-2.1,1.5),(r-1.75,3.7),(r-1.5,4.0),(r-.2,4.0),(r,3.75),(r,1.5)],m=gold,bevel=.12); o.location=(x,y,0)
    if (x,y)!=(0,0):
        o=lathe('well',[(0,-3.2),(r*.33,-3.2),(r*.40,-1.6),(r*.62,-1.4),(r*.64,1.5),(r-1.9,1.8),(r-1.9,-4),(0,-4)],m=blk,bevel=.08); o.location=(x,y,0)
        o=lathe('dome',[(0,-.5),(r*.2,-.6),(r*.36,-1.1),(r*.36,-1.3),(0,-1.3)],m=glass('gl%d'%x,(.45,.2,1),(.1,.5,.9),2.2)); o.location=(x,y,0)
        o=lathe('cov',[(0,3.0),(r-1.9,3.0),(r-1.9,2.9),(0,2.9)],m=glass('cv%d'%x,(.4,.5,1),(.35,.5,1))); o.location=(x,y,0)
o=lathe('flash',[(0,.6),(2.2,.6),(3.0,.4),(3.0,-.3),(0,-.3)],m=mat('fl',(1,.85,.55),.3,emit=.6,ecol=(1,.75,.4)),bevel=.2); o.location=(*FL,0)
# ---------- lens barrel: stepped, threaded, opening toward the sensor
prof=[(9.7,1.6)]
steps=[(1.6,9.7),(-3,8.9),(-9,8.0),(-15,6.6),(-17,5.6),(-19,6.6),(-26,8.6),(-34,11),(-43,14.5),(-52,20),(-63,27)]
for (z0,r0),(z1,r1) in zip(steps,steps[1:]):
    n=5
    for i in range(n):
        z=z0+(z1-z0)*i/n; dz=(z1-z0)/n; rr=r0+(r1-r0)*(i+1)/n*.35+(r1-r0)*.0
        prof+=[(rr,z),(rr,z+dz*.55),(rr-.22,z+dz*.60),(rr-.22,z+dz*.9)]
    prof+=[(r0+(r1-r0)*.35,z1),(r1,z1)]
prof+=[(28,-63),(20.6,-52),(15,-43),(11.5,-34),(9.5,-26),(9.9,-3),(9.95,1.6)]
lathe('barrel',prof,m=barrel,sharp=20)
for z,r in((-3,8.9),(-9,8.0),(-19,6.6),(-26,8.6),(-34,11),(-43,14.5)): lathe('seat',[(r-.75,z-.25),(r-.55,z+.12),(r+.2,z+.12),(r+.2,z-.25)],m=seat,bevel=.05)
lathe('iris',[(5.0,-17.0),(5.25,-16.7),(8,-16.7),(8,-17.2),(5.25,-17.2)],m=seat,bevel=.04)
# elements: each has its own curve
def element(z,r,front,backc,th,m):
    x=np.linspace(0,1,28); p=[(r*u,z+front(u)) for u in x]+[(r*u,z-th+backc(u)) for u in x[::-1]]; return lathe('el',p,m=m,sharp=40,seg=160)
VIO=((.62,.22,1.),(.10,.45,.85)); GRN=((.15,.95,.55),(.45,.2,.9)); AMB=((1.,.55,.18),(.2,.55,.9)); BLU=((.2,.5,1.),(.7,.3,.8))
lathe('cover',[(0,3.0),(9.75,3.0),(9.75,2.7),(0,2.7)],m=glass('cover',(.45,.55,1),(.5,.6,1),1.0))
element(-1.6,8.3,lambda u:2.2*(1-u*u)-1,lambda u:.7*(1-u*u),1.2,glass('e1',*VIO,2.2))
element(-9.2,7.4,lambda u:-1.2*(1-u*u),lambda u:-1.0*(1-u*u)+.4,1.0,glass('e2',*GRN,1.5))
element(-20.5,6.4,lambda u:1.8*(1-u*u),lambda u:-.6*(1-u*u),1.2,glass('e3',*AMB,1.5))
element(-29,8.6,lambda u:-1.6*(1-u**2)+1.2*u**4,lambda u:-1.8*(1-u*u),1.0,glass('e4',*VIO,1.4))
element(-39,12,lambda u:2.4*np.cos(u*4.2),lambda u:2.0*np.cos(u*4.2),1.2,glass('e5',*GRN,1.2))
# ---------- sensor: a field of tiny microlenses, red / green / blue
PX=.30; hw,hh=NX*PX/2,NY*PX/2
th=np.linspace(0,1,5)*math.pi/2; ph=np.linspace(0,2*math.pi,13)[:-1]
dv=[(0,0,PX*.40)]+[(PX*.475*math.sin(a)*math.cos(b),PX*.475*math.sin(a)*math.sin(b),PX*.40*math.cos(a)) for a in th[1:] for b in ph]; dv=np.array(dv)
df=[(0,1+j,1+(j+1)%12) for j in range(12)]+[(1+i*12+j,1+(i+1)*12+j,1+(i+1)*12+(j+1)%12,1+i*12+(j+1)%12) for i in range(3) for j in range(12)]
C=np.array([(-hw+(i+.5)*PX,-hh+(j+.5)*PX,ZS) for j in range(NY) for i in range(NX)]); nv=len(dv); V=(C[:,None]+dv[None]).reshape(-1,3)
me=bpy.data.meshes.new('px'); n=len(C); F3=np.array([q for q in df if len(q)==3]); F4=np.array([q for q in df if len(q)==4]); off=(np.arange(n)*nv)[:,None,None]
f3=(F3[None]+off).reshape(-1,3); f4=(F4[None]+off).reshape(-1,4)
me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype('f').ravel()); me.loops.add(f3.size+f4.size); me.loops.foreach_set('vertex_index',np.r_[f3.ravel(),f4.ravel()].astype('i')); np_=len(f3)+len(f4); me.polygons.add(np_); me.polygons.foreach_set('loop_start',np.r_[np.arange(len(f3))*3,f3.size+np.arange(len(f4))*4].astype('i')); me.update(calc_edges=True); me.validate(); me.shade_smooth()
uv=np.array([((i+.5)/NX,(j+.5)/NY,0) for j in range(NY) for i in range(NX)]); fl=np.array([[(.12,1.,.22),(1.,.10,.08)],[(.10,.25,1.),(.12,1.,.22)]]); fc=np.array([fl[j%2][i%2] for j in range(NY) for i in range(NX)])
at=me.attributes.new('puv','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.repeat(uv,nv,0).astype('f').ravel()); at=me.attributes.new('pcol','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',np.repeat(fc,nv,0).astype('f').ravel())
px=mat('px',(.1,.1,.1),.16,0,coat=1.,coat_r=.04); k=N(px); a1=k.n('ShaderNodeAttribute',attribute_name='puv').outputs['Vector']; a2=k.n('ShaderNodeAttribute',attribute_name='pcol').outputs['Vector']
im=k.n('ShaderNodeTexImage',{'Vector':a1},interpolation='Closest'); im.image=bpy.data.images.load(IMG+'/sens/s0000.png'); im.image.source='SEQUENCE'; im.image_user.frame_duration=NF; im.image_user.frame_start=0; im.image_user.frame_offset=-1; im.image_user.use_auto_refresh=True
flt=k.n('ShaderNodeVectorMath',{0:a2,1:(1.25,1.25,1.25)},operation='MULTIPLY'); fl2=k.n('ShaderNodeVectorMath',{0:flt.outputs[0],1:(.42,.42,.42)},operation='ADD')
em=k.n('ShaderNodeVectorMath',{0:im.outputs[0],1:fl2.outputs[0]},operation='MULTIPLY'); k.l(em.outputs[0],k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value=3.0
bc=k.n('ShaderNodeVectorMath',{0:a2,1:(.35,.35,.35)},operation='MULTIPLY'); k.l(bc.outputs[0],k.b.inputs['Base Color']); me.materials.append(px); link(bpy.data.objects.new('px',me))
mesh('die',[(-34,-34,ZS-.05),(34,-34,ZS-.05),(34,34,ZS-.05),(-34,34,ZS-.05)],[(0,1,2,3)],[mat('die',(.03,.03,.05),.25,.9)])
# ---------- the room
TY=CY-PH/2-.5
wood=mat('wood',(.1,.05,.03),.30,coat=.5,coat_r=.12); k=N(wood); tc=k.n('ShaderNodeTexCoord').outputs['Object']; mp=k.n('ShaderNodeMapping',{'Vector':tc,'Scale':(.006,.1,.1)}).outputs[0]; k.l(k.ramp(k.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.2,'Detail':3.,'Distortion':.6}).outputs[0],[(.3,(.03,.012,.007)),(.55,(.11,.045,.02)),(.75,(.18,.08,.035))]),k.b.inputs['Base Color'])
mesh('table',[(-900,TY,-520),(900,TY,-520),(900,TY,500),(-900,TY,500)],[(0,1,2,3)],[wood])
def yl(o,x,z,y=None,s=1): o.rotation_euler=(-math.pi/2,0,0); o.location=(x,TY if y is None else y,z); o.scale=(s,s,s); return o
cloth=[(.02,.10,.12),(.45,.20,.05),(.30,.035,.03)]
for i,(w,d,h) in enumerate([(210,150,26),(190,140,20),(200,135,24)]):   # books the phone leans on
    y=[0,26,46][i]; o=rbox('bk',w,d,h,3,mat('bk%d'%i,cloth[i],.6,sheen=.3),.6); yl(o,75+[0,8,-6][i],-95,TY+y)
    o=rbox('pg',w-5,d-2,h-5,1,mat('pg%d'%i,(.75,.66,.50),.8),0); yl(o,77+[0,8,-6][i],-93,TY+y+2.5)
yl(lathe('mug',[(0,0),(30,0),(35,4),(37,82),(34.5,82),(32,7),(0,5)],m=mat('mug',(.62,.22,.10),.3,coat=.6),bevel=.6),118,-20,s=.8)
# lantern: paper globe, warm
lan=mat('lan',(.75,.22,.05),.7,emit=.8,ecol=(1,.23,.025)); yl(lathe('lantern',[(0,0),(20,0)]+[(16+31*math.sin(math.pi*(i/36))**.7+(1.3 if i%3 else -.6),2+96*i/36) for i in range(1,36)]+[(20,100),(0,100)],m=lan,seg=64),-62,-105,s=.95); 
for z in(8,24,40,56,72,88): pass
def disc(x,y,z,r,c,e): 
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=8,radius=r,location=(x,y,z)); o=bpy.context.object; o.data.materials.append(mat('b',c,1,emit=e,ecol=c))
for i in range(46):  # string lights on the far wall
    x=-420+i*19+rng.uniform(-6,6); y=70+55*math.sin(i*.45)+[0,150,-60][i%3]+rng.uniform(-14,14); disc(x,y,-620+rng.uniform(-60,60),4.5,[(1,.45,.12),(1,.62,.28),(.25,.5,1)][i%3 if i%5 else 2],7)
mesh('wall',[(-1400,-500,-760),(1400,-500,-760),(1400,1100,-760),(-1400,1100,-760)],[(0,1,2,3)],[mat('wall',(.06,.075,.19),.9)])
# the cat's window, behind us: it lights the phone and shows in the glass
win=bpy.data.materials.new('win'); win.use_nodes=True; k=N(win); ti=k.n('ShaderNodeTexImage'); ti.image=bpy.data.images.load(IMG+'/window.png'); e=k.n('ShaderNodeEmission',{'Color':ti.outputs[0],'Strength':5.}); k.l(e.outputs[0],win.node_tree.nodes['Material Output'].inputs[0])
wm=bpy.data.meshes.new('win'); wm.from_pydata([(150,-70,560),(-150,-70,560),(-150,463,560),(150,463,560)],[],[(0,1,2,3)]); u=wm.uv_layers.new(); u.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); wm.materials.append(win); wo=link(bpy.data.objects.new('win',wm)); wo.location=(-150,0,0)
bg=S.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.10,.16,.42,1); bg.inputs[1].default_value=.35
area('warm',(-230,150,170),(10,-30,0),120,1.8e6,(1,.55,.24))
area('cool',(260,220,220),(20,-20,0),150,.75e6,(.42,.60,1.))
area('edge',(150,60,-170),(40,-20,0),60,9e5,(1,.6,.3),sy=200)
# ---------- the light that travels in
def point(n,e,c,r):
    l=bpy.data.lights.new(n,'POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; return link(bpy.data.objects.new(n,l))
PL=point('pulse',2600,(1,.72,.38),.8); GL=point('glow',0,(.75,.7,1.),6.); GL.location=(0,0,ZS+14); FILL=point('fill',420,(.35,.45,1.),2.5); FILL.visible_glossy=False; GL.visible_glossy=False
bead=mat('bead',(1,.8,.5),1,emit=60.,ecol=(1,.72,.38)); bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.3); BE=bpy.context.object; BE.data.materials.append(bead); BE.data.shade_smooth()
# trail
tr=bpy.data.materials.new('trail'); tr.use_nodes=True; k=N(tr); tr.node_tree.nodes.remove(k.b); lw=k.n('ShaderNodeLayerWeight',{'Blend':.5}); tcz=k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object']}).outputs[2]
fa=k.math('MULTIPLY',k.math('POWER',k.math('SUBTRACT',1.,lw.outputs['Facing']),2.),k.math('POWER',k.math('SUBTRACT',1.,tcz),2.)); e=k.n('ShaderNodeEmission',{'Color':(1,.62,.28,1),'Strength':k.math('MULTIPLY',fa,3.)}); ad=k.n('ShaderNodeAddShader',{0:e.outputs[0],1:k.n('ShaderNodeBsdfTransparent').outputs[0]}); k.l(ad.outputs[0],tr.node_tree.nodes['Material Output'].inputs[0])
TR=lathe('trail',[(.02,0),(.5,.0),(.38,.5),(.05,1)],m=tr,seg=32); TR.visible_shadow=False; BE.visible_shadow=False
# ---------- camera: one move
cam=camera(35); cd=cam.data; cd.dof.use_dof=True; cd.clip_start=.02
KP=spline([0,.6,1.25,1.7,2.2,2.75,3.3,4.1,5.6],[(74,-10,214),(54,-4,150),(12,-1,42),(-1.2,1.4,9),(.6,-.4,-6),(-.8,.6,-18.5),(.9,-.6,-28),(1.5,1.,-36.5),(5.5,-13.5,-54.5)])
KT=spline([0,.6,1.25,1.8,3.0,4.1,5.6],[(1,-30,0),(3,-19,0),(.2,-.6,-2),(0,0,-30),(0,0,-62),(0,-.3,-62),(1.9,-4.6,-62)])
KL=spline([0,1.25,2.2,3.,4.1,5.6],[44,40,26,26,30,36])
KR=spline([0,1.4,3.0,4.3,5.6],[6,3,10,0,-6])
KB=spline([0,.55,1.2,1.75,2.2,HIT],[190,112,44,5,-22,ZS+.4])
def state(t,f):
    p,q=KP(t),KT(t); aim(cam,p,q,float(KR(t)),(0,1,0)); cd.lens=float(KL(t))
    inside=smooth(t,1.5,2.0); d=(Vector(q)-Vector(p)).length
    ff=(Vector(p)-Vector((0,0,1))).length*(1-inside)+inside*max(6,float(p[2])-(float(KB(t)) if t<HIT else ZS)); cd.dof.focus_distance=ff
    cd.dof.aperture_fstop=cd.lens/1000/float(np.interp(t,[0,.8,1.3,1.8,2.5,4.2,5.6],[14,9,1.6,.35,.35,.25,.5]))
    z=float(KB(t)); b=max(0,1-max(0,t-HIT)*9); side=max(0,(z-3)/257); x,y=-60*side**1.3,70*side
    PL.location=(x,y,z+.6 if t<HIT else ZS+1.5); BE.location=TR.location=(x,y,z); PL.data.energy=2600*b+ (9000*math.exp(-((t-HIT)/.09)**2)); BE.scale=(max(.001,b),)*3; TR.scale=(b+.001,b+.001,(26 if z<3 else 60)*max(.01,b)); TR.rotation_euler=(-.27*min(1,side*20),-.22*min(1,side*20),0)
    GL.data.energy=7500*smooth(t,HIT,HIT+.8); FILL.location=(3,4,min(float(p[2])+1.0,1e3)); FILL.data.energy=700*inside
for f in range(NF):
    state(f/FPS,f); key(cam,f,'location','rotation_quaternion'); cd.keyframe_insert('lens',frame=f); cd.dof.keyframe_insert('focus_distance',frame=f); cd.dof.keyframe_insert('aperture_fstop',frame=f)
    key(PL,f,'location'); key(BE,f,'location','scale'); key(TR,f,'location','scale','rotation_euler'); key(FILL,f,'location')
    for l in(PL,GL,FILL): l.data.keyframe_insert('energy',frame=f)
S.render.use_motion_blur=True; S.render.motion_blur_shutter=.5
main(None,'tech')
