"""Turns Out: why are manhole covers round? 1 unit = 10 cm. Road surface z = 0. The square opening is 5.8 wide (8.2 corner to corner), its lid 6.4;
the round opening 5.8 wide, its lid 6.4. A lid rests on a lip 0.55 below the road."""
from lib import *
import random
S=reset(1080,1920); rnd=random.Random(4)
OP,LID,TH,LIP=5.8,6.4,.5,.55
# ---------- materials ----------
def iron(name,base,rough,wet=.6):
    m=mat(name,base,rough,.85,coat=wet,coat_r=.12); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']
    a=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.1,'Detail':4.}).outputs[0]; b=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':14.,'Detail':3.}).outputs[0]
    k.l(k.ramp(a,[(.35,base),(.62,tuple(x*1.5 for x in base)),(.75,(.16,.062,.026))]),k.b.inputs['Base Color'])
    k.l(k.ramp(b,[(.3,(rough*.7,)*3),(.7,(min(1,rough*1.45),)*3)]),k.b.inputs['Roughness']); k.bump(b,.35,.03); return m
IRON=iron('iron',(.085,.088,.095),.42); WORN=iron('worn',(.34,.34,.35),.28); RUST=iron('rust',(.06,.036,.026),.6,.3); FRAME=iron('frame',(.11,.11,.115),.38)
def asphalt():
    m=mat('road',(.022,.024,.028),.5,0,spec=.6); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']
    big=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.15,'Detail':3.,'Roughness':.5}).outputs[0]
    g=k.n('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':13.}).outputs['Distance']; f=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':22.,'Detail':3.}).outputs[0]
    dry=k.ramp(big,[(.49,(0,)*3),(.55,(1,)*3)])     # 0 = puddle, 1 = damp grit
    k.l(k.n('ShaderNodeMapRange',{'Value':dry,'To Min':.02,'To Max':.34}).outputs[0],k.b.inputs['Roughness'])
    k.l(k.ramp(f,[(.3,(.014,.015,.018)),(.7,(.05,.052,.057))]),k.b.inputs['Base Color'])
    h=k.math('ADD',k.math('MULTIPLY',g,-1.),k.math('MULTIPLY',f,.5)); k.bump(k.math('MULTIPLY',h,dry),.4,.02); return m
ROAD=asphalt()
def brickm():
    m=mat('brick',(.17,.07,.045),.55,coat=.5,coat_r=.2); k=N(m); r=k.n('ShaderNodeObjectInfo').outputs['Random']; tc=k.n('ShaderNodeTexCoord').outputs['Object']
    n=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':3.5,'Detail':3.}).outputs[0]
    k.l(k.n('ShaderNodeMix',{'Factor':k.ramp(n,[(.35,(.0,)*3),(.8,(.8,)*3)]),'A':k.ramp(r,[(0,(.15,.058,.036)),(.5,(.23,.095,.055)),(.8,(.10,.05,.04)),(1,(.28,.14,.08))]),'B':(.035,.036,.03,1)},data_type='RGBA').outputs[2],k.b.inputs['Base Color']) if False else k.l(k.ramp(r,[(0,(.085,.034,.022)),(.5,(.145,.056,.032)),(.8,(.05,.027,.023)),(1,(.19,.085,.046))]),k.b.inputs['Base Color'])
    k.bump(n,.6,.08); return m
BRICK=brickm(); MORT=mat('mortar',(.10,.095,.085),.9); CONC=mat('conc',(.15,.142,.13),.7,coat=.35,coat_r=.3); k_=N(CONC); n_=k_.n('ShaderNodeTexNoise',{'Vector':k_.n('ShaderNodeTexCoord').outputs['Object'],'Scale':.9,'Detail':6.,'Roughness':.7}).outputs[0]; k_.l(k_.ramp(n_,[(.3,(.028,.027,.022)),(.58,(.095,.088,.075)),(.75,(.15,.14,.12))]),k_.b.inputs['Base Color']); k_.bump(n_,.6,.12)

WATER=mat('water',(.01,.014,.016),.04,coat=1.)
# ---------- outlines ----------
def sq(w,r=.35,seg=6):
    p=[]
    for cx,cy,s in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(seg+1):
            a=math.radians(s+90*i/seg); p.append((cx*(w/2-r)+r*math.cos(a),cy*(w/2-r)+r*math.sin(a)))
        nx,ny=-(cx+cy)/2,(cx-cy)/2; q=p[-1]; L=w-2*r     # points along the straight side, so the skin round it stays round
        p+=[(q[0]+nx*L*u/12,q[1]+ny*L*u/12) for u in range(1,12)]
    return p
def ci(w,seg=96): return [(w/2*math.cos(2*math.pi*i/seg),w/2*math.sin(2*math.pi*i/seg)) for i in range(seg)]
def rings(name,loops,m,close=False,sharp=30):
    "skin between outlines of equal point count: loops = [(points, z), ...]"
    n=len(loops[0][0]); v=[(x,y,z) for p,z in loops for x,y in p]; f=[]
    for a in range(len(loops)-(0 if close else 1)):
        b=(a+1)%len(loops)
        f+=[(a*n+i,a*n+(i+1)%n,b*n+(i+1)%n,b*n+i) for i in range(n)]
    return mesh(name,v,f,[m],sharp=sharp)
def out(p,R): 
    return [(x*R/math.hypot(x,y),y*R/math.hypot(x,y)) for x,y in p]
def hole(kind):
    F=sq if kind=='sq' else ci; g=empty('H_'+kind)
    L=[]
    o=F(LID+1.1); L.append(rings('road_'+kind,[(o,0),(out(o,9),0),(out(o,30),0),(out(o,220),0)],ROAD,sharp=80))
    fr=rings('frame_'+kind,[(F(LID+1.1),-.02),(F(LID+1.1),.06),(F(LID+.12),.06),(F(LID+.12),-LIP),(F(OP),-LIP),(F(OP),-1.5),(F(LID+1.1),-1.5)],FRAME,close=True); bev(fr,.05,3,40); L.append(fr)
    L.append(rings('collar_'+kind,[(F(OP+.5),-1.5),(F(OP+.5),-3.4)],CONC)); L.append(rings('collar2_'+kind,[(F(OP+.5),-3.4),(out(F(OP+.5),5.5),-3.4)],CONC,sharp=80))
    for o in L: o.parent=g
    return g
# ---------- lids ----------
def lid(kind):
    r=empty('LID_'+kind); w=LID
    F=sq if kind=='sq' else ci
    def fits(x,y,mg): return (max(abs(x),abs(y))<w/2-mg) if kind=='sq' else math.hypot(x,y)<w/2-mg
    P=F(w); n=len(P); v=[(x,y,-TH/2) for x,y in P]+[(x,y,TH/2-.09) for x,y in P]
    b=mesh('lid_'+kind,v,[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[IRON],sharp=40); bev(b,.05,3,40); b.parent=r
    e=rings('rim_'+kind,[(F(w-.02),TH/2-.1),(F(w-.02),TH/2),(F(w-.5),TH/2),(F(w-.5),TH/2-.1)],WORN); bev(e,.03,2,40); e.parent=r
    st=rbox('stud0_'+kind,.36,.13,.1,.06,WORN,.025,4,0); st.parent=r; st.location=(0,0,-90); me=st.data; mods=st.modifiers
    s=.40; k=int(w/s)+1
    for i in range(-k,k+1):
        for j in range(-k,k+1):
            x,y=i*s,j*s
            if not fits(x,y,.5) or math.hypot(x,y)<1.0: continue
            o=link(st.copy()); o.parent=r; o.location=(x,y,TH/2-.1); o.rotation_euler=(0,0,math.pi/4*(1 if (i+j)%2 else -1))
    c=rings('hub_'+kind,[(ci(1.75),TH/2-.1),(ci(1.75),TH/2),(ci(1.45),TH/2),(ci(1.45),TH/2-.1)],WORN); c.parent=r; bev(c,.02,2,40)
    for a in range(0,180,60):
        q=rbox('spk_%s%d'%(kind,a),1.2,.16,.09,.06,WORN,.02,4,0); q.parent=r; q.location=(0,0,TH/2-.1); q.rotation_euler=(0,0,math.radians(a))
    # underside: cast ribs
    if kind=='sq':
        for x in(-1.6,0,1.6):
            for rot in(0,90):
                q=rbox('rib',w-1.1,.22,.42,.08,RUST,.04,3,0); q.parent=r; q.location=((0,x,-TH/2-.4) if rot==0 else (x,0,-TH/2-.4)); q.rotation_euler=(0,0,math.radians(rot))
        q=rings('ribr',[(F(w-1.0),-TH/2),(F(w-1.0),-TH/2-.42),(F(w-1.4),-TH/2-.42),(F(w-1.4),-TH/2)],RUST); q.parent=r
    else:
        for a in range(0,180,45):
            q=rbox('rib',w-1.1,.22,.42,.08,RUST,.04,3,0); q.parent=r; q.location=(0,0,-TH/2-.4); q.rotation_euler=(0,0,math.radians(a))
        for d in(1.0,3.2):
            q=rings('ribr',[(F(w-d),-TH/2),(F(w-d),-TH/2-.42),(F(w-d-.4),-TH/2-.42),(F(w-d-.4),-TH/2)],RUST); q.parent=r
    r.rotation_mode='QUATERNION'; return r
HS,HC=hole('sq'),hole('ci'); LS,LC=lid('sq'),lid('ci')
# ---------- shaft: real bricks ----------
RS=5.3; DEP=30
b0=rbox('brick0',1.03,1.0,.64,.07,BRICK,.05,3,0); b0.location=(0,0,-500); nb=round(2*math.pi*(RS+.5)/1.12); z=-3.45-.7; c=0
while z>-DEP-2:
    for i in range(nb):
        a=(i+.5*(c%2))*2*math.pi/nb; o=link(b0.copy()); d=RS+.5+rnd.uniform(-.035,.03); o.location=(d*math.cos(a),d*math.sin(a),z+rnd.uniform(-.015,.015)); o.rotation_euler=(rnd.uniform(-.015,.015),0,a+math.pi/2+rnd.uniform(-.02,.02))
    z-=.74; c+=1
mo=lathe('mort',[(RS+.12,-3.4),(RS+.12,-DEP-3),(RS+2,-DEP-3),(RS+2,-3.4)],m=MORT)
for i in range(12):   # iron rungs
    zz=-4.7-i*2.1; pts=[(-1.5,RS+.2,zz),(-1.5,RS-1.35,zz),(-1.42,RS-1.5,zz),(1.42,RS-1.5,zz),(1.5,RS-1.35,zz),(1.5,RS+.2,zz)]; tube('rung%d'%i,pts,.13,RUST,12)
wt=lathe('waterd',[(0,-DEP+.01),(RS+.1,-DEP+.01),(RS+.1,-DEP-.2),(0,-DEP-.2)],m=WATER)
# ---------- tyre ----------
def tyre():
    r=empty('TYRE'); rub=mat('rub',(.018,.018,.02),.55,coat=.4,coat_r=.15); al=mat('alloy',(.55,.56,.58),.25,1)
    p=[(2.1,-.95),(2.5,-1.05),(3.0,-1.1),(3.25,-.95),(3.3,-.8),(3.3,.8),(3.25,.95),(3.0,1.1),(2.5,1.05),(2.1,.95)]; t=lathe('tyre',p,m=rub,seg=160); bev(t,.08); t.parent=r
    for i in range(72):
        a=2*math.pi*i/72
        for yy,sk in((-.62,.3),(0,-.3),(.62,.3)):
            q=rbox('tr',.16,.5,.1,.04,rub,0,2,0); q.parent=r; q.matrix_local=Matrix.Rotation(a+yy*sk*.1,4,'Z')@Matrix.Translation((3.28,0,yy))@Matrix.Rotation(math.pi/2,4,'Y')@Matrix.Rotation(math.pi/2+sk,4,'Z')
    h=lathe('hub',[(0,.5),(.5,.6),(.6,.3),(1.9,.35),(2.12,.75),(2.12,-.8),(1.95,-.8),(1.95,0),(0,0)],m=al,seg=96); h.parent=r
    for i in range(5):
        q=rbox('sp',1.7,.42,.35,.1,al,.06,3,0); q.parent=r; q.matrix_local=Matrix.Rotation(2*math.pi*i/5,4,'Z')@Matrix.Translation((1.2,0,.35))
    r.rotation_mode='QUATERNION'; return r
TY=tyre()
def car():
    "the back corner of a car round the tyre: x to the right is the back; origin = wheel centre, y toward -y is the side we see"
    r=empty('CAR'); pt=mat('paintc',(.02,.055,.10),.22,.3,coat=1.,coat_r=.03); blk=mat('blk',(.012,.012,.014),.55); red=mat('lamp',(.5,.004,.002),.12,coat=1.,emit=.6,ecol=(1,.006,.002)); chs=mat('chs',(.5,.5,.52),.12,1)
    A=[math.radians(a) for a in np.linspace(-14,194,53)]; R=3.85; X0,X1,Z0,Z1=-34,7.6,-.95,8.2
    def edge(a):
        c,d=math.cos(a),math.sin(a); k=1e9
        if c>1e-6: k=min(k,X1/c)
        if c<-1e-6: k=min(k,X0/c)
        if d>1e-6: k=min(k,Z1/d)
        if d<-1e-6: k=min(k,Z0/d)
        return (c*k,d*k)
    ins=[(R*math.cos(a),max(R*math.sin(a),Z0)) for a in A]; ous=[edge(a) for a in A]
    corners={}; v=[];f=[]
    pts=[ins]+[[(i[0]+(o[0]-i[0])*u,i[1]+(o[1]-i[1])*u) for i,o in zip(ins,ous)] for u in(.06,.3,1.)]
    def yy(x,z,u): return -1.35-.12*math.exp(-u*14)+.10*(max(0,z-4.5)/2)**2+.35*max(0,(x-5.6)/2)**2     # flared arch, shoulder, rounded back corner
    us=(0,.06,.3,1.)
    for l,u in zip(pts,us): v+=[(x,yy(x,z,u),z) for x,z in l]
    v+=[(x,-.6,z) for x,z in ins]; n=len(A)
    for q in range(3): f+=[(q*n+i,q*n+i+1,(q+1)*n+i+1,(q+1)*n+i) for i in range(n-1)]
    f+=[(4*n+i,4*n+i+1,i+1,i) for i in range(n-1)]
    b=mesh('body',v,f,[pt],sharp=50); b.parent=r
    w=lathe('arch',[(R+.02,-.9),(R+.02,2.),(R+.4,2.),(R+.4,-.9)],m=blk,seg=96); w.parent=r; w.rotation_euler=(math.pi/2,0,0); w.location=(0,1.1,0)
    up=rbox('glass',30,14,7,1.2,mat('cg',(.01,.013,.018),.05,.2,coat=1.),.5,4,0); up.parent=r; up.location=(-13,6.3,8.1)
    bk=rbox('bk',12,17,8.8,1.4,pt,.5,5,-.8); bk.parent=r; bk.location=(2.6,8.1,0); bk.hide_render=False
    bp=rbox('bump',3.0,17.8,2.4,.9,blk,.35,4,-1.5); bp.parent=r; bp.location=(7.6,7.8,0)
    pl=rbox('exh',2.2,.8,.5,.2,chs,.1,4,-2.0); pl.parent=r; pl.location=(8.2,5,0)
    bk.location=(3.2,8.0,0)
    return r
CR=car()
# ---------- street ----------
def emis(name,col,e): return mat(name,(0,0,0),1,emit=e,ecol=col)
DARK=mat('wall',(.035,.038,.048),.85); WIN=[emis('w%d'%i,c,e) for i,(c,e) in enumerate([((1,.55,.2),2.2),((1,.66,.32),1.4),((.55,.75,1),.8)])]; OFF=mat('off',(.02,.025,.035),.15)
def house(x,y,w,h,rot=0):
    g=empty('hs'); g.location=(x,y,0); g.rotation_euler=(0,0,math.radians(rot)); o=rbox('hsb',w,30,h,.4,DARK,.1,2,0); o.parent=g; o.location=(0,15,0)
    for i in range(int(w/14)):
        for j in range(int(h/26)):
            q=mesh('win',[(-3.3,0,0),(3.3,0,0),(3.3,0,13),(-3.3,0,13)],[(0,1,2,3)],[rnd.choice(WIN+[OFF]*2)],smooth=False); q.parent=g; q.location=(-w/2+9+i*14,-.15,14+j*26)
for x,w,h in((-150,90,120),(-62,70,150),(10,66,110),(85,78,160),(165,80,120)): house(x,170,w,h)
kerb=rbox('kerb',500,60,1.5,.3,CONC,.15,2,0); kerb.location=(0,150,0)
LAMPW=(1,.62,.28)
def lamp(x,y,h=62,arm=16,e=6):
    p=mat('pole',(.03,.032,.036),.4,.8); tube('pole',[(x,y,0),(x,y,h-4),(x,y-2,h-1),(x,y-arm*.6,h),(x,y-arm,h)],.8,p,12); q=rbox('lh',4,9,1.3,.8,p,.2,4,0); q.location=(x,y-arm,h-1.2); b=rbox('lb',3.2,8,.3,.7,emis('bulb',LAMPW,e),.05,4,0); b.location=(x,y-arm,h-1.6)
lamp(15,38,60,30,14); lamp(95,118); lamp(-120,118)
key_=area('key',(-6.5,3.5,56),(0,0,0),6,80000,(1,.78,.52),9); moon=area('moon',(90,-60,120),(0,0,0),60,90000,(.42,.6,1)); rim=area('rim',(-60,110,40),(0,0,0),30,60000,(.5,.68,1)); front=area('front',(-14,-26,16),(0,0,2),10,9000,(.72,.85,1.))
for l in(moon,rim,front): l.visible_glossy=False
strip=area('strip',(-4,-30,30),(0,0,4),46,5200,(.8,.88,1.),2.2); strip.visible_diffuse=False
well=area('well',(0,-2,-5),(0,1,-14),3,260,(1,.75,.5)); head=area('head',(0,0,-13),(0,0,0),.35,720,(.88,.94,1.)); head.data.spread=math.radians(50)
W=S.world.node_tree.nodes['Background']; W.inputs[0].default_value=(.030,.052,.105,1); W.inputs[1].default_value=2.2; EXPO=.75
for x,c in((40,(1,.06,.02)),(46,(1,.32,.03)),(-38,(.1,1,.5))):   # traffic lights far away, soft
    q=lathe('tl',[(0,-1.1),(1.1,-1.1),(1.1,1.1),(0,1.1)],m=emis('t',c,14),seg=24); q.location=(x,140,34); q.rotation_euler=(math.pi/2,0,0)
pm=mat('paint',(.62,.60,.54),.35,coat=.5,coat_r=.1); k_=N(pm); tc_=k_.n('ShaderNodeTexCoord').outputs['Object']
k_.l(k_.ramp(k_.n('ShaderNodeTexNoise',{'Vector':tc_,'Scale':3.2,'Detail':8.,'Roughness':.75}).outputs[0],[(.42,(0,)*3),(.5,(1,)*3)]),k_.b.inputs['Alpha']); k_.bump(k_.n('ShaderNodeTexNoise',{'Vector':tc_,'Scale':22.}).outputs[0],.3,.02)
for yy in(-9.6,-7.4):
    q=mesh('ln_p',[(-60,yy,.012),(60,yy,.012),(60,yy+1.15,.012),(-60,yy+1.15,.012)],[(0,1,2,3)],[pm],smooth=False); q.rotation_euler=(0,0,math.radians(9))
tail=area('tail',(-22,14,5),(0,-4,0),2,700,(1,.05,.02))
# seen from below: a building over the street, a cone at the edge of the hole
UP=empty('UP'); 
def facade():
    o=rbox('fac',90,8,240,.3,mat('facm',(.10,.045,.032),.8),.1,2,0); o.parent=UP; o.location=(4,31,0)
    fr=mat('wfr',(.30,.28,.25),.5); lit={(1,5),(2,6),(1,7),(3,5),(2,8),(0,6)}
    for i in range(5):
        for j in range(9):
            x,z=-34+i*17,12+j*25; w_=[(-4,0,0),(4,0,0),(4,0,15),(-4,0,15)]
            q=mesh('fw',w_,[(0,1,2,3)],[WIN[(i+j)%2] if (i,j) in lit else OFF],smooth=False); q.parent=UP; q.location=(x,26.9,z)
            for (sx,sz,dx,dz) in((.5,15,0,0),(8,.5,0,7.2),(9.4,1.,0,-1),(9.4,1.,0,15),(.8,16,-4.4,-.5),(.8,16,4.4,-.5)):
                e=rbox('sill',sx,1.0,sz,.05,fr,.03,2,0); e.parent=UP; e.location=(x+dx,26.6,z+dz)
facade()
_p=mat('pole2',(.03,.032,.036),.4,.8); q=tube('arm2',[(-60,20,54),(-30,12,60),(-7,3.5,59)],.7,_p,12); q.parent=UP; q=rbox('lh2',9,4,1.4,.8,_p,.2,4,0); q.location=(-6.5,3.5,57.5); q.parent=UP; q=rbox('lb2',8,3.2,.3,.7,emis('bulb2',LAMPW,9),.05,4,0); q.location=(-6.5,3.5,57.1); q.parent=UP
cone=empty('CONE'); org=mat('org',(.95,.16,.02),.4,coat=.6); whi=mat('whi',(.9,.9,.88),.3,coat=.6)
def cr(z): return 1.55-1.2*z/7
for a,b,m in((0,2,org),(2,3.6,whi),(3.6,5,org),(5,6,whi),(6,7,org)):
    q=lathe('cn',[(cr(a)-.12,a),(cr(a),a),(cr(b),b),(cr(b)-.12,b)],m=m,seg=64); q.parent=cone
q=rbox('cb',4,4,.35,.5,org,.1,4,-.1); q.parent=cone
cone.location=(-4.6,3.4,.0); cone.scale=(1,1,1)
# ---------- rain ----------
RAIN=mat('rain',(.75,.85,1),.05,trans=.0,emit=.25,ecol=(.7,.82,1),alpha=.4)
drop=lathe('drop0',[(0,-.42),(.008,-.3),(.011,0),(.005,.4),(0,.5)],m=RAIN,seg=8); DR=[]
for i in range(420):
    o=link(drop.copy()); a=rnd.random()*2*math.pi; rr=(rnd.random()**.5)*(4.6 if i<110 else 45); o['p']=(rr*math.cos(a),rr*math.sin(a),rnd.random()); o['in']=1 if i<110 else 0; DR.append(o)
drop.location=(0,0,-600)
SHOTB=[False]
def rainat(t):
    for o in DR:
        x,y,u=o['p']; 
        if o['in']: o.location=(x*.55,y*.55,30-((u+t*.95)%1)*60); o.hide_render=o.location.z<-9 and SHOTB[0]     # through the opening, down the shaft
        else: z=62-((u+t*1.05)%1)*62; o.location=(x,y,z); o.hide_render=math.hypot(x,y)<3.4 or (Vector((x,y,z))-CAM.location).length<11      # none so close that it smears down the picture
def bar(name,col,L,w,h):
    r=empty('B_'+name); m=emis(name,col,1.5); o=rbox(name+'_b',1,w,h,.03,m,0,2,0); o.parent=r; ends=[]
    for sg in(-1,1):
        q=lathe(name+'_e',[(0,0),(w*1.5,0),(w*1.5,h*1.4),(0,h*1.4)],m=m,seg=32); q.parent=r; ends.append((q,sg))
    def put(u,ang,z,on=True):
        l=max(.01,L*u); o.scale=(l,1,1); r.rotation_euler=(0,0,math.radians(ang)); r.location=(0,0,z)
        for q,sg in ends: q.location=(sg*l/2,0,0)
        for q in r.children: q.hide_render=not on
    return r,o,ends,put
AMB=bar('amber',(1,.22,.01),8.75,.2,.1); TEAL=bar('teal',(.0,.75,.48),LID-.1,.26,.12)
CAM=camera(35); cd=CAM.data; cd.dof.use_dof=True; cd.dof.aperture_blades=8
WINS=[o for o in bpy.data.objects if o.name.split('.')[0]=='win' and o.location.z>20]
def show(kind):
    for g,on in((HS,kind=='sq'),(HC,kind=='ci'),(LS,kind=='sq'),(LC,kind=='ci')):
        for o in [g]+list(g.children_recursive): o.hide_render=not on
def pose(L,loc,tilt=0,ax=0,spin=0):
    "tilt = degrees the lid leans up from flat, about a level axis pointing at ax degrees; spin = turn in its own plane"
    L.location=loc; L.rotation_quaternion=Quaternion((math.cos(math.radians(ax)),math.sin(math.radians(ax)),0),math.radians(tilt))@Quaternion((0,0,1),math.radians(spin))
def view(pos,tgt,lens,foc,fst,up=(0,0,1),roll=0):
    aim(CAM,pos,tgt,roll,up); cd.lens=lens; cd.dof.focus_distance=foc; cd.dof.aperture_fstop=fst
REST=-LIP+TH/2+.02; DROP3=2.35
BELOW=((.45,-2.3,-19.5),(-.05,.95,0),39)
def below(on):
    SHOTB[0]=on
    for o in UP.children_recursive: o.hide_render=not on
    head.hide_render=not on; well.hide_render=on; front.hide_render=on; strip.hide_render=on
    [setattr(o,'hide_render',on) for o in bpy.data.objects if o.name.split('.')[0] in('pole','lh','lb')]
    if on: p,t,l=BELOW; head.location=(p[0]+.4,p[1],p[2]+.3); head.rotation_quaternion=(Vector(t)-Vector(p)+Vector((0,1.5,0))).to_track_quat('-Z','Y'); view(p,t,l,19,1.8,up=(0,1,0))
# hand torch shadow: a thumbs-up on the closed lid at the end
def thumb():
    r=empty('hand')
    def part(p):
        o=mesh('thumb',[(x,y,0) for x,y in p],[tuple(range(len(p)))],[DARK],smooth=False); o.parent=r; o.visible_camera=False; o.visible_glossy=False
    def cap(ax,ay,bx,by,ra,rb):
        d=math.atan2(by-ay,bx-ax); part([(ax+ra*math.cos(d+math.pi/2+math.pi*i/16),ay+ra*math.sin(d+math.pi/2+math.pi*i/16)) for i in range(17)]+[(bx+rb*math.cos(d-math.pi/2+math.pi*i/16),by+rb*math.sin(d-math.pi/2+math.pi*i/16)) for i in range(17)])
    part([(x*1.0-.05,y*.82) for x,y in sq(1.7,.45)])                     # palm
    for i in range(4): cap(-.2,.47-i*.33,.86-.05*abs(i-1),.47-i*.33,.17,.17)      # curled fingers
    cap(-.5,.35,-.28,1.02,.36,.27); cap(-.28,1.0,-.36,1.62,.25,.20)    # thumb, bent back a little
    cap(-.5,-.15,-9.,-3.4,.50,.95)                                       # wrist and sleeve
    return r
HAND=thumb()
GLOW=rings('glow',[(ci(LID+.10),-.2),(ci(LID-.02),-.2)],emis('gl',LAMPW,3.)); 
BEAM=area('beam',(26,2,3.4),(-10,0,0),1.6,12000,(1.,.93,.78),.9); BEAM.data.spread=math.radians(70)
def ease(t,a,b): return smooth(t,a,b)
def fall(t,t0,z0,g=75.): return z0-(.5*g*(t-t0)**2 if t>t0 else 0)
SHOTS=[(2,0),(3,2.35),(4,6.35),(5,10.0),(6,14.75),(7,19.7)]; END=25.2      # (shot, its start): 2 the lid rattles into its seat | 3 a tyre flips the square one | 4 diagonal | 5 round turns | 6 round lid from below | 7 it holds a car
CUTS=dict(SHOTS); TILL=dict((n,e) for (n,_),e in zip(SHOTS,[c for _,c in SHOTS[1:]]+[END]))
FPS_=24; N_FR=round(END*FPS_)
def cut(t): return max((c,n) for n,c in SHOTS if t>=c-1e-6)[1]
def stand(L,z,ax,dx=0,dy=0,tilt=90,spin=None): pose(L,(dx,dy,z),tilt,ax,(90-ax if tilt<0 else ax) if spin is None else spin)
def setup(n):
    "what is there in this shot (does not change inside a shot)"
    below(n==6); show('sq' if n in(3,4) else 'ci'); SHOTB[0]=n==6
    for o in CR.children_recursive+[TY]+list(TY.children_recursive): o.hide_render=n not in(3,7)
    for o in WINS+[o for o in bpy.data.objects if o.name.split('.')[0]=='tl']: o.visible_camera=n not in(3,7)      # dark walls behind the words; the wet road still mirrors every window
    for o in cone.children_recursive: o.hide_render=n!=6
    cone.location=(-4.6,3.4,0) if n==6 else (4.3,9.,0)      # beside the lid, clear of the words at top left
    [setattr(o,'hide_render',n!=6) for o in HAND.children]; GLOW.hide_render=True; tail.hide_render=True; BEAM.hide_render=n!=2; key_.visible_glossy=n!=2; S.view_settings.exposure=.25 if n==6 else EXPO
def state(t,n):
    AMB[3](1,45,.1,False); TEAL[3](1,0,.3,False)
    if n==2:           # the question, over a round lid that rattles round its rim like a dropped coin and settles
        s_=t; T0=1.94; tl=33*max(0,1-s_/T0)**.62; ph=math.radians(300)+sum(4.6/math.sqrt(max(.03,math.radians(33)*max(0,1-q/T0)**.62))*.01 for q in np.arange(0,min(s_,T0),.01))
        pose(LC,(0,0,REST+LID/2*math.sin(math.radians(tl))),tl,math.degrees(ph),20-math.degrees(ph)*.06); BEAM.location=(26-20*max(0,s_-1.1),2.,3.4)      # then the headlights of the car that is about to come
        u=s_/2.35; view((6.2-1.3*u,-17.8+1.9*u,9.6-1.0*u),(0,0,2.75-.35*u),46,19.8-1.9*u,1.4)
    if n==3:           # low by the road: a back tyre rolls off the loose lid and flips it
        s_=t-CUTS[3]; x=8.5-26*s_; TY.location=(x,1.2,3.32); TY.rotation_quaternion=Quaternion((1,0,0),math.pi/2)@Quaternion((0,0,1),-(8.5-x)/3.3); CR.location=(x,1.2,3.55)
        if s_<.46: k=ease(s_,.30,.46); pose(LS,(0,0,REST+.05+.35*k),-7*k,90,0)
        else:
            u=ease(s_,.46,1.1); v=ease(s_,1.0,1.65); ax=90+45*v; hop=.9*math.sin(math.pi*min(1,(s_-.46)/.8))
            z=REST+.4+(3.15-REST-.4)*u+hop*.55; wob=3.*math.sin((s_-1.05)*9)*math.exp(-(s_-1.05)*1.5) if s_>1.05 else 0
            z=fall(s_,DROP3,z,90.); pose(LS,(.5*(1-v)*u,0,z),-(7+83*u)+wob,ax,90-ax)
        u=s_/4.15; k=ease(s_,DROP3-.05,DROP3+1.9); view((4.6-.8*u-2.6*k,-13.4+1.2*u+4.6*k,3.6+1.5*ease(s_,.6,1.8)+7.2*k),(.1,.2*k,1.7+2.6*ease(s_,.42,1.)-3.0*k),36,14.2-1.2*k,1.)      # then it looks down after the lid
    if n==4:           # two lengths: the lid (green) and the hole corner to corner (orange)
        s_=t-CUTS[4]; r=ease(s_,1.55,2.5); ax=45*r; z=fall(s_,2.95,4.15-.35*r,85.); stand(LS,z,ax)
        TEAL[3](ease(s_,-.3,.35),ax,.34,z>1.); AMB[3](ease(s_,.45,1.25),45,.12,s_>.45)
        u=s_/3.8; view((5.5-.9*u,-17.7+.6*u,15.6),(0,0,3.55),44.5,22.8,1.4)
    if n==5:           # the round lid: the same width whichever way it turns
        s_=t-CUTS[5]; ax=-10+290*ease(s_,.55,4.05); pose(LC,(0,0,4.0),90,ax,ax); TEAL[3](1,ax,.34)
        u=s_/4.4; view((4.6+.9*u,-17.1-.6*u,15.6),(0,0,3.55),44.5,22.8,1.4)
    if n==6:           # from below again: it tries twice, bangs on the rim, and closes
        s_=t-CUTS[6]; J=.82; h1,h2=.28,.83
        if s_<h1: z=max(J,3.3-.5*63*s_**2); ax=45; tl=90
        elif s_<h2: q=(s_-h1)/(h2-h1); z=J+4*1.05*q*(1-q); ax=45+80*ease(s_,h1,h2); tl=90+9*math.sin(math.pi*q)
        else:
            q=ease(s_,1.0,1.75)**1.5; ax=125; tl=90*(1-q); z=J+(REST-J)*q+.10*abs(math.sin((s_-1.75)*16))*math.exp(-(s_-1.75)*7)*(s_>1.75)
        pose(LC,(0,0,z),tl,ax,ax); GLOW.hide_render=s_<1.75
        p,tg,l=BELOW; hs=sum(.09*math.sin((s_-h)*85)*math.exp(-(s_-h)*11) for h in(h1,h2) if s_>h); c=1-.10*ease(s_,2.2,5.); view((p[0]+hs,p[1],p[2]+hs+2.2*ease(s_,1.8,5.)),tg,l,19,1.8,up=(0,1,0))
        w=ease(s_,2.7,3.15); HP=Vector(head.location); T=Vector((.1,-.3,-1.)); d=(T-HP).normalized(); HAND.location=HP+d*11.+Vector((3.2*(1-w),-3.6*(1-w),0)); HAND.scale=(.68,)*3; HAND.rotation_euler=(0,0,math.radians(-14*(1-w)+3*math.sin(s_*5)*w))
    if n==7:           # and it holds a car
        s_=t-CUTS[7]; x=10.5-34*(s_ if s_<1.9 else s_-3.45);      # two cars: one at the start, one under the last line
        TY.location=(x,1.0,3.32); TY.rotation_quaternion=Quaternion((1,0,0),math.pi/2)@Quaternion((0,0,1),-(10.5-x)/3.3); CR.location=(x,1.0,3.55)
        q=s_-.3 if s_<1.9 else s_-3.75; b=.05*math.sin(q*50)*math.exp(-q*9) if q>0 else 0; pose(LC,(0,0,REST+b),0,0,20)
        u=s_/5.5; view((4.6-.3*u,-13.4-1.2*u,4.6+2.2*u),(0,0,.55+.5*u),41,14.5,1.)
MOV=[LS,LC,TY,CR,CAM,HAND,BEAM]
def frame(f,pct,spp,path):
    n=cut(f/FPS_); s=S; setup(n); q=MOV
    for o in q:
        o.animation_data_clear()
    cd.animation_data_clear(); s.frame_set(f)
    state(f/FPS_,n); rainat(f/FPS_)
    for df in(-1,1):     # half a frame of real motion inside this shot only, so nothing smears across a cut
        g=f+df*.25; state(max(CUTS[n],min(TILL[n]-1e-3,g/FPS_)),n)
        for o in q: 
            if o is HAND: key(o,g,'location','rotation_euler')
            else: key(o,g,'location','rotation_quaternion')
        cd.dof.keyframe_insert('focus_distance',frame=g)
    s.frame_set(f); s.render.resolution_percentage=pct; s.cycles.samples=spp; s.render.filepath=path; t0=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.5
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still_manhole'; shutil.rmtree(o,ignore_errors=True)
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_manhole'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path=f'{o}/f{f:04d}.png'
        if not os.path.exists(path): frame(f,pct,spp,path)
