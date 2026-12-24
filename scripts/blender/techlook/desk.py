"""School play zoom, told with a cardboard theatre, a phone and a sensor.  python3 desk.py <hook|crop|lens|kidpic|stagepic> <pct> <spp> <out>"""
from cabin import *; from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
import os, re; HERE=os.path.dirname(os.path.abspath(__file__)); w=s.world.node_tree.nodes['Background']; PW,PH=4.2,PHH if 'PHH' in globals() else 4.2*2300/1080
def emis(n,c,st): return mat(n,c,.5,emit=st,ecol=c)
def star2(p,r1=1.75,r2=.86):
    "2D rounded five-point star in the y,z plane"
    y,z=p[:,1],p[:,2]; a=np.arctan2(y,z); q=np.pi/5; a=np.abs((a+q)%(2*q)-q); r=np.hypot(y,z); px,py=r*np.sin(a),r*np.cos(a); A=np.array((0,r1)); B=np.array((r2*math.sin(q),r2*math.cos(q))); d=B-A; n=np.array((d[1],-d[0]))/np.linalg.norm(d); n=-n if n@A<0 else n; return (px-A[0])*n[0]+(py-A[1])*n[1]
def curtain(x0,x1,y,z0,z1,m,amp=.35,f=2.2,res=260):
    xs=np.linspace(x0,x1,res); V=[];F=[]; n=26
    for j in range(n):
        u=j/(n-1)
        for x in xs: V.append((x,y+amp*(.45+.55*u)*np.sin(x*f*2+.7*np.sin(x*1.3))+.10*np.sin(x*9),z1+(z0-z1)*u))
    for j in range(n-1): F+=[(j*res+i,j*res+i+1,(j+1)*res+i+1,(j+1)*res+i) for i in range(res-1)]
    return mesh('curt',V,F,[m],sharp=80)
def rb(n,c,h,m,b=.08): o=lib.rbox(n,2*h[0],2*h[1],2*h[2],b*1.5,m,b*.6,4,-h[2]); o.location=c; return o
def blocky(im,n,crop=None,noise=9):
    "what a small patch of the sensor holds once it is stretched: few samples, soft, noisy"
    a=im.convert('RGB').resize((n,n*4//3),Image.BOX); q=np.random.default_rng(1); b=np.clip(np.asarray(a).astype(float)+q.normal(0,noise,(n*4//3,n,3)),0,255).astype(np.uint8); return Image.fromarray(b)
def tiles(img,nx,ny,w_,mz=0.,parent=None,gap=.90,h=.10):
    "a light sensor drawn as square cells, each one the colour that landed on it"
    a=np.asarray(img.convert('RGB').resize((nx,ny),Image.BOX)).astype(float)/255; a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); c=w_/nx; R=parent or empty('sens'); V=[];F=[];C=[]
    me=bpy.data.meshes.new('cells'); g=c*gap/2
    for j in range(ny):
        for i in range(nx):
            x,y=(i+.5-nx/2)*c,(ny/2-j-.5)*c; k=len(V); V+=[(x+sx*g*t_,y+sy*g*t_,z) for z,t_ in((0,1),(h*.75,1),(h,.88)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
            fs=[(k+8,k+9,k+10,k+11)]+[(k+4*l+q_,k+4*l+(q_+1)%4,k+4*l+4+(q_+1)%4,k+4*l+4+q_) for l in(0,1) for q_ in range(4)]; F+=fs; C+=[a[j,i]]*len(fs)
    me.from_pydata(V,[],F); at=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); buf=np.ones((len(me.loops),4),np.float32); li=0
    for f_,c_ in zip(me.polygons,C): buf[f_.loop_start:f_.loop_start+f_.loop_total,:3]=c_
    at.data.foreach_set('color',buf.ravel()); m=mat('cell',(.5,.5,.5),.25,coat=.5); k=N(m); v=k.n('ShaderNodeVertexColor'); v.layer_name='Col'; k.l(v.outputs[0],k.b.inputs['Base Color']); k.l(v.outputs[0],k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value=.75; me.materials.append(m); o=link(bpy.data.objects.new('cells',me)); o.parent=R; o.location.z=mz; return R
def scrmat(img,st=1.15):
    m=mat('screen',(0,0,0),.06,coat=1.,coat_r=.02); k=N(m); t=k.n('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{HERE}/ui_{img}.png'); k.l(t.outputs[0],k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value=st; return m
def phone(img='hook'):
    "local space: x right, y up, z out of the glass (glass top at z=0)"
    r=empty('phone'); fr=lib.rbox('pframe',PW+.24,PH+.24,.36,.50,mat('pfr',(.60,.58,.55),.25,1.),.09,14,-.37); fr.parent=r
    gl=lib.rbox('pblack',PW+.13,PH+.13,.02,.46,mat('pbl',(.004,.004,.006),.05,coat=1.),.008,14,-.018); gl.parent=r
    a=[]; R=.40
    for cx,cy,s0 in((PW/2-R,PH/2-R,0),(-PW/2+R,PH/2-R,90),(-PW/2+R,-PH/2+R,180),(PW/2-R,-PH/2+R,270)):
        for i in range(15): q=math.radians(s0+90*i/14); a.append((cx+R*math.cos(q),cy+R*math.sin(q),.0045))
    o=mesh('pscreen',a,[tuple(range(len(a)))],[scrmat(img)],smooth=False); uv=o.data.uv_layers.new(); 
    for l in o.data.loops: v=o.data.vertices[l.vertex_index].co; uv.data[l.index].uv=(v.x/PW+.5,v.y/PH+.5)
    o.parent=r; return r
FN=lambda n,z:ImageFont.truetype(f'{HERE}/../../cover/InterDisplay-Bold.otf',z)
TAN=RED; CARD=nbump(mat('card',(.70,.50,.31),.85),40,.18,.012); FELT=lambda n,a,b:fabric(n,a,b,22.,.018,rough=.95,sheen=.7)
YEL=nbump(mat('foam',(1.,.17,.012),.62,sheen=.5),22,.22,.02)
TEAL=(.016,.205,.205)
def ground(z=0.,col=TEAL): mesh('tb',[(-90,-90,z),(90,-90,z),(90,90,z),(-90,90,z)],[(0,1,2,3)],[nbump(mat('table',col,.42,coat=.25,coat_r=.3),60,.10,.006)])
def kid(loc,yaw=-90,k=1.):
    "a child in a home-made star costume; feet at local z -3.12"
    R=empty('kid'); wht=fabric('tights',(.84,.82,.78),(.95,.94,.9),20.,.012); sk=skin('kskin',(.62,.32,.20),(.50,.23,.13),(.72,.32,.22),.09); face=ell((.18,0,.05),(.66,.72,.74))
    edge=lambda p:(lambda d,e_:np.minimum(np.maximum(d,e_),0)+np.hypot(np.maximum(d,0),np.maximum(e_,0))-.36)(star2(p,1.86,1.0)+.26,np.abs(p[:,0])-.10)
    f=sub(.07,edge,ell((.30,0,.05),(.80,.78,.80))); sculpt('star',lambda p:f(p)+.03*np.exp(-((star2(p,1.86,1.)+.12)/.03)**2)*(p[:,0]>.2),(-.8,-2.4,-2.2),(.8,2.4,2.4),.022,YEL,R)
    sculpt('kface',U(.10,face,ell((.80,0,-.06),(.10,.10,.09)),ell((.56,.40,-.14),(.19,.19,.18)),ell((.56,-.40,-.14),(.19,.19,.18))),(-.6,-.9,-.8),(1.,.9,.9),.016,sk,R)
    for q in(-1,1):
        sculpt('keye',ell((.785,q*.26,.17),(.05,.070,.095)),(.6,q*.26-.12,0),(.92,q*.26+.12,.32),.008,M['eye'],R); b=tube('kbr',[(.74,q*.28+.11*(u-.5)*2,.42-.05*(u-.5)**2*4) for u in np.linspace(0,1,10)],.018,M['hair']); b.parent=R
        sculpt('kleg',U(.12,cap((-.02,q*.42,-1.1),(-.02,q*.46,-2.85),.23,.20)),(-.5,q*.45-.5,-3.2),(.5,q*.45+.5,-.7),.025,wht,R); sculpt('kshoe',inter(.04,ell((.12,q*.46,-3.0),(.40,.25,.24)),plane((0,0,-1),3.12)),(-.5,q*.46-.4,-3.3),(.7,q*.46+.4,-2.6),.02,BM,R)
        a0,a1,a2=np.array((.0,q*1.35,-.25)),np.array((.12,q*2.05,.05)),np.array((.18,q*2.42,.72)); sculpt('karm',U(.12,cap(a0,a1,.17,.15),cap(a1,a2,.15,.12)),(-.4,min(q*1.2,q*2.8),-.7),(.6,max(q*1.2,q*2.8),1.2),.022,wht,R); sculpt('khand',U(.05,ell(a2+(0,0,.12),(.12,.16,.17)),cap(a2+(0,-q*.10,.12),a2+(.0,-q*.24,.22),.055,.05)),tuple(a2-.4),tuple(a2+.5),.014,sk,R)
    X=lambda y,z:.19+.66*math.sqrt(max(0,1-(y/.72)**2-((z-.05)/.74)**2)); ys=np.linspace(-.27,.27,18); t=tube('ksm',[(X(y,-.36+.13*(abs(y)/.27)**2)+.012,y,-.36+.13*(abs(y)/.27)**2) for y in ys],.034,M['mouth']); t.parent=R
    R.location=loc; R.rotation_euler=(0,0,math.radians(yaw)); R.scale=(k,)*3; return R
def theatre(y=0.):
    "a stage made of cardboard and felt; front edge at y, floor z=0, 16 wide"
    vel=FELT('vel',(.30,.030,.045),(.52,.07,.08)); 
    rb('floor',(0,y+5,-.5),(9.2,5.2,.5),CARD,.12); rb('back',(0,y+10,6.5),(9.2,.14,7.),nbump(mat('bkw',(.012,.028,.085),.85,sheen=.3),30,.15,.01),.05)
    for x in(-9.0,9.0): rb('side',(x,y+5,6.5),(.16,5.2,7.),CARD,.05)
    arch=mesh; rb('top',(0,y+.2,12.6),(9.4,.3,1.3),CARD,.12); [rb('post',(q*8.7,y+.2,5.6),(.75,.3,6.),CARD,.12) for q in(-1,1)]
    curtain(-8.6,-5.4,y+.9,.05,12,vel,.30,2.6); curtain(5.4,8.6,y+.9,.05,12,vel,.30,2.6); curtain(-8.6,8.6,y+.55,9.9,12,vel,.22,2.0)
    m=sculpt('moon',sub(.05,ell((0,0,0),(1.5,.16,1.5)),ell((.9,0,.45),(1.25,.6,1.25))),(-1.9,-.4,-1.9),(1.9,.4,1.9),.03,WM); m.location=(-3.3,y+7.5,8.0); tube('str',[(-3.6,y+7.5,9.3),(-3.6,y+7.5,13)],.03,KM)
    g=np.random.default_rng(5)
    for x,z,k in((3.6,8.6,.34),(1.4,9.3,.24),(4.7,6.6,.26),(-1.0,8.4,.22),(-4.9,5.6,.24)):
        o=sculpt('pst',inter(.03,lambda p:star2(p,1.6,.72),lambda p:np.abs(p[:,0])-.14),(-.3,-1.8,-1.8),(.3,1.8,1.8),.05,WM); o.scale=(k,)*3; o.rotation_euler=(g.uniform(-.3,.3),0,math.radians(90)); o.location=(x,y+8,z); tube('str',[(x,y+8,z+k*1.4),(x,y+8,13)],.02,KM)
    for x,k_,yy in((-4.1,1.,6.),(4.2,1.15,6.6)):
        o=sculpt('ctree',U(.1,*[ell((0,0,3.4+a),(r,.13,r*.8)) for a,r in((0,1.4),(1.0,1.15),(1.9,.8))]),(-1.9,-.4,1.8),(1.9,.4,6.6),.045,FELT('tr%d'%(x>0),(.02,.22,.17),(.05,.34,.26))); o.location=(x,y+yy,0); o.scale=(k_,1,k_); rb('ctk',(x,y+yy,1.2),(.22,.10,1.2),CARD,.03)
    bl=emis('bulb',(1.,.62,.26),9.)
    for i in range(13): x=-7.8+i*1.3; o=lathe('bulb',[(0,-1.1),(.6,-.8),(1,0),(.7,.7),(0,1)],seg=20,m=bl); o.scale=(.21,)*3; o.location=(x,y-.28,12.55+.22*math.cos(i*3.1416)); o=lathe('sock',[(0,0),(.12,0),(.12,.22),(0,.22)],seg=20,m=KM); o.location=(x,y-.28,12.72+.22*math.cos(i*3.1416))
    return kid((0,y+3.6,3.14))
def pics():
    return Image.open(f'{HERE}/pic_kid.png').convert('RGB'),Image.open(f'{HERE}/pic_stage.png').convert('RGB')
def camui(img,out,zoom):
    W,H=1080,2300; im=Image.new('RGB',(W,H),(6,6,8)); im.paste(img.convert('RGB').resize((1080,1440),Image.BICUBIC),(0,300)); d=ImageDraw.Draw(im,'RGBA')
    for i,z in enumerate(('1x','2x','10x')): on=z==zoom; x=540+(i-1)*210; r=88 if on else 64; d.ellipse((x-r,1590-r,x+r,1590+r),fill=(255,112,28,255) if on else (10,12,18,170)); d.text((x,1590),z,font=FN('InterDisplay-Bold',70 if on else 50),fill=(255,)*3,anchor='mm')
    d.ellipse((420,1870,660,2110),outline=(255,)*3,width=12); d.ellipse((446,1896,634,2084),fill=(235,40,36)); im.save(out)
def day(sunp=2.7,d=(.55,.45,-.72),t=(0,0,0),k=1.):
    lightset(sunp,d,t); 
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.data.type=='AREA': o.location=np.array(t)+(np.array(o.location)-np.array(t))*k; o.data.size*=k; o.data.size_y*=k; o.data.energy*=k*k
def picset(): ground(-1.); K_=theatre(); lamp((0,3,3),k=1.8); backdrop(24.); area('wallglow',(5,13,20),(3,24,12),5,1500,(1,.62,.32)); s.render.resolution_y=1440; cam.data.dof.use_dof=False; return K_
def kidcam(): cam.data.lens=85; aim(cam,(.4,-15,2.6),(0,3.6,1.8))
def stagecam(): cam.data.lens=18; aim(cam,(0,-19,5.6),(0,3.6,5.0))
def shot_kidpic(): picset(); kidcam()
def shot_stagepic(): picset(); stagecam()
def fseat(x,y,z,k=1.):
    r=empty('fs'); r.location=(x,y,z); r.scale=(k,)*3; m=bpy.data.materials.get('fseat') or FELT('fseat',(.010,.045,.40),(.03,.12,.66)); 
    if 'fs' in MEM: a,b=[link(bpy.data.objects.new('fs',q)) for q in MEM['fs']]
    else: a=sculpt('fsb',lambda p:rbox((0,0,1.6),(1.15,.26,1.35),.24)(p)+.035*np.exp(-((np.abs(p[:,0])-.78)/.04)**2),(-1.4,-.5,0),(1.4,.5,3.2),.03,m); b=sculpt('fss',rbox((0,.85,.75),(1.1,.9,.26),.22),(-1.4,-.3,.3),(1.4,2.,1.2),.03,m); MEM['fs']=[a.data,b.data]
    for q in(a,b): q.parent=r
    for q in(-1,1): o=lib.rbox('leg',.14,1.3,1.25,.05,CARD,.02,z0=0); o.location=(q*1.22,.5,0); o.parent=r
MEM={}
def grouped(fn,loc,k,yaw=0):
    a=set(bpy.data.objects); fn(); G=empty('grp'); 
    for o in set(bpy.data.objects)-a: 
        if o.parent is None and o is not G: o.parent=G
    G.location=loc; G.scale=(k,)*3; G.rotation_euler=(0,0,math.radians(yaw)); return G
def backdrop(y=30.,c=(.016,.135,.140)): mesh('bd',[(-90,y,-2),(90,y,-2),(90,y,80),(-90,y,80)],[(0,1,2,3)],[mat('bd',c,.8)])
def edge(t,k=1.): return area('strip',tuple(np.array(t)+np.array((-8,-9,3))*k),tuple(t),.7*k,520*k*k,(1,.95,.88),9*k)
def lamp(t=(0,0,0),d=(.62,.50,-.60),p=4.3,k=1.):
    "one warm desk lamp from the left, a cool room behind it"
    l=bpy.data.lights.new('sun','SUN'); l.energy=p; l.color=(1.,.80,.56); l.angle=.13; o=link(bpy.data.objects.new('sun',l)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(d).to_track_quat('-Z','Y'); w.inputs[0].default_value=(.50,.72,.95,1); w.inputs[1].default_value=.60; t=np.array(t); area('soft',tuple(t+np.array((-9,5,12))*k),tuple(t),8*k,1300*k*k,(1,.90,.76)); area('edge',tuple(t+np.array((11,3,5))*k),tuple(t),5*k,700*k*k,(1.,.74,.48))
def phone2(ui,z='zoom'):
    P=phone(z); g=bpy.data.objects['pframe']
    for (y,l) in((2.6,.62),(1.55,.9),(.35,.9)): o=lib.rbox('btn',.10,l,.13,.04,g.data.materials[0],.02,z0=-.255); o.parent=P; o.location=(-(PW/2+.13),y,0)
    o=lib.rbox('btn',.10,1.4,.13,.04,g.data.materials[0],.02,z0=-.255); o.parent=P; o.location=(PW/2+.13,1.3,0); [ (lambda q:(setattr(q,'parent',P),setattr(q,'location',(xx,yy,0))))(lib.rbox('ant',.012 if abs(yy)>PH/2 else .02,.05 if abs(yy)<PH/2 else .02,.30,.004,KM,.002,z0=-.34)) for xx,yy in((PW/2+.125,PH/2-.9),(-(PW/2+.125),PH/2-.9),(PW/2+.125,-PH/2+.9),(-(PW/2+.125),-PH/2+.9))]; o=lathe('sel',[(0,.001),(.085,.001),(.085,.006),(0,.006)],seg=40,m=mat('sel',(.005,.008,.02),.05,coat=1.)); o.parent=P; o.location=(0,PH/2-.30,0); return P
def shot_hook():
    K,S_=pics(); camui(blocky(K,30,noise=7).resize((1080,1440),Image.BICUBIC),f'{HERE}/ui_zoom.png','10x'); ground(-1.); grouped(lambda:theatre(0.),(3.7,9.,-1.+.80),.80,-6); lamp((0,0,2),k=1.6); backdrop(24.); area('wallglow',(5,13,16),(3,24,10),4,900,(1,.62,.32))
    P=phone2(0); P.scale=(1.05,)*3; P.rotation_euler=(math.radians(77),math.radians(0),math.radians(13)); P.location=(-1.5,-5.2,3.62); st=lib.rbox('stand',2.6,1.5,.7,.25,brushed('stand',(.75,.60,.42),.3),.12); st.location=(-1.35,-4.3,-1.); st.rotation_euler=(0,0,math.radians(13))
    e_=glasslens(1.0,.35,.25,(2.75,-10.2,-.02)); e_.rotation_euler=(math.radians(62),0,math.radians(-24))
    for x,y in((3.4,-6.4),(2.3,-7.2)): o=lathe('screw',[(0,0),(.16,0),(.22,.05),(.22,.16),(.17,.20),(.07,.20),(.05,.15),(0,.15)],seg=40,m=brushed('scr',(.8,.8,.8),.2)); o.location=(x,y,-1.)
    shoot((1.6,-24.5,6.4),(.12,0,3.70),42.5,(-1.5,-5.6,3.8),.075)
def sensor_base(w_,h_):
    rb('pcb',(0,0,-.35),(w_/2+.5,h_/2+.5,.18),KM,.14); rb('rim',(0,0,-.10),(w_/2+.16,h_/2+.16,.10),mat('rim',(.98,.66,.26),.25,1.),.06)
    for x in np.arange(-w_/2-.3,w_/2+.31,.34):
        for y in(-h_/2-.33,h_/2+.33): rb('pad',(x,y,-.17),(.09,.11,.04),bpy.data.materials['rim'],.02)
def cells(mm=.35):
    for m in bpy.data.materials:
        if m.name.startswith('cell'): principled(m).inputs['Emission Strength'].default_value=mm
def shot_crop():
    K,S_=pics(); nx,ny=48,64; W0=6.6; tiles(S_,nx,ny,W0,h=.12); sensor_base(W0,W0*ny/nx); ground(-.55); c=W0/nx; W_,H_=S_.size; kx,ky=PATCH; n_,m_=9,12; a=W_/nx; x0,y0=int(round(kx*nx-n_/2)),int(round(ky*ny-m_/2)); crop=S_.crop((int(x0*a),int(y0*a),int((x0+n_)*a),int((y0+m_)*a)))
    cx,cy=(x0+n_/2-nx/2)*c,(ny/2-y0-m_/2)*c; hx,hy=n_*c/2,m_*c/2; B_=empty('big'); BL=np.array((.35,1.9,4.7)); tl=math.radians(30); tiles(crop,n_,m_,4.0,parent=B_,h=.55); B_.location=tuple(BL); B_.rotation_euler=(tl,0,0)
    base=[(cx-hx,cy-hy,.17),(cx+hx,cy-hy,.17),(cx+hx,cy+hy,.17),(cx-hx,cy+hy,.17)]; tube('fr',base+base[:2],.055,RM); Rw=np.array(Matrix.Rotation(tl,3,'X')); BW,BH=2.0,2.0*12/9; top=[tuple(Rw@np.array(p)+BL) for p in((-BW,-BH,.1),(BW,-BH,.1),(BW,BH,.1),(-BW,BH,.1))]; [tube('ln',[p,q],.038,RM) for p,q in zip(base,top)]; tube('fr2',top+top[:2],.055,RM); cells()
    day(2.8,(.62,.40,-.72),(0,0,1),1.3); shoot((-3.6,-15.5,13.2),(.1,.35,1.7),46,(0,0,2.6),.09,-6)
def glasslens(r,t1,t2,loc,rot_=(0,0,0)):
    gl=bpy.data.materials.get('lensg')
    if not gl:
        gl=mat('lensg',(.93,.985,1.),.0,trans=1.,ior=1.30,coat=0.); k=N(gl); out=gl.node_tree.nodes['Material Output']; lp=k.n('ShaderNodeLightPath'); k.l(k.n('ShaderNodeMixShader',{0:lp.outputs['Is Shadow Ray'],1:k.b.outputs[0],2:k.n('ShaderNodeBsdfTransparent',{'Color':(.80,.90,.93,1)}).outputs[0]}).outputs[0],out.inputs[0])
    e_=empty('le'); e_.location=loc; q=np.linspace(0,1,30); o=lathe('lens',[(r*u,t1*(1-u*u)+.05) for u in q]+[(r*u,-t2*(1-u*u)-.05) for u in q[::-1]],seg=128,m=gl,sharp=40); o.parent=e_; g=lathe('lring',[(r-.03,-.26),(r+.22,-.26),(r+.28,-.20),(r+.28,.20),(r+.22,.26),(r-.03,.26),(r-.03,-.26)],seg=128,m=bpy.data.materials.get('ringm') or mat('ringm',(.05,.052,.058),.5,.6),sharp=40); g.parent=e_; h=lathe('lr2',[(r+.275,-.05),(r+.30,-.05),(r+.30,.05),(r+.275,.05)],seg=128,m=RM,sharp=40); h.parent=e_; return e_
def shot_lens():
    K,S_=pics(); nx,ny=48,64; W0=6.; tiles(K,nx,ny,W0,h=.12); sensor_base(W0,W0*ny/nx); ground(-.55); hx,hy=W0/2,W0*ny/nx/2
    for z,r_ in((4.0,1.55),(5.7,1.95),(7.6,2.45)): glasslens(r_,.62,.42,(0,1.2,z))
    for sx in(-1,1):
        for sy in(-1,1): tube('ray',[(sx*2.05,1.2+sy*1.6,14.),(sx*2.05,1.2+sy*1.6,7.6),(sx*1.25,1.05+sy*1.0,5.7),(sx*.95,.95+sy*.85,4.0),(sx*hx,sy*hy,.16)],.045,RM)
    for p in((3.9,1.2),): tube('post',[(p[0],p[1],-.5),(p[0],p[1],8.6)],.13,brushed('post',(.80,.80,.80),.25)); [tube('arm',[(p[0],p[1],z),(r_+.2,1.2,z)],.09,bpy.data.materials['post']) for z,r_ in((4.0,1.55),(5.7,1.95),(7.6,2.45))]
    cells(); day(2.8,(.62,.40,-.72),(0,0,1),1.3); shoot((-4.6,-17.5,13.0),(.15,.5,2.7),46,(0,0,1.2),.12,-4)
PATCH=(.5,.60)
if __name__=='__main__':
    n=sys.argv[1]; globals()['shot_'+n](); s.render.resolution_percentage=int(sys.argv[2]); s.cycles.samples=int(sys.argv[3]); s.render.filepath=sys.argv[4]; print('built',round(time.process_time(),1),flush=True); q=time.time(); bpy.ops.render.render(write_still=True); print('T',round(time.time()-q,1),flush=True)
