"""A pencil sketch becomes a city bike that rolls off through its own light and finds its name. 1 unit = 5 cm. Everything is set by update(t).
python bike_film.py at t1,t2 pct spp outdir | anim first last spp outdir [pct] | pen | cues"""
from room import *
import json
from PIL import Image,ImageDraw,ImageFont
NAME,LINE=os.environ.get('NAME','rullvik'),'Find your line.'
PAGE=(.72,.75,.80); YEL=(.86,.47,.018)
G=setup(PAGE,((.3,.3,.3),(.3,.3,.3)),wall=(.2,.2,.2)); S=G.S
for n_ in('sheet','wallp','desk'): bpy.data.objects.remove(bpy.data.objects[n_])
Y=-20.; K=empty('K'); K.location=(0,Y,0); DUR=17.6
def par(o,p): o.parent=p; return o
def V4(m,name,v): n=m.node_tree.nodes.new('ShaderNodeValue'); n.name=name; n.outputs[0].default_value=v; return n.outputs[0]
def setn(m,name,v): m.node_tree.nodes[name].outputs[0].default_value=v
alu=mat('alu',(.80,.81,.83),.26,1.); dark=mat('dark',(.018,.019,.023),.5); rub=mat('rubber',(.022,.023,.026),.72); steel=mat('steel',(.75,.76,.78),.2,1.); soft_=mat('softm',(.026,.027,.031),.6,sheen=.25)
paint=mat('paint',(.80,.81,.83),.26,1.,coat_r=.2); n=N(paint); e=n.math('SUBTRACT',V4(paint,'x',-60.),n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeTexCoord').outputs['Object']}).outputs[0]); f=n.n('ShaderNodeMapRange',{'Value':e,'From Min':0.,'From Max':.12}).outputs[0]
n.l(n.n('ShaderNodeMix',{0:f,6:(.80,.81,.83,1),7:(*YEL,1)},data_type='RGBA').outputs[2],n.b.inputs['Base Color']); n.l(n.math('SUBTRACT',1.,f),n.b.inputs['Metallic']); n.l(n.math('ADD',.26,n.math('MULTIPLY',f,.12)),n.b.inputs['Roughness'])
lampM=mat('lampm',(.85,.86,.88),.3,emit=0.,ecol=(1.,.86,.62)); redM=mat('redm',(.45,.02,.02),.3,emit=0.,ecol=(1.,.05,.03))
R=7.; H1,H2=(-10.5,0,R),(11.5,0,R); BB=(-1.6,0,5.6)
TB=[]                                                       # tubes that grow: (object, start, length of time, direction)
def line(P,k=40): P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],k); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],1)
def rc(P,r,n=9):
    P=[np.array(p,float) for p in P]; o=[P[0]]
    for a_,p,b_ in zip(P,P[1:],P[2:]):
        u,v=(a_-p),(b_-p); r1=min(r,.45*np.linalg.norm(u),.45*np.linalg.norm(v)); u/=np.linalg.norm(u); v/=np.linalg.norm(v)
        o+=[p+u*r1*(1-q)**2+v*r1*q**2 for q in np.linspace(0,1,n)]
    return np.array(o+[P[-1]])
def T_(nm,P,r,m,t0,d,rad=None,k=60): o=par(tube(nm,line(P,k),r,m,16,rad=rad),K); TB.append((o,t0,d)); return o
J=(-2.95,0,10.65); HT,HB=(8.05,0,16.9),(8.78,0,14.55)
T_('main',[HT[:1]+(0,16.2),J],.50,paint,4.9,.9); T_('seat',[BB,(-4.35,0,17.0)],.46,paint,5.0,.9); T_('down',[(8.62,0,15.0),BB],.58,paint,5.1,.9); T_('head',[HB,HT],.62,paint,4.7,.5)
for s in(-1,1):
    T_(f'stay{s}',rc([(J[0]+.2,s*.10,J[2]+.1),(-4.3,s*.95,9.95),(-10.5,s*.95,7.0)],1.4),.24,paint,5.3,.8); T_(f'cs{s}',rc([(-1.7,s*.25,5.6),(-3.1,s*.95,5.8),(-10.5,s*.95,7.0)],1.2),.26,paint,5.4,.8)
    T_(f'fork{s}',rc([(8.72,s*.12,14.75),(8.95,s*.92,14.2),(11.5,s*.92,7.0)],1.0),.30,paint,5.2,.8)
T_('post',[(-4.3,0,16.8),(-4.86,0,19.2)],.33,alu,5.9,.4); BBS=par(lathe('bbs',[(0,-.95),(.72,-.95),(.72,.95),(0,.95)],seg=60,m=paint),K); BBS.rotation_euler=(math.pi/2,0,0); BBS.location=BB; bev(BBS,.06)
# ---------- wheels: rim, tyre, 28 spokes and a hub
WH=[]
for i,H in enumerate((H1,H2)):
    W=par(empty(f'W{i}'),K); W.location=H; c=lambda r,k=150:[(r*math.sin(a),0,r*math.cos(a)) for a in np.linspace(0,2*math.pi,k)]
    rim=par(tube('rim',c(6.28),.26,dark,12),W); ty=par(tube('tyre',c(6.62),.40,rub,16),W); st=[par(tube('stripe',[(x,s*.375,z) for x,y,z in c(6.52)],.045,mat('refl',(.75,.76,.78),.35),8),W) for s in(-1,1)]
    hub=par(lathe('hub',[(0,-.80),(.42,-.80),(.42,-.62),(.62,-.62),(.62,-.50),(.36,-.45),(.36,.45),(.62,.50),(.62,.62),(.42,.62),(.42,.80),(0,.80)],seg=60,m=dark),W); hub.rotation_euler=(math.pi/2,0,0); sp=[]
    for j in range(28):
        a=2*math.pi*j/28; s=1 if j%2 else -1; b=a+s*(1 if j%4<2 else -1)*.55; o=par(tube('sp',[(.55*math.sin(b),s*.55,.55*math.cos(b)),(6.1*math.sin(a),s*.05,6.1*math.cos(a))],.035,steel,8),W); sp.append(o)
    WH.append((W,rim,ty,st,hub,sp))
# ---------- saddle, bar, cranks, belt, lights
def loft(nm,xs,hw,zt,zb,m,k=28):
    v=[];f=[]
    for x,w,a,b in zip(xs,hw,zt,zb):
        for u in np.linspace(0,2*math.pi,k,endpoint=False): c,s=math.cos(u),math.sin(u); y=w*math.copysign(abs(c)**.75,c); z=(a+b)/2+(a-b)/2*math.copysign(abs(s)**.8,s); v.append((x,y,z))
    n_=len(xs)
    for i in range(n_-1):
        for q in range(k): f.append((i*k+q,i*k+(q+1)%k,(i+1)*k+(q+1)%k,(i+1)*k+q))
    f+=[tuple(range(k))[::-1],tuple((n_-1)*k+q for q in range(k))]; return mesh(nm,v,f,[m],sharp=60)
u=np.linspace(0,1,30); xs=-2.75+u*5.2
SAD=par(loft('saddle',xs,.32+1.22*(u**2.2)*(3-2*u**2.2)*np.clip((1-u)/.05,0,1)**.4+.0,np.zeros(30)+.32+.20*(u-.45)**2*3,np.zeros(30)-.18-.30*u**2,soft_),K)
SAD.rotation_euler=(0,0,math.pi); SAD.location=(-4.75,0,19.35)
BAR=par(empty('BAR'),K); BAR.location=(HT[0]-.12,0,17.25)
for nm,P,r_,m in(('stem',[(0,0,-.4),(-.18,0,.35),(1.1,0,.75)],.36,alu),('bar',rc([(-.9,-5.9,.75),(.6,-3.2,.75),(1.1,-1.,.75),(1.1,1.,.75),(.6,3.2,.75),(-.9,5.9,.75)],1.5),.22,dark)): par(tube(nm,line(P,60),r_,m,14),BAR)
for s in(-1,1): par(tube('grip',line([(-.93,s*6.0,.75),(-.14,s*4.45,.75)],12),.33,soft_,16),BAR)
HL=par(empty('HL'),K); HL.location=(9.15,0,16.1); HL.rotation_euler=(0,math.radians(97),0); par(lathe('hlb',[(0,-.55),(.45,-.55),(.72,-.15),(.72,.35),(.66,.40),(0,.40)],seg=80,m=dark),HL); par(lathe('hll',[(0,.41),(.56,.41),(.56,.47),(0,.47)],seg=80,m=lampM),HL)
RL=par(lathe('rl',[(0,0),(.34,0),(.34,.16),(0,.16)],seg=60,m=redM),K); RL.rotation_euler=(0,math.radians(-103),0); RL.location=(-4.86,0,18.0)
CRK=par(empty('CRK'),K); CRK.location=BB; ring=par(lathe('ring',[(1.35,-.07),(1.78,-.07),(1.78,.07),(1.35,.07)],seg=120,m=dark),CRK); ring.rotation_euler=(math.pi/2,0,0); ring.location=(0,-1.32,0)
for j in range(4): a=math.pi/4+j*math.pi/2; o=par(tube('arm4',[(0,-1.32,0),(1.45*math.cos(a),-1.32,1.45*math.sin(a))],.14,dark,8),CRK)
PED=[]; CR2=par(empty('CR2'),K); CR2.location=BB                 # the far crank grows out of the axle
for s in(-1,1):
    o=par(tube('crank',[(0,s*1.0,0),(0,s*1.62,0),(s*-.2,s*1.72,0),(s*-3.4,s*1.85,0)],.25,alu,14),CRK if s<0 else CR2); FAR=o; p=par(rbox('pedal',1.7,1.8,.34,.25,dark,.08,z0=-.17),CRK if s<0 else CR2); p.location=(s*-3.4,s*2.95,0); PED.append(p)
COG=par(lathe('cog',[(.3,-.07),(.78,-.07),(.78,.07),(.3,.07)],seg=60,m=dark),WH[0][0]); COG.rotation_euler=(math.pi/2,0,0); COG.location=(0,-1.32,0)
def belt():
    a,b=np.array([BB[0],BB[2]]),np.array([H1[0],H1[2]]); r1,r2=1.84,.84; d=b-a; L=np.linalg.norm(d); th=math.atan2(d[1],d[0]); be=math.acos((r1-r2)/L); P=[]
    for c_,r_,a0,a1 in((a,r1,th+be,th+2*math.pi-be),(b,r2,th-be,th+be)): P+=[(c_[0]+r_*math.cos(q),-1.32,c_[1]+r_*math.sin(q)) for q in np.linspace(a0,a1,40)]
    return P+[P[0]]
BELT=T_('belt',belt(),.11,rub,6.45,.9,k=220)
def grow(o,a,b): o.hide_render=b-a<1e-3; c=o.data; c.bevel_factor_mapping_start=c.bevel_factor_mapping_end='SPLINE'; c.bevel_factor_start,c.bevel_factor_end=max(0,a),min(1,b)
# ---------- the drawing: the bike from the side
UP=11.4; lineM,guideM=pencil('line',.95),pencil('guide',.55); circ=lambda H,r,a0=math.pi/2:[(H[0]+r*math.cos(a0-a),0,H[2]+r*math.sin(a0-a)) for a in np.linspace(0,2*math.pi,120)]
def even(P,st=.2): P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,s[-1],max(8,int(s[-1]/st))); return np.stack([np.interp(q,s,P[:,i]) for i in range(3)],1)
RAW=[('w0',circ(H1,R,math.pi*.75),1.25),('w1',circ(H2,R,math.pi*.75),1.2),('main',[H1,(8.05,0,16.2)],.75),('fork',rc([(7.85,0,17.6),(8.8,0,14.4),H2],1.),.45),('down',[(8.62,0,14.9),BB,H1],.85),('seat',[BB,(-4.86,0,19.1)],.5),('sad',[(-7.2,0,19.55),(-2.2,0,19.55)],.3),('bar',rc([(6.6,0,18.0),(7.5,0,18.05),(9.,0,18.0)],.4),.3)]
STK=[]; t=-.35; gap=.05; T0=3.7; k_=(T0+.35-gap*(len(RAW)-1))/sum(r[2] for r in RAW)
for nm,P,w in RAW:
    p=even(P); s=dict(n=nm,p=p,a=t,b=t+w*k_); t=s['b']+gap; s['ink']=tube('ink'+nm,[(x,-.05,z+UP) for x,y,z in p],.075,lineM,12); q=p.copy(); own=nm in('w0','w1')
    if own: q-=np.array(H1 if nm=='w0' else H2)
    s['wire']=par(tube('wi'+nm,q,.07,mat('wirem',(.05,.055,.065),.4),12),K); STK.append(s)
LIFT=dict(w0=1.7,w1=2.3); LAND=dict(w0=3.6,w1=4.0)
GD=[(tube('gd',[(x,-.05,z+UP) for x,z in P],.03,guideM,8),a,b) for P,a,b in (([(-26,0),(26,0)],-1,-.5),([(-10.5,-3),(-10.5,18)],-1,-.4),([(11.5,-3),(11.5,18)],-1,-.4),([(-10.5,-3.6),(11.5,-3.6)],1.2,2.3),([(-10.5,-3.1),(-10.5,-4.1)],1.1,1.25),([(11.5,-3.1),(11.5,-4.1)],2.2,2.35),([(-21,0),(-21,19.6)],2.6,3.5),([(-21.6,19.6),(-1,19.6)],3.3,3.7))]
numM=pencil('num',.75); NUM=[(text('0',1.8,(0,-.05,-6.0+UP),numM,'InterDisplay-Medium.otf',1.0),1100,1.2,2.3)]
PEN=empty('PEN'); PEN.rotation_mode='QUATERNION'; PEN.scale=(1.15,)*3
for o in(lathe('pb',[(0,3.1),(.40,3.1),(.40,17.2),(0,17.2)],seg=6,m=mat('lac',(.03,.032,.04),.28,coat=.5),sharp=20),lathe('pw',[(0,.45),(.075,.45),(.40,3.1),(0,3.1)],seg=48,m=mat('pwood',(.62,.42,.25),.6)),lathe('pl',[(0,0),(.075,.45),(0,.46)],seg=24,m=mat('lead',(.04,.04,.045),.35)),lathe('pe',[(0,17.2),(.40,17.2),(.40,18.),(.3,18.2),(0,18.2)],seg=48,m=alu)): o.parent=PEN
def ez(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def pen_at(t):
    pr=STK[0]
    for s in STK:
        if t<s['a']: u=smooth(t,pr['b'],s['a']); return V(pr['p'][-1]).lerp(V(s['p'][0]),u),.7*math.sin(math.pi*u)
        if t<=s['b']: q=ez((t-s['a'])/(s['b']-s['a']))*(len(s['p'])-1); i=int(q); j=min(i+1,len(s['p'])-1); return V(s['p'][i]).lerp(V(s['p'][j]),q-i),0.
        pr=s
    return V(pr['p'][-1]),0.
# ---------- the room, wide enough to ride through; the name waits on the wall further along
NX0=46.; X0,X1=-90.,130.; R_=4.6; pr=[(-78+i*2.,.0) for i in range(int((78-R_)/2)+1)]+[(-R_+R_*math.sin(a),R_-R_*math.cos(a)) for a in np.linspace(0,math.pi/2,30)]+[(0.,z) for z in np.arange(R_+2,96,2.)]
XX=np.linspace(X0,X1,56); NX=len(XX); base=[(x,y,z) for y,z in pr for x in XX]
def label():
    q=60; w,h=int(48*q),int(30*q); im=Image.new('L',(w,h)); d=ImageDraw.Draw(im); cx=w/2; f=lambda s,n_: ImageFont.truetype(INTER+n_,int(s*q))
    y0=7.4*q; r=2.55*q; g=4.15*q; lw=int(.5*q)                                                 # two wheels and one line
    for s in(-1,1): d.ellipse((cx+s*g-r,y0-r,cx+s*g+r,y0+r),outline=255,width=lw)
    P=[(cx-g,y0),(cx+g*.62,y0-3.6*q),(cx+g,y0)]; d.line(P,fill=255,width=lw,joint='curve'); [d.ellipse((x-lw/2,y-lw/2,x+lw/2,y+lw/2),fill=255) for x,y in P]
    d.text((cx,19.0*q),NAME,font=f(8.0,'InterDisplay-Medium.otf'),fill=255,anchor='ms'); d.text((cx,24.0*q),LINE,font=f(3.0,'InterDisplay-Medium.otf'),fill=255,anchor='ms'); im.save('/tmp/label_bike.png'); return w/q,h/q
LW,LH=label(); LZ0=22.
sheet=mat('sheetm',PAGE,.82); n=N(sheet); g=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeTexCoord').outputs['Object']}).outputs
im=n.n('ShaderNodeTexImage'); im.image=bpy.data.images.load('/tmp/label_bike.png'); im.image.colorspace_settings.name='Non-Color'; im.extension='CLIP'
n.l(n.n('ShaderNodeCombineXYZ',{0:n.math('ADD',n.math('DIVIDE',n.math('SUBTRACT',g[0],NX0),LW),.5),1:n.math('DIVIDE',n.math('SUBTRACT',g[2],LZ0),LH)}).outputs[0],im.inputs['Vector'])
fr=n.n('ShaderNodeMapRange',{'Value':n.math('SUBTRACT',V4(sheet,'front',-200.),g[0]),'From Min':0.,'From Max':7.}).outputs[0]; lb=n.math('MULTIPLY',im.outputs[0],fr)
n.l(n.n('ShaderNodeMix',{0:lb,6:(*PAGE,1),7:(.95,.93,.88,1)},data_type='RGBA').outputs[2],n.b.inputs['Base Color']); n.b.inputs['Emission Color'].default_value=(1.,.88,.68,1); n.l(n.math('MULTIPLY',lb,V4(sheet,'ng',0.)),n.b.inputs['Emission Strength'])
n.bump(n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':2.4,'Detail':3.}).outputs[0],.10,.05)
mesh('sheet',base,[(i*NX+j,i*NX+j+1,(i+1)*NX+j+1,(i+1)*NX+j) for i in range(len(pr)-1) for j in range(NX-1)],[sheet],sharp=180)
cam=camera(70)
# ---------- light: day, then dusk; the bike's own lamp takes over
D_=V((.66,.60,-.46)).normalized(); SUN=sunlight(D_,3.4,(1.,.965,.92)); U_=V((D_.y,-D_.x,0)).normalized(); Q_=U_.cross(D_).normalized(); Q_=Q_ if Q_.z>0 else -Q_
SOFT=area('soft',(-70,-80,75),(0,-8,16),70,1,(.95,.975,1.)); FRONT=area('front',(24,-95,26),(0,Y,9),44,1,(.97,.98,1.)); RIML=area('rim',(70,-22,50),(0,-18,12),30,9000,(.92,.96,1.)); KEY=area('key',(-34,-70,46),(0,Y,9),26,1,(.86,.92,1.)); RIM2=area('rim2',(46,-6,44),(0,Y,10),20,1,(1.,.88,.70)); LG=[(o,o.location.copy()) for o in(SOFT,FRONT,RIML,KEY,RIM2)]
bc=bpy.data.collections.new('bikeonly')                     # after dusk two soft lights fall on the bike alone, so the room can go dark behind it
for o in bpy.data.objects:
    q=o
    while q.parent: q=q.parent
    if q is K and o.type in('MESH','CURVE'): bc.objects.link(o)
for o in(KEY,RIM2): o.light_linking.receiver_collection=bc
gob=mat('gobo',(.1,)*3,1)
for r in((-1.,1.,-90,90),(-120,120,3,5),(-120,-32,-200,200),(32,34,-90,90),(64,66,-90,90)):
    o=mesh('bar',[tuple(V((0,0,18))-D_*110+U_*x+Q_*z) for x,z in((r[0],r[2]),(r[1],r[2]),(r[1],r[3]),(r[0],r[3]))],[(0,1,2,3)],[gob]); o.visible_camera=o.visible_glossy=o.visible_diffuse=False
sl=bpy.data.lights.new('beam','SPOT'); sl.spot_size=math.radians(76); sl.spot_blend=1.; sl.shadow_soft_size=.35; sl.color=(1.,.86,.62); BEAM=par(link(bpy.data.objects.new('beam',sl)),K); BEAM.location=(10.1,0,16.1); BEAM.rotation_mode='QUATERNION'; BEAM.rotation_quaternion=V((1.,1.25,.34)).to_track_quat('-Z','Y')
sl=bpy.data.lights.new('low','SPOT'); sl.spot_size=math.radians(70); sl.spot_blend=.7; sl.shadow_soft_size=.35; sl.color=(1.,.86,.62); LOW=par(link(bpy.data.objects.new('low',sl)),K); LOW.location=(10.1,0,16.1); LOW.rotation_mode='QUATERNION'; LOW.rotation_quaternion=V((1.,0,-.75)).to_track_quat('-Z','Y')
T=dict(rim=3.7,spoke=4.0,tyre=4.7,crank=5.9,belt=6.45,saddle=6.35,bar=6.6,pedal=6.9,lamps=7.2,coat=6.0,down=8.75,on=9.5,dusk=9.7,roll=10.2)
RK=spline([10.2,11.2,12.3,13.6,15.2,17.6],[(0,),(5.5,),(20.,),(34.,),(41.,),(NX0-1.5,)])
def ride(t):
    "how far the bike has rolled: it sets off, comes in under its name and is still rolling slowly at the end"
    return 0. if t<=10.2 else float(RK(t)[0])
#    t    x     y    z    h   az  el      (x follows the bike once it rolls)
CK=[(0,-11.,0,20.4,44,-7,3),(.5,-4.,0,19.4,54,-5,3),(1.0,6.,0,19.4,58,-4,3),(1.4,-1.,0,19.4,64,-3,3),(1.9,0.,0,19.4,64,-2,3),(2.7,1.,-3,17.6,67,0,4),(3.8,0,Y*.6,13.5,70,8,7),(4.8,-3.,Y,9.5,48,22,9),(5.8,2.,Y,11.,52,32,10),(6.8,.5,Y,11.5,58,24,9),(7.7,.5,Y,11.,62,14,7),(8.7,1.5,Y,10.8,60,22,6),(9.4,7.8,Y,14.2,28,40,5),(9.8,7.8,Y,13.8,30,38,5),(11.2,4.,Y*.7,17.,64,20,5),(13.2,0.,Y*.6,23.6,70,9,5),(17.6,0.,Y*.6,24.,71,-5,5)]
CAM=spline([q[0] for q in CK],[(q[1],q[2],q[3],math.log(q[4]),q[5],q[6]) for q in CK])
def back(x,o=1.4): x=min(1,max(0,x)); return 1+(o+1)*(x-1)**3+o*(x-1)**2
def update(t):
    tip,up=pen_at(t); w=smooth(t,T0+.05,T0+.6); PEN.location=V((tip.x,-.10-up,tip.z+UP))+V((34,-28,18))*w; PEN.rotation_quaternion=V((.40+.03*math.sin(t*3.1),-.66,.52+.04*math.sin(t*4.3+1))).to_track_quat('Z','X')
    for o in PEN.children: o.hide_render=w>=1
    d=ride(t); q=(t-T['down'])/.24; K.location=(d,Y,.9*smooth(t,3.7,4.5)*(1-q*q if q<1 else 0) if q>0 else .9*smooth(t,3.7,4.5)); K.location.z+=.16*max(0,math.sin(math.pi*min(1,(q-1)/.7))) if q>1 else 0; d_=ride(t+.02); acc=0
    set_=lambda m,a: setattr(m.node_tree.nodes['a'].outputs[0],'default_value',a); v=(1-.62*smooth(t,3.9,4.8))*(1-smooth(t,10.6,11.8))
    set_(lineM,.95*v); set_(guideM,.55*v); set_(numM,.8*v)
    for g_,a,b in GD: grow(g_,0,ez((t-a)/(b-a)))
    for o,vv,a,b in NUM: o.data.body=str(round(vv*ez((t-a)/(b-a)))); o.hide_render=t<a
    spin=-(d/R)-(1.1*(t-1.7)*(1-smooth(t,8.2,9.2)) if 0 else 0)
    warm=lambda t0: -9.*(1-math.exp(-max(0,t-t0)*.45))-.0                                  # the wheels turn while they are being built, and run out before the bike sets off
    for s in STK:
        x=1. if t>s['b'] else ez((t-s['a'])/(s['b']-s['a'])); grow(s['ink'],0,x); a=max(LIFT.get(s['n'],3.72),s['b']+.05); b=LAND.get(s['n'],4.75); u=smooth(t,a,b); W=s['wire']; own=s['n'] in('w0','w1')
        e=dict(w0=T['tyre']+.7,w1=T['tyre']+.9,main=5.8,seat=5.9,down=6.0,fork=6.0,sad=T['saddle']+.4,bar=T['bar']+.4)[s['n']]; al=1-smooth(t,e-.2,e+.2); W.hide_render=t<a or al<=0; o_=V(H1 if s['n']=='w0' else H2) if own else V((0,0,0))
        W.location=o_+V((0,(-Y-.05)*(1-u),UP*(1-u)+2.*math.sin(math.pi*u)*(1-u))); W.rotation_euler=(0,warm(a) if own else 0,.25*math.sin(math.pi*u)*(1 if s['n']!='w0' else -1)); W.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=al*smooth(t,a,a+.3)
    for i,(W,rim,ty,st,hub,sp) in enumerate(WH):
        o=.18*i; W.rotation_euler=(0,(-warm(LIFT[f'w{i}'])*1.+d/R),0); grow(rim,0,smooth(t,T['rim']+o,T['rim']+o+.8)); grow(ty,0,smooth(t,T['tyre']+o,T['tyre']+o+.8)); [grow(q,0,smooth(t,T['tyre']+o+.3,T['tyre']+o+1.1)) for q in st]
        p=back((t-T['rim']-o)/.35); hub.hide_render=p<=0; hub.scale=(max(p,.01),)*3
        for j,q in enumerate(sp): grow(q,0,smooth(t,T['spoke']+o+.022*j,T['spoke']+o+.022*j+.35))
    for o,t0,dd in TB: grow(o,0,smooth(t,t0,t0+dd))
    p=back((t-5.35)/.35); BBS.hide_render=p<=0; BBS.scale=(max(p,.01),)*3
    x=(t-T['saddle'])/.4; SAD.hide_render=t<T['saddle']; SAD.location=(-4.75,0,19.35+(26*(1-x*x) if x<1 else .5*max(0,math.sin(math.pi*min(1,(x-1)/.35)))))
    u=smooth(t,T['bar'],T['bar']+.6); BAR.location=(HT[0]-.12,0,17.25+20*(1-u)); BAR.rotation_euler=(0,0,2.4*(1-u)); [setattr(o,'hide_render',t<T['bar']) for o in BAR.children]
    u=smooth(t,T['crank']-.2,T['crank']+.6); cr=.55+2*math.pi*1.25*(1-u)+(d/R*.0); CRK.location=(BB[0],-22*(1-u),BB[2]); CRK.rotation_euler=(0,cr,0); CR2.rotation_euler=(0,cr,0); q=back((t-T['crank'])/.35); COG.hide_render=q<=0; COG.scale=(max(q,.01),)*3
    for o in CRK.children: o.hide_render=t<T['crank']-.2
    grow(FAR,0,smooth(t,T['crank']+.45,T['crank']+.85))
    for s,p_ in zip((-1,1),PED): q=back((t-T['pedal'])/.35); p_.hide_render=q<=0; p_.scale=(max(q,.01),)*3; p_.rotation_euler=(0,-cr,0)
    q=back((t-T['lamps'])/.35)
    HL.scale=(max(q,.01),)*3; [setattr(o,'hide_render',q<=0) for o in HL.children]; q=back((t-T['lamps']-.15)/.35); RL.hide_render=q<=0; RL.scale=(max(q,.01),)*3
    setn(paint,'x',-12+24*smooth(t,T['coat'],T['coat']+1.2))
    on=smooth(t,T['on'],T['on']+.2); dk=smooth(t,T['dusk'],T['dusk']+1.5); B=lambda m,v: setattr(m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v); B(lampM,on*14); B(redM,on*5)
    BEAM.data.energy=on*(9000+3500*dk); LOW.data.energy=on*(9000+3000*dk); setn(sheet,'front',(d+10+20*smooth(t,T['on'],T['dusk']+1)) if t>T['on'] else -200.); setn(sheet,'ng',.9*dk)
    SUN.data.energy=3.4*(1-.97*dk); SUN.data.color=(1.,.965-.20*dk*(1-dk)*4,.92-.42*dk*(1-dk)*4); SOFT.data.energy=26000-25300*dk; SOFT.data.color=(.95,.975-.40*dk,1.-.25*dk); FRONT.data.energy=3000-2400*dk; KEY.data.energy=26000*dk; RIM2.data.energy=16000*dk; RIML.data.energy=9000-7600*dk; G.bg.inputs[0].default_value=(.66-.02*dk,.79-.47*dk,.96-.36*dk,1); G.bg.inputs[1].default_value=.34-.26*dk
    for o,l in LG: o.location=l+V((d,0,0))
    x,y,z,hh,az,el=(float(q) for q in CAM(t)); w=smooth(t,11.,13.); look(cam,((x+d)*(1-w)+(x+NX0)*w,y,z),math.exp(hh),az,el,.3 if t<4 else .55,near=.8)
def go(frames,out,pct,spp):
    S.render.resolution_percentage=pct; S.cycles.samples=spp; os.makedirs(out,exist_ok=True)
    for f in frames:
        p=f'{out}/f{f:04d}.png'
        if os.path.exists(p): continue
        t=time.time(); S.frame_set(f); update(f/FPS); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,1),flush=True)
A=sys.argv
if A[1]=='at': go([round(float(x)*FPS) for x in A[2].split(',')],A[5],int(A[3]),int(A[4]))
if A[1]=='anim': go(range(int(A[2]),int(A[3]),int(os.environ.get('STEP','1'))),A[5],int(A[6]) if len(A)>6 else 100,int(A[4]))
if A[1]=='pen':
    from bpy_extras.object_utils import world_to_camera_view as wc
    for t in np.arange(0,3.7,.1): update(float(t)); bpy.context.view_layer.update(); c=wc(S,cam,PEN.location); print('PEN',round(float(t),1),'OUT' if not(.03<c.x<.97 and .04<c.y<.96) else 'in',round(c.x,2),round(c.y,2))
if A[1]=='cues': json.dump(dict(strokes=[(s['n'],round(s['a'],3),round(s['b'],3)) for s in STK],T=T),open('strokes_bike.json','w'))
