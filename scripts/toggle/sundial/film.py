"""Sundial: one brass button opens into a sun; three presses bring morning, noon and night to the whole desk, then it folds shut. python dial.py still t1,t2 pct spp | anim a b spp"""
from kit import *
DUR=12.3; P1,P2,P3,PD,P4,P5=.28,2.0,4.2,6.4,8.6,10.85; S.cycles.max_bounces=6
brass=mat('brass',(.66,.675,.69),.26,1.); n=N(brass); tc=n.n('ShaderNodeTexCoord').outputs['Object']; nz=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':90.,'Detail':3.}).outputs[0]; n.l(n.n('ShaderNodeMapRange',{'Value':nz,'To Min':.22,'To Max':.32}).outputs[0],n.b.inputs['Roughness'])
goldS=mat('goldS',(.95,.62,.22),.22,1.); brassS=mat('brassS',(.80,.81,.82),.10,1.); enam=mat('enam',(.80,.115,.030),.42,coat=.12,coat_r=.3,emit=.05,ecol=(1.,.16,.03)); ivory=mat('ivory',(.86,.82,.74),.3,coat=.4,coat_r=.1); navyE=mat('navyE',(.012,.030,.075),.2,coat=.6,coat_r=.06)
hillA=mat('hA',(.10,.30,.27),.45,coat=.25,coat_r=.3); hillB=mat('hB',(.16,.38,.40),.45,coat=.25,coat_r=.3)
stone=mat('stone',(.60,.585,.555),.55); n=N(stone); tc=n.n('ShaderNodeTexCoord').outputs['Object']; a=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.55,'Detail':5.,'Roughness':.6}).outputs[0]; b=n.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':38.,'Detail':2.}).outputs[0]
n.l(n.ramp(n.math('ADD',n.math('MULTIPLY',a,.85),n.math('MULTIPLY',b,.15)),[(.30,(.44,.435,.42)),(.52,(.60,.585,.555)),(.72,(.68,.665,.635))]),n.b.inputs['Base Color']); n.bump(b,.04,.02)
mesh('desk',[(-14,-14,0),(14,-14,0),(14,14,0),(-14,14,0)],[(0,1,2,3)],[stone],smooth=False)
# ---------------- body, dial, hub
lathe('body',[(0,0),(1.16,0),(1.20,.04),(1.20,.24),(1.16,.28),(1.045,.28),(1.045,.13),(0,.13)],seg=160,m=brass,bevel=.012,sharp=50)
for i in range(72): a=TAU*i/72; o=box('tick',1.102*math.cos(a),1.102*math.sin(a),.279,.075 if i%6==0 else .04,.010,.004,navyE,0,a)
DISC=empty('disc'); DISC.location=(0,0,.14)
skyE=mat('skyE',(.2,.4,.5),.2,coat=.7,coat_r=.05); n=N(skyE); sx=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeTexCoord').outputs['Object']}).outputs[0]
n.l(n.ramp(n.n('ShaderNodeMapRange',{'Value':sx,'From Min':-1.,'From Max':1.}).outputs[0],[(0.,(.008,.020,.060)),(.40,(.020,.060,.130)),(.52,(.48,.22,.13)),(.62,(.62,.45,.27)),(.80,(.20,.47,.56)),(1.,(.16,.42,.55))]),n.b.inputs['Base Color']); n.l(n.b.inputs['Base Color'].links[0].from_socket,n.b.inputs['Emission Color'])
lathe('sky',[(0,0),(1.035,0),(1.035,.02),(0,.02)],seg=128,m=skyE).parent=DISC
def on(o,x,y,z,p=DISC): o.parent=p; o.location=(x,y,z); return o
VL=[]
for x,y,z_ in((-.62,-.05,.204),(-.50,-.09,.204),(.30,.0,.204),(.42,.03,.204),(.54,.01,.204),(-.20,-.32,.227),(-.08,-.33,.227),(.68,-.30,.227)): VL.append(box('vl',x,y,z_,.030,.036,.004,winM,0))
RS=.62; on(lathe('sun',[(0,0),(.20,0),(.19,.035),(.10,.062),(0,.07)],seg=64,m=goldS),RS,0,.02); 
for i in range(16): a=TAU*i/16; q=.262 if i%2 else .285; o=mesh('ray',[(.215,-.018,0),(q+.03,0,0),(.215,.018,0),(.215,0,.022)],[(0,1,3),(1,2,3),(0,3,2)],[goldS],smooth=False); o.rotation_euler[2]=a; on(o,RS,0,.022)
moonv=[]; A=np.linspace(-1.95,1.95,30); mo=[(.19*math.cos(a),.19*math.sin(a)) for a in A]; mi=[(.085+.155*math.cos(a),.155*math.sin(a)) for a in np.linspace(1.72,-1.72,26)]
mo=[(-x,y) for x,y in [( .19*math.cos(a),.19*math.sin(a)) for a in A]]; mi=[(.075-.158*math.cos(a),.158*math.sin(a)) for a in np.linspace(1.80,-1.80,26)]
o=slab('moon',mo+mi,0,.045,ivory,.012); on(o,-RS,0,.02).rotation_euler[2]=math.pi
moonE=mat('moonE',(.90,.87,.78),.35,emit=0.,ecol=(1.,.93,.75)); o.data.materials.clear(); o.data.materials.append(moonE)
R=random.Random(7); ST=[]
while len(ST)<26:
    a=R.uniform(math.pi*.56,math.pi*1.44); r=R.uniform(.28,.98); x,y=r*math.cos(a),r*math.sin(a)
    if math.hypot(x+RS,y)<.27 or any(math.hypot(x-p,y-q)<.11 for p,q in ST): continue
    ST.append((x,y)); s_=R.choice((.014,.018,.028)); on(ball('st',0,0,0,s_,moonE,.5,8),x,y,.022)
def hill(f,z,m):
    p=[(x,f(x)) for x in np.linspace(-1.035,1.035,400) if x*x+f(x)**2<1.035**2][::5]; a1=math.atan2(p[-1][1],p[-1][0]); a0=math.atan2(p[0][1],p[0][0]); a0=a0-TAU if a0>0 else a0; q=[(1.035*math.cos(a),1.035*math.sin(a)) for a in np.linspace(a1-.02,a0+.02,60)]
    p=p+q; ar=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
    return slab('hill',p if ar>0 else list(reversed(p)),z,.028,m,.007)
hill(lambda x:-.02+.13*math.sin(2.6*x+.4)+.04*math.sin(6*x),.175,hillB); hill(lambda x:-.26+.10*math.sin(2.3*x-1.2),.198,hillA); hill(lambda x:-.50+.07*math.sin(2.8*x+2.),.222,brass)
HUB=lathe('hub',[(0,0),(.145,0),(.155,.02),(.155,.20),(.135,.225),(.07,.236),(0,.238)],seg=96,m=enam,bevel=.006,sharp=60)
# ---------------- eight petals: closed they are the lid, open they are the rays of a sun
PT=[]; NP=8; RI,RO=.185,1.045
def petal(k):
    a0,a1=-math.pi/NP+.006,math.pi/NP-.006; v=[];f=[]; nr,na=14,10; H=1.09
    zt=lambda r:.10-.055*(r/RO)**2.2
    for lay in(0,1):
        for i in range(nr+1):
            r=RI+(RO-RI)*i/nr
            for j in range(na+1): a=a0+(a1-a0)*j/na; a*=1-0*.0; v.append((r*math.cos(a)-H,r*math.sin(a),zt(r) if lay else 0))
    w=na+1; T=(nr+1)*w; idx=[]
    for i in range(nr):
        for j in range(na):
            q=i*w+j; f+=[(q,q+1,q+w+1,q+w),(T+q,T+q+w,T+q+w+1,T+q+1)]; idx+=[1,0]
    for j in range(na): f+=[(j,T+j,T+j+1,j+1),(nr*w+j,nr*w+j+1,T+nr*w+j+1,T+nr*w+j)]; idx+=[0,0]
    for i in range(nr): q=i*w; f+=[(q,q+w,T+q+w,T+q),(q+na,T+q+na,T+q+w+na,q+w+na)]; idx+=[0,0]
    o=mesh('petal',v,f,[brass,enam],idx,sharp=40); bev(o,.010,3,40); g=mesh('inl',[],[],[]); bpy.data.objects.remove(g)
    e=empty('ph'); e.rotation_euler[2]=TAU*k/NP+math.pi/2; h=empty('hinge',e); h.location=(H,0,.285); o.parent=h; tube('pin',[(0,-.09,-.004),(0,.09,-.004)],.026,brassS,12).parent=h; PT.append(h)
for k in range(NP): petal(k)
# ---------------- on the desk: a cup, a book, a pencil, spectacles of light
lathe('cup',[(0,.0),(.42,0),(.50,.05),(.62,.62),(.64,.86),(.60,.86),(.575,.62),(.46,.10),(0,.09)],seg=96,m=white,bevel=.01).location=(-.50,3.00,.07); lathe('cof',[(0,0),(.585,0),(.585,.01),(0,.01)],seg=64,m=mat('cof',(.035,.014,.006),.12)).location=(-.50,3.00,.74); lathe('sau',[(0,0),(.5,0),(.92,.10),(.95,.13),(.5,.055),(0,.05)],seg=96,m=white).location=(-.50,3.00,.01)
o=tube('han',[(.60+.27*math.sin(a),0,.45-.24*math.cos(a)) for a in np.linspace(0,math.pi,20)],.05,white,12); o.location=(-.50,3.00,.07); o.rotation_euler[2]=-.6
# ---------------- a branch outside the window, only its shadow is seen
LV=[]; lm=mat('lv',(.1,.15,.1),.9)
def branch(org,ang,n_,L,s):
    e=empty('br'); e.location=org; e.rotation_euler[2]=ang; tube('tw',[(L*u,.25*math.sin(2*u),0) for u in np.linspace(0,1,14)],.035,lm,6).parent=e
    for i in range(n_):
        u=(i+1)/n_; q=empty('lf',e); q.location=(L*u,.25*math.sin(2*u),0); pts=[(s*x,s*.30*math.sin(math.pi*x**.8)*g,0) for g in(1,-1) for x in(np.linspace(0,1,12) if g==1 else np.linspace(1,0,12)[1:-1])]; mesh('l',pts,[tuple(range(len(pts)))],[lm],smooth=False).parent=q; q.rotation_euler=(.4*math.sin(i*2.1),.3*math.cos(i*1.3),(1 if i%2 else -1)*.85); LV.append((q,q.rotation_euler.copy(),i))
    e.hide_render=False; return e
BR=empty('win'); 
for a in(branch((-3.4,-.6,0),.35,11,4.8,1.35),branch((-3.2,2.1,0),-.05,10,4.4,1.25),branch((3.6,-2.2,0),2.5,8,3.4,1.2)): a.parent=BR
for x in(-3.9,0.,3.9): box('mu',x,0,0,.34,9.4,.08,lm,0,par=BR)
for y in(-4.6,0.,4.6): box('mu',0,y,0,8.1,.34,.08,lm,0,par=BR)
box('sh',-9,0,0,9.8,24,.08,lm,0,par=BR); box('sh',9,0,0,9.8,24,.08,lm,0,par=BR); box('sh',0,10.4,0,8.4,11.3,.08,lm,0,par=BR); box('sh',0,-10.4,0,8.4,11.3,.08,lm,0,par=BR)
def tree_(o):
    for c in o.children: yield c; yield from tree_(c)
for o in tree_(BR): o.visible_camera=False; o.visible_glossy=False
SUN=bpy.data.lights.new('sun','SUN'); sun=link(bpy.data.objects.new('sun',SUN)); sun.rotation_mode='QUATERNION'
sb=area('sb',(-3,5,7),(0,0,0),5,60,(1,1,1)); s2=area('s2',(4,-1,6),(0,0,0),3,20,(1,1,1)); LP=area('lp',(3.2,3.8,3.4),(0,.3,0),.9,0,(1.,.60,.28))
cam=camera(95)
# five lights: direction, sun energy, colour, softness, sky colour, sky level, box light, lamp, window shift
LT={0:((.80,-.42,-.42),5.6,(1.,.58,.38),1.2,(.50,.50,.74),.36,24,0,(1.75,2.0)),      # before anyone is up: the button, closed
    1:((.70,-.34,-.70),6.4,(1.,.83,.62),1.0,(.96,.84,.90),.74,56,0,(1.15,.75)),         # pale morning
    2:((.16,.34,-1.),4.2,(.97,.98,1.),.7,(.52,.72,.98),.62,40,0,(.25,.9)),           # bright noon
    3:((-.86,-.22,-.44),5.6,(1.,.40,.10),1.0,(.62,.28,.22),.34,16,0,(-.3,.3)),        # amber evening
    5:((-.80,.06,-.40),4.6,(1.,.34,.46),1.1,(.56,.30,.66),.46,20,0,(-.5,.2)),         # the pink minutes after sunset
    4:((-.44,.24,-.76),1.0,(.30,.48,1.),1.0,(.05,.11,.36),.20,4,42,(0.,.4))}          # deep blue night
SW=[(P1,0,1),(P2,1,2),(P3,2,3),(PD,3,5),(P4,5,4),(P5,4,0)]
def states(t):      # which light, and while a new one spreads: the old, the new and how far it has come
    a=0
    for p,x,y in SW:
        if t>=p+.02: a=y
        if p+.02<=t<p+1.12: return x,y,(t-p-.02)/1.1
    return a,a,1.
# ---------------- one small living thing for each light
bfm=mat('bfm',(.62,.80,.86),.55); bfd=mat('bfd',(.03,.03,.04),.5)
BF=empty('bf'); lathe('bb',[(0,0),(.012,.02),(.017,.10),(.012,.20),(0,.23)],seg=16,m=bfd).parent=BF; BF.children[0].rotation_euler[0]=-math.pi/2; BF.children[0].location=(0,-.11,.03)
BW=[]
def chk(q):
    for _ in range(3): q=[p_ for a,b in zip(q,q[1:]+q[:1]) for p_ in((.78*a[0]+.22*b[0],.78*a[1]+.22*b[1]),(.22*a[0]+.78*b[0],.22*a[1]+.78*b[1]))]
    return q
for g in(1,-1):
    e=empty('bw',BF); e.location=(0,0,.035)
    for q in([(0,.02),(.06,.13),(.17,.21),(.25,.20),(.26,.12),(.19,.03),(.06,-.01)],[(0,0),(.12,-.01),(.19,-.07),(.18,-.15),(.11,-.19),(.04,-.13)]):
        q=chk(q); P=[(g*x*1.15,y*1.15) for x,y in q]; P=P if g>0 else P[::-1]; o=slab('wg',P,0,.006,bfm,.002); o.parent=e
        C_=(sum(x for x,_ in P)/len(P),sum(y for _,y in P)/len(P)); o2=slab('wd',[(C_[0]+(x-C_[0])*1.10,C_[1]+(y-C_[1])*1.10) for x,y in P],-.003,.004,bfd,.001); o2.parent=e
    BW.append((e,g))
def show(e,v):
    for c in e.children_recursive: c.hide_render=not v
LAND=V((-1.12,1.12,.36))
def butterfly(t,st):
    show(BF,(st==1 and t>.75) or st==5)
    a,b=(smooth(t,.80,1.62),smooth(t,P2+.02,P2+.9)) if t<5 else (smooth(t,PD+.35,PD+1.25),smooth(t,P4+.02,P4+.9)); fl=1-a+b; p=V((3.2,.9,2.2))*(1-a)+LAND*a; p+=V((-.35*math.sin(math.pi*a),.25*math.sin(TAU*a),.25*math.sin(math.pi*a))); p+=V((-1.6,1.2,2.0))*b
    fl=min(1,fl*6); BF.location=p+V((0,0,.05*fl*math.sin(TAU*4*t))); BF.rotation_euler=(.15*fl,0,-.5+1.2*(1-a)+.9*b); w=(.55+.75*math.sin(TAU*5*t))*fl+(1-fl)*(.62+.42*math.sin(TAU*.9*(t-2.35)))
    for e,g in BW: e.rotation_euler[1]=-g*w
BD_=empty('bird'); q=[(0,.30),(.10,.10),(.45,.22),(.95,.02),(.52,.02),(.14,-.12),(.09,-.38),(.22,-.62)]; q=q+[(-x,y) for x,y in q[::-1][:-1]]
for _ in range(3): q=[p_ for a,b in zip(q,q[1:]+q[:1]) for p_ in((.8*a[0]+.2*b[0],.8*a[1]+.2*b[1]),(.2*a[0]+.8*b[0],.2*a[1]+.8*b[1]))]
mesh('bd',[(x,y,0) for x,y in q],[tuple(range(len(q)))],[lm],smooth=False).parent=BD_; BD_.children[0].visible_camera=False; BD_.children[0].visible_glossy=False
def bird(t,st):
    show(BD_,st==2 and P2+.5<t<P3+.2); d=V(LT[2][0]).normalized(); u=(t-P2-.60)/1.45; g=V((3.4-6.8*u,-3.3+2.5*u+.35*math.sin(math.pi*u),0)); BD_.location=g-d*3.2; BD_.rotation_euler=(0,0,math.atan2(2.5,-6.8)-math.pi/2); BD_.scale=(1.15*(.80+.20*math.cos(TAU*1.3*t)),1.15,1)
LB=empty('lb'); lbm=mat('lbm',(.72,.05,.02),.22,coat=.6,coat_r=.1)
o=ball('ls',0,0,.028,.075,lbm,.72,24); o.parent=LB; o=ball('lh',0,.070,.022,.034,bfd,.8,16); o.parent=LB
for x,y in((.034,.030),(-.034,.030),(.040,-.022),(-.040,-.022),(0,-.052),(0,.004)): z=.028+.72*math.sqrt(max(0,.075**2-x*x-y*y)); o=ball('lp',x,y,z,.013,bfd,.45,10); o.parent=LB
LL=[]
for i in range(6): sg=1 if i%2 else -1; e=empty('ll',LB); e.location=(sg*.05,(.035,0,-.035)[i//2],.018); box('l',sg*.022,0,0,.045,.008,.008,bfd,0,par=e); LL.append((e,sg,i))
RB,ZB=1.13,.30
def ladybird(t,st):
    show(LB,st in(3,4,5)); a=math.radians(-128+19*(t-P3-.2)); LB.scale=(1.35,)*3; LB.location=(RB*math.cos(a),RB*math.sin(a),ZB); LB.rotation_euler=(0,0,a+.10*math.sin(TAU*1.1*t))
    for e,sg,i in LL: e.rotation_euler[2]=.45*math.sin(TAU*3.2*t+(0 if i in(0,3,4) else math.pi))
def press(t): return sum(ramp(t,p-.10,p)*(1-smooth(t,p+.04,p+.34)) for p in(P1,P2,P3,PD,P4,P5))
def ang(t):   # where the sun stands on the dial, degrees
    a=172.; a-=30*smooth(t,P1+.1,P1+1.3); a-=52*smooth(t,P2+.02,P2+1.2); a-=62*smooth(t,P3+.02,P3+1.2); a-=34*smooth(t,PD+.02,PD+1.2); a-=84*smooth(t,P4+.02,P4+1.3); a-=98*smooth(t,P5-.1,P5+.8); return a
def back(u,s=1.25): u=min(1,max(0,u)); u=u*u*(3-2*u) if 0 else u; return 1+(s+1)*(u-1)**3+s*(u-1)**2
def update(t,st=0):
    t=t%DUR; butterfly(t,st); bird(t,st); ladybird(t,st); p=press(t); HUB.location=(0,0,.150+.0-.055*p); op=[]
    for k,h in enumerate(PT):
        a=ramp(t,P1+.08+.045*k,P1+.80+.045*k); a=a*a*(3-2*a); c=smooth(t,P5+.10+.045*k,P5+.85+.045*k); settle=.045*math.sin(16*(t-P1-.80-.045*k))*math.exp(-6*max(0,t-P1-.80-.045*k)) if t>P1+.80+.045*k and t<P5 else 0
        h.rotation_euler[1]=math.radians(188)*(a-c)+settle; h.location.z=.285-.012*p*(1-a)
    DISC.rotation_euler[2]=math.radians(ang(t)); d_,se,sc,so,wc,wl,bx,lp_,sh=LT[st]; d=V(d_).normalized(); sun.rotation_quaternion=d.to_track_quat('-Z','Y'); SUN.energy=se; SUN.color=sc; SUN.angle=math.radians(so); W.inputs[0].default_value=(*wc,1); W.inputs[1].default_value=wl; sb.data.energy=bx; s2.data.energy=bx*.35; sb.data.color=tuple(.45+.55*x for x in wc); LP.data.energy=lp_
    enam.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=(.05,.04,.03,.05,.20,.10)[st]; skyE.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=(.10,.16,.10,.42,0,.34)[st]
    BR.location=V((sh[0],sh[1],0))-d*(5.2/max(.25,-d.z)); BR.rotation_euler=(0,0,.10)
    for q,r,i in LV: q.rotation_euler=(r[0]+.22*math.sin(TAU*3*t/DUR+i),r[1]+.16*math.sin(TAU*4*t/DUR+i*.7),r[2]+.10*math.sin(TAU*3*t/DUR+i*.5))
    ni=1. if st==4 else 0.; moonE.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.5*ni
    for i,o in enumerate(VL): setc(o,5*(1. if i<3 else ramp(t,P4+.6+.09*i,P4+.75+.09*i)) if st==4 else (5*ramp(t,PD+.75+.35*i,PD+.9+.35*i) if st==5 and i<3 else 0))
    for o in VL: o.hide_render=o.color[0]<.02
    z=smooth(t,P1,P1+1.35)-smooth(t,P5+.1,P5+1.42); H=6.55+.92*z; yaw=math.radians(-9); pit=math.radians(55+4*z); tg=V((0,.30+.02*z,.12)); aim(cam,tg+V((math.sin(yaw)*math.cos(pit),-math.cos(yaw)*math.cos(pit),math.sin(pit)))*H*95/36,tg)   # still while the colours change
def reach():         # how far every pixel is from the button, along the desk
    w=int(S.render.resolution_x*S.render.resolution_percentage/100); h=int(S.render.resolution_y*S.render.resolution_percentage/100); M=np.array(cam.matrix_world); k=36/95/2
    X,Y=np.meshgrid(((np.arange(w)+.5)/w*2-1)*k*w/h,(1-(np.arange(h)+.5)/h*2)*k); D=np.stack([X,Y,-np.ones_like(X)],-1)@M[:3,:3].T; o=M[:3,3]; q=(.55-o[2])/D[...,2]; return np.hypot(o[0]+D[...,0]*q,o[1]+D[...,1]*q)
def film(frames,out,pct,spp):
    from PIL import Image
    S.render.resolution_percentage=pct; S.cycles.samples=spp; os.makedirs(out,exist_ok=True)
    for f in frames:
        p=f'{out}/f{f:04d}.png'
        if os.path.exists(p): continue
        q=time.time(); t=((f+6)%369)/30; a,b,u=states(t); I=[]      # the film starts at the first press
        for st in ((a,b) if a!=b else (b,)):
            S.frame_set(f); update(t,st); bpy.context.view_layer.update(); S.render.filepath=out+'/_t.png'; bpy.ops.render.render(write_still=True); I.append(np.asarray(Image.open(out+'/_t.png').convert('RGB')).astype(float))
        if len(I)==2: u=u*u*(3-2*u)*.6+.4*u; w=.15+1.15*u; r_=-w+u*(7.2+w); m=np.clip((r_+w-reach())/w,0,1)[...,None]; m=m*m*(3-2*m); im=I[0]*(1-m)+I[1]*m
        else: im=I[0]
        Image.fromarray(np.clip(im+.5,0,255).astype('uint8')).save(p+'.tmp','PNG'); os.replace(p+'.tmp',p); print('FR',f,a,b,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    a=sys.argv[1:]; out=os.environ.get('BL_OUT','/tmp/toy/d')
    if a[0]=='still': shutil.rmtree(out+'/still',ignore_errors=True); film([round(float(x)*30) for x in a[1].split(',')],out+'/still',int(a[2]),int(a[3]))
    else: p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); film(range(int(a[1])+p,int(a[2]),n),out+'/fr',int(os.environ.get('PCT',100)),int(a[3]))
