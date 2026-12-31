"""A pair of sneakers walks a whole year by itself. 14 s, 420 pictures, the last runs into the first.
python shoes.py still <times> <pct> <spp>   |   anim <first> <end> <spp> [part parts]"""
import kit
from shoe import *; import walk; from walk import T,X,YW,TL,LP
S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'; S.view_settings.exposure=0.; S.cycles.max_bounces=5
DUR=walk.DUR; T0=float(np.interp(-LP+26.25+.35-26.25+0.,[0,1],[0,1])) if 0 else None
A=Shoe(1); B=Shoe(-1); K0,K1=-2,10; UP=[]        # UP: functions of time, one list for all grounds
def rnd(k): return random.Random(100+(k%7)*13)
def at(k,x,y): return (k*TL+x,y)
def inst(src,par,x,y,z=0,rot=(0,0,0),s=1.):
    o=link(bpy.data.objects.new('i',src.data)); o.parent=par; o.location=(x,y,z); o.rotation_euler=rot; o.scale=(s,)*3 if isinstance(s,(int,float)) else s; return o
def hidden(o): o.hide_render=True; return o
def ground(k,m,h=.5):
    box('und',(k+.5)*TL,0,-.03-h,TL+.02,34,h,mat('und',(.05,.09,.10),.9),b=0); return box('gr',(k+.5)*TL,0,-h,TL-.012,34,h,m,b=0 if m is WET else .018)
falls=[(i,float(T[i]),float(X[i]),YW if i%2==0 else -YW) for i in range(len(T))]
def infalls(k): return [f for f in falls if k*TL-.3<f[2]<(k+1)*TL+.3]
def soleshape(side,g=.012,n=40):
    xo=np.linspace(X0+.003,X1-.003,n); a=[];b=[]
    for x in xo: w,c=half(x,side); a.append((x,c+w+g)); b.append((x,c-w-g))
    return a+b[::-1]
def printmesh(side,m,depth):
    "a shallow footprint: dark hollow with a raised rim and a few tread bars"
    o=soleshape(side); k=len(o); v=[(x,y,.004) for x,y in o]; me=mesh('pr',v,[tuple(range(k))],[m],smooth=False); return hidden(me)
def prints(k,m,rim):
    P_=[printmesh(1,m,0),printmesh(-1,m,0)]; R_=[]
    for sd in(1,-1):
        pts=[(x,y,.004) for x,y in soleshape(sd,.022)]; R_.append(hidden(tube('rim',pts+pts[:2],.017,rim,seg=8)))
    L=[]
    for i,t,x,y in infalls(k):
        if not(k*TL+.35<x<(k+1)*TL-.45): continue
        sd=0 if y>0 else 1; L.append((t,[inst(P_[sd],None,x,y),inst(R_[sd],None,x,y)]))
    def f(tm):
        for t,os_ in L:
            for o in os_: o.hide_render=tm<t+.05
    UP.append(f)
# ------------------------------------------------------------ the seven grounds
def snow(k):
    m=SNOW; ground(k,m); r=rnd(k); prints(k,mat('sp',(.50,.62,.80),.9),m)
    for i in range(34):
        x,y=r.uniform(.1,TL-.1),r.choice((-1,1))*r.uniform(.62,5); y=y-1. if -1.7<y<0 else y; s=r.uniform(.04,.20)*(1 if abs(y)>1 else .45); b=inst(SB,None,*at(k,x,y),0,(0,0,r.uniform(0,6)),(s*r.uniform(1,1.6),s,s*r.uniform(.45,.8)))
    fl=[inst(FLK,None,0,0,0,(0,0,0),r.uniform(.6,1.5)) for i in range(70)]; pr=[(r.uniform(0,TL),r.uniform(-3.5,3.5),r.uniform(0,1),r.uniform(0,6)) for _ in fl]
    def f(t):
        for o,(x,y,p,q_) in zip(fl,pr): u=(p+t*3/DUR)%1; o.location=(k*TL+x+.12*math.sin(TAU*t*2/DUR+q_),y+.12*math.sin(TAU*t*3/DUR+q_*2),2.6*(1-u)); z_=2.6*(1-u); o.hide_render=bool(x-1.05*z_<.15 or(y<-1 and z_>1.5))
    UP.append(f)
def rain(k):
    ground(k,WET); r=rnd(k); dr=[inst(DROP,None,0,0) for i in range(80)]; pr=[(r.uniform(0,TL),r.uniform(-4,4),r.uniform(0,1)) for _ in dr]; rg=[inst(RING,None,*at(k,x,y),.004) for x,y,_ in pr]
    for i in range(6): x,y=r.uniform(.5,TL-.5),(r.uniform(-3.6,-1.75) if i%2==0 else r.uniform(1.0,3.6)); inst(STONE,None,*at(k,x,y),0,(0,0,r.uniform(0,6)),(r.uniform(.12,.3),r.uniform(.1,.22),r.uniform(.05,.10)))
    big=[(t,[inst(RINGB,None,x+.08,y,.005+.001*j) for j in range(3)],[inst(DOT,None,0,0) for j in range(16)],[(r.uniform(0,TAU),r.uniform(.7,1.7),r.uniform(1.2,2.6),r.uniform(.6,1.5)) for j in range(16)],x,y) for i,t,x,y in infalls(k) if k*TL+.1<x<(k+1)*TL-.2]
    def f(t):
        for o,g,(x,y,p) in zip(dr,rg,pr):
            u=(p+t*14/DUR)%1; o.location=(k*TL+x,y,3.2*(1-u/.8) if u<.8 else -1); z_=o.location[2]; o.hide_render=bool(z_<0 or x-1.05*z_<.1 or(y<-1 and z_>1.4)); q_=(u-.8)/.2; g.hide_render=bool(q_<0); g.scale=(.03+.12*max(0,q_),)*2+(max(.02,1-q_)*.5,)
        for tt,rs,ds,dp,x,y in big:
            a=t-tt
            for j,o in enumerate(rs): u=(a-.07*j)/.75; o.hide_render=bool(not 0<u<1); e=1-(1-min(1,max(0,u)))**2; o.scale=((.42+.50*e)*(1-.16*j)*1.25,(.42+.50*e)*(1-.16*j)*.85,max(.02,1-u)*.9)
            for o,(an,v,vz,s) in zip(ds,dp): z=.03+vz*a-4.9*a*a; o.hide_render=bool(a<0 or z<0); o.location=(x+.10+math.cos(an)*(.30+v*a),y+math.sin(an)*(.15+v*a),z); o.scale=(s,)*3
    UP.append(f)
def meadow(k):
    ground(k,EARTH); r=np.random.default_rng(3); n=15000; x=r.uniform(.03,TL-.03,n); y=r.uniform(-5.2,5.2,n); keep=np.ones(n,bool)
    F=[(fx-k*TL,fy) for i,t,fx,fy in infalls(k)]
    for fx,fy in F: keep&=~((np.abs(x-fx-.04)<.56)&(np.abs(y-fy)<.185))
    n=len(x); h=r.uniform(.07,.15,n)*np.clip(.55+np.abs(y)*.5,.55,1.35)*np.where(keep,1.,.16); a=r.uniform(0,TAU,n); w=.016; bx,by=np.cos(a)*w,np.sin(a)*w; lx,ly=r.normal(0,.04,n),r.normal(0,.04,n); v=np.zeros((n*5,3)); v[0::5]=np.c_[x-bx,y-by,0*x]; v[1::5]=np.c_[x+bx,y+by,0*x]; v[2::5]=np.c_[x+bx*.8+lx*.4,y+by*.8+ly*.4,h*.55]; v[3::5]=np.c_[x-bx*.8+lx*.4,y-by*.8+ly*.4,h*.55]; v[4::5]=np.c_[x+lx,y+ly,h]
    v[:,0]+=k*TL; fc=[]; 
    for i in range(n): j=5*i; fc+=[(j,j+1,j+2,j+3),(j+3,j+2,j+4)]
    ix=np.repeat(r.integers(0,3,n),2).tolist(); mesh('grass',v,fc,GR,ix,smooth=False); R_=rnd(k); fl=[]
    for i in range(60):
        x,y=R_.uniform(.15,TL-.15),R_.choice((-1,1))*(.50+abs(R_.gauss(0,1.5))); 
        if -1.6<y<-.62 or any(abs(x-fx)<.62 and abs(y-fy)<.33 for fx,fy in F): continue
        s=R_.uniform(.8,1.5); e=empty('fl'); e.location=(*at(k,x,y),0); hd=inst(DAISY if i%4 else POPPY,e,0,0,.17,(R_.uniform(-.3,.3),R_.uniform(-.3,.3),0),s); inst(STEM,e,0,0); fl.append((e,x+k*TL,R_.uniform(0,.3),R_.uniform(0,6)))
    def f(t):
        p=walk.body(t)
        for e,x,d,q_ in fl: u=min(1,max(0,(p+2.7-d*2-x)/.9)); e.scale=(max(.001,1-(1-u)**3+.25*math.sin(math.pi*u)),)*3; e.rotation_euler=(.10*math.sin(TAU*t*5/DUR+q_),.12*math.sin(TAU*t*4/DUR+q_),0)
    UP.append(f)
def beach(k):
    ground(k,SAND); r=rnd(k); prints(k,mat('sd',(.62,.44,.25),.95),SAND)
    had=[]
    for i in range(16):       # the strip behind the words stays empty
        for _ in range(60):
            x=r.uniform(.2,TL-.2); y=-r.uniform(1.75,3.4) if i%4 else r.uniform(.55,.78)
            if all(math.hypot(x-a,y-b)>.42 for a,b in had): break
        had.append((x,y)); inst((SHELL,STAR,PEB)[i%3],None,*at(k,x,y),.0,(0,0,r.uniform(0,6)),r.uniform(.7,1.3))
    N_=60; wt=mesh('wv',[(0,0,0)]*(N_*4),[(i*4+j,i*4+j+1,(i+1)*4+j+1,(i+1)*4+j) for i in range(N_-1) for j in range(3)],[SEA]); fo=mesh('fo',[(0,0,0)]*(N_*8),[(i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j) for i in range(N_-1) for j in range(8)],[FOAM])
    cr=empty('crab'); inst(CRAB,cr,0,0,.05,(0,0,0),1.)
    for sx in(-1,1):
        inst(EYE,cr,.02*sx+0,.045,.105,(0,0,0),1.); inst(CLAW,cr,.105*sx,.05,.06,(0,0,0),1.)
        for j in range(3): inst(LEG,cr,.085*sx,-.045+.04*j,.02,(0,0,(0 if sx>0 else math.pi)+(.4-.4*j)*sx),1.)
    def f(t):
        q_=TAU*t*4/DUR; v=[];w=[]
        for i in range(N_):
            x=k*TL+.005+(TL-.01)*i/(N_-1); y=1.82+.16*math.sin(q_+.0)+.12*math.sin(x*1.7+q_)+.05*math.sin(x*4.1-q_); v+=[(x,y,.012),(x,y+.25,.022),(x,y+2.,.045),(x,17,.05)]; rr=.028+.010*math.sin(x*9+q_)
            for j in range(8): a=TAU*j/8; w.append((x,y+math.cos(a)*rr*1.5,.014+math.sin(a)*rr*.7))
        for o,d in((wt,v),(fo,w)): o.data.vertices.foreach_set('co',np.array(d,'f4').ravel()); o.data.update()
        a=t-((k//7)*DUR+CR0); cr.location=(k*TL+1.55+.62*max(-2,min(3.4,a)),1.54-.02*a,.012*abs(math.sin(a*22))); cr.rotation_euler=(0,.06*math.sin(a*22),.1)
    UP.append(f)
def street(k):
    ground(k,ASPH)
    for i in range(4): box('zs',(k+(i+.5)/4)*TL,0,0,.50,9.5,.007,PAINT,b=.0)
    r=rnd(k)
    for i,(x,y) in enumerate([(.9,-1.6),(2.9,1.5)]): inst(HOLE,None,*at(k,x,y),0) if 0 else None
    lf=inst(LEAFO[0],None,0,0,0,(0,0,0),1.2); bg=inst(LEAFO[2],None,0,0,0,(0,0,0),1.)
    def f(t):
        a=t-((k//7)*DUR+walk_t(4)); 
        for o,o1,o2 in((lf,.0,-.75),(bg,.8,.95)): u=a*.9+o1; o.location=(k*TL+3.6-u*.55,o2+.25*math.sin(u*2.1),.06+.07*abs(math.sin(u*3.3))); o.rotation_euler=(u*4,u*2.4,u*3)
    UP.append(f)
def autumn(k):
    ground(k,OCH); r=rnd(k); F=[(t,x,y) for i,t,x,y in infalls(k)]; L=[]
    for i in range(330):
        x=k*TL+r.uniform(.08,TL-.08); y=r.gauss(0,1.7); o=inst(LEAFO[r.randrange(4)],None,x,y,.012+r.uniform(0,.035),(r.uniform(-.25,.25),r.uniform(-.25,.25),r.uniform(0,TAU)),r.uniform(.8,1.5)); kick=[]
        for t,fx,fy in F:
            d=math.hypot(x-fx-.1,(y-fy)*1.5)
            if d<.75: kick.append((t-.10+d*.10,math.atan2((y-fy)*1.5,x-fx+.25),(.75-d)*1.5+.25,r.uniform(.8,1.6),[r.uniform(-9,9) for _ in range(3)]))
        L.append((o,V(o.location),V(o.rotation_euler),sorted(kick)[:2]))
    air=[(inst(LEAFO[j%4],None,0,0,0,(0,0,0),1.3),r.uniform(0,TL),r.uniform(-2.6,2.6),r.uniform(0,1),r.uniform(0,6)) for j in range(16)]
    def f(t):
        for o,p,ro,ks in L:
            if not ks: continue
            q_=p.copy(); e=ro.copy()
            for tt,an,v,h,w in ks:
                a=t-tt
                if a<=0: continue
                te=.42*h; b=min(a,te); u=b/te; q_+=V((math.cos(an)*v*(b-.3*b*b),math.sin(an)*v*(b-.3*b*b),1.05*h*.42*4*u*(1-u)*.5)); s_=u*(2-u); e.x+=w[0]*.35*s_*(1-s_)*2; e.y+=w[1]*.35*s_*(1-s_)*2; e.z+=w[2]*.2*s_
            o.location=q_; o.rotation_euler=e
        for o,x,y,p,q_ in air: u=(p+t*3/DUR)%1; o.location=(k*TL+x+.35*math.sin(TAU*u*2+q_),y+.3*math.cos(TAU*u*2+q_),2.4*(1-u)); o.rotation_euler=(1.0*math.sin(TAU*u*2+q_),.8*math.cos(TAU*u*2+q_),q_+u*5)
    UP.append(f)
def home(k):
    ground(k,GAP)
    r=rnd(k); n=9; w=TL/n
    for i in range(n):
        y=-6-r.uniform(0,2)
        while y<7: l=r.uniform(2.2,3.6); box('pl',(k+(i+.5)/n)*TL,y+l/2,-.05,w-.008,l-.008,.058,WOOD[r.randrange(3)],b=.004); y+=l
    hx=walk.HX+((k-6)//7)*LP+.04; slab('mat',[(hx+x,y) for x,y in blob(.92,.78,9)],.008,.034,MAT_,b=.012); slab('mat2',[(hx+x,y) for x,y in blob(.80,.66,9)],.03,.016,MAT2,b=.004)
    e=empty('pot'); e.location=(hx+.45,1.72,.008); o=inst(POT,e,0,0)
    for j in range(13): a=j*2.4; inst(PLL,e,.05*math.cos(a),.05*math.sin(a),.36,(0,-.35-.055*j*.8,a),1.1-.03*j)
    for sd in(1,-1): sl=empty('sl'); sl.location=(hx-1.05+.05*sd,1.42+.17*sd,.008); sl.rotation_euler=(0,0,.9+.08*sd); inst(SLIP,sl,0,0)
# ------------------------------------------------------------ what they are made of
SNOW=mat('snow',(.86,.91,.97),.75,sss=.1); q=N(SNOW); q.bump(q.n('ShaderNodeTexNoise',{'Vector':q.n('ShaderNodeTexCoord').outputs['Object'],'Scale':3.,'Detail':5.}).outputs[0],.25,.06)
def two(name,a,b,scale,rough,bump=.2,dist=.01,detail=4.):
    m=mat(name,a,rough); q=N(m); f=q.n('ShaderNodeTexNoise',{'Vector':q.n('ShaderNodeTexCoord').outputs['Object'],'Scale':scale,'Detail':detail}).outputs[0]; q.l(q.ramp(f,[(.35,a),(.65,b)]),q.b.inputs['Base Color']); q.bump(f,bump,dist); return m
WET=mat('wet',(.055,.115,.22),.35); q=N(WET); f_=q.n('ShaderNodeTexNoise',{'Vector':q.n('ShaderNodeTexCoord').outputs['Object'],'Scale':.75,'Detail':1.5}).outputs[0]; q.l(q.ramp(f_,[(.47,(.10,.19,.33)),(.51,(.045,.10,.20))]),q.b.inputs['Base Color']); q.l(q.ramp(f_,[(.47,(.55,.55,.55)),(.51,(.04,.04,.04))]),q.b.inputs['Roughness'])
EARTH=mat('earth',(.16,.34,.12),.9); GR=[mat('gr%d'%i,c,.7) for i,c in enumerate([(.22,.48,.14),(.30,.58,.18),(.40,.66,.22)])]
SAND=two('sand',(.93,.74,.47),(.96,.80,.55),14.,.9,.35,.02); SEA=mat('sea',(.10,.55,.58),.08,coat=.3); FOAM=mat('foam',(.97,.98,.97),.7)
ASPH=two('asph',(.085,.090,.115),(.11,.115,.14),60.,.85,.3,.006); PAINT=two('paint',(.93,.91,.85),(.88,.86,.80),30.,.6,.1,.003)
OCH=mat('och',(.52,.26,.10),.9); GAP=mat('gap',(.16,.08,.04),.8)
WOOD=[]
for i,c in enumerate([(.66,.40,.20),(.72,.45,.24),(.61,.36,.18)]):
    m=mat('wood%d'%i,c,.38,coat=.2,coat_r=.25); q=N(m); mp=q.n('ShaderNodeMapping',{'Vector':q.n('ShaderNodeTexCoord').outputs['Object'],'Scale':(9.,.9,1.),'Location':(i*3.,i*7.,0)}).outputs[0]; f_=q.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':2.2,'Detail':6.,'Distortion':.6}).outputs[0]; q.l(q.ramp(f_,[(.3,tuple(x*.82 for x in c)),(.7,tuple(min(1,x*1.10) for x in c))]),q.b.inputs['Base Color']); WOOD.append(m)
MAT_=mat('mat1',(.07,.13,.24),.95); MAT2=two('mat2',(.88,.83,.72),(.80,.74,.62),90.,.95,.6,.01)
SB=hidden(ball('sb',0,0,.0,1,SNOW)); FLK=hidden(ball('fk',0,0,0,.018,mat('flake',(.97,.98,1),.8),seg=8))
DROP=hidden(cyl('dp',0,0,0,.0028,.14,mat('drop',(.75,.86,.97),.2,emit=.35,ecol=(.6,.8,1.)),b=0,seg=6)); DOT=hidden(ball('dt',0,0,0,.013,mat('dot',(.72,.85,.97),.08,emit=.2,ecol=(.5,.75,1.)),seg=8)); RING=hidden(lathe('rg',[(.96,0),(1.,.02),(1.04,0)],seg=64,m=mat('ring',(.62,.80,.95),.15,emit=.25,ecol=(.5,.75,1.)))); STONE=hidden(ball('stn',0,0,0,1,mat('stone',(.20,.29,.42),.45))); RINGB=hidden(lathe('rgb',[(.984,0),(1.,.01),(1.016,0)],seg=64,m=mat('ring',(.62,.80,.95),.15,emit=.25,ecol=(.5,.75,1.))))
def petals(name,n,rr,w,m,mc,cup=.02):
    v=[];f=[];ix=[]
    for i in range(n):
        a=TAU*i/n; c,s=math.cos(a),math.sin(a); b=len(v)
        for u in np.linspace(0,1,6):
            for sd in(-1,0,1): r_=.012+rr*u; ww=w*math.sin(math.pi*min(1,.12+.80*u))**.7*sd; v.append((c*r_-s*ww,s*r_+c*ww,cup*u*u+.004*(sd==0)))
        for j in range(5):
            for l in range(2): p=b+j*3+l; f.append((p,p+3,p+4,p+1)); ix.append(0)
    o=mesh(name,v,f,[m,mc],ix); cc=ball('c',0,0,.006,.020,mc,.6,seg=10); bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); cc.select_set(True); o.select_set(True); bpy.ops.object.join(); return hidden(o)
DAISY=petals('daisy',11,.058,.013,mat('pet',(.97,.96,.92),.6),mat('yol',(.98,.66,.08),.6)); POPPY=petals('poppy',5,.060,.034,mat('pet2',(.98,.62,.70),.6),mat('yol2',(.98,.80,.25),.6),.035); STEM=hidden(cyl('stem',0,0,0,.005,.17,GR[0],b=0,seg=6))
SHELL=hidden(mesh('shell',[(0,0,.012)]+[((.085+.006*(i%2))*math.cos(a),(.085+.006*(i%2))*math.sin(a),.004) for i,a in enumerate(np.linspace(-1.05,1.05,19))]+[((.05+.003*(i%2))*math.cos(a),(.05+.003*(i%2))*math.sin(a),.034+.006*(i%2)) for i,a in enumerate(np.linspace(-1.0,1.0,19))],[(0,20+i,21+i) for i in range(18)]+[(20+i,1+i,2+i,21+i) for i in range(18)],[mat('shell',(.98,.80,.74),.4)],sharp=80))
_s=[]; 
for i in range(10): a=TAU*i/10; r_=.085 if i%2==0 else .036; _s.append((r_*math.cos(a),r_*math.sin(a)))
STAR=hidden(slab('star',_s,0,.024,mat('star',(.95,.45,.22),.7),b=.011)); PEB=hidden(ball('peb',0,0,.0,.035,mat('peb',(.72,.70,.68),.6),.6,seg=12))
CM=mat('crab',(.90,.22,.08),.35,coat=.3); CRAB=hidden(ball('crab',0,0,0,.085,CM,.6)); CRAB.data.transform(Matrix.Diagonal((1.15,.85,1,1))); EYE=hidden(ball('eye',0,0,0,.017,mat('eye',(.03,.03,.04),.1),seg=10)); CLAW=hidden(ball('claw',0,0,0,.034,CM,.7,seg=12)); LEG=hidden(tube('leg',[(0,0,.02),(.05,0,.035),(.085,0,-.018)],.008,CM,seg=6))
def leafm(name,c):
    v=[];f=[]; n=9
    for i,u in enumerate(np.linspace(0,1,n)): w=.046*math.sin(math.pi*u)**.75*(1+.10*(i%2)); v+=[(-.08+.16*u,-w,.022*(w/.046)**2+.012*math.sin(3*u)),(-.08+.16*u,0,.012*math.sin(3*u)),(-.08+.16*u,w,.022*(w/.046)**2+.012*math.sin(3*u))]
    for i in range(n-1): f+=[(i*3,i*3+3,i*3+4,i*3+1),(i*3+1,i*3+4,i*3+5,i*3+2)]
    v+=[(-.08,-.003,0),(-.125,-.003,.012),(-.125,.003,.012),(-.08,.003,0)]; f.append((n*3,n*3+1,n*3+2,n*3+3)); return hidden(mesh(name,v,f,[mat(name,c,.6)],sharp=80))
LEAFO=[leafm('lo%d'%i,c) for i,c in enumerate([(.92,.42,.06),(.96,.64,.12),(.72,.20,.06),(.86,.52,.16)])]
POT=hidden(lathe('pot',[(0,0),(.20,0),(.26,.40),(.235,.40),(.225,.35),(0,.35)],seg=48,m=mat('pot',(.90,.86,.78),.5),bevel=.01))
_v=[];_f=[]
for i,u in enumerate(np.linspace(0,1,12)): w=.085*math.sin(math.pi*u**.8)**.8; x=.50*u; z=.30*math.sin(1.9*u); _v+=[(x,-w,z+.03*(w/.085)),(x,0,z),(x,w,z+.03*(w/.085))]
for i in range(11): _f+=[(i*3,i*3+3,i*3+4,i*3+1),(i*3+1,i*3+4,i*3+5,i*3+2)]
PLL=hidden(mesh('pll',_v,_f,[mat('pll',(.10,.34,.17),.4,coat=.2)],sharp=80))
SLIP=empty('x'); 
def slipper():
    a=slab('s1',[(x*.95,y*.95) for x,y in soleshape(1,.004)],0,.045,mat('sls',(.86,.82,.74),.8),b=.012); v=[];f=[]; nx,nt=20,17
    for x in np.linspace(.02,.505,nx):
        w,c=half(x,1); h=.17*math.sqrt(max(0,1-((x-.10)/.42)**2)) if x>.10 else .17-.3*(.10-x)
        for j in range(nt): an=math.pi*j/(nt-1); v.append((x*.95,(c+w*math.cos(an))*.95,.03+max(.01,h)*math.sin(an)))
    for i in range(nx-1):
        for j in range(nt-1): p=i*nt+j; f.append((p,p+nt,p+nt+1,p+1))
    b=mesh('s2',v,f,[mat('slg',(.42,.47,.56),.95,sheen=.4)],sharp=80); so=b.modifiers.new('s','SOLIDIFY'); so.thickness=.02; bpy.context.view_layer.objects.active=b; bpy.ops.object.select_all(action='DESELECT'); b.select_set(True); bpy.ops.object.modifier_apply(modifier='s'); a.select_set(True); bpy.context.view_layer.objects.active=a
    for md in list(a.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    bpy.ops.object.join(); return hidden(a)
SLIP=slipper()
def walk_t(k): return float(np.interp(k*TL,walk._p,walk._g))
CR0=walk_t(3)-.6; T0=walk_t(0)-.10
KIND=[snow,rain,meadow,beach,street,autumn,home]
for k in range(K0,K1): KIND[k%7](k)
# ------------------------------------------------------------ light and camera
sl=bpy.data.lights.new('s','SUN'); so=link(bpy.data.objects.new('s',sl)); so.rotation_mode='QUATERNION'; so.rotation_quaternion=V((-.42,-.38,-.78)).normalized().to_track_quat('-Z','Y'); sl.angle=.10
LC=[((1.,.96,.92),2.6,(.62,.76,1.),.62),((.72,.84,1.),1.5,(.50,.66,1.),.70),((1.,.95,.80),3.0,(.60,.78,1.),.55),((1.,.92,.74),3.3,(.62,.80,1.),.55),((1.,.90,.78),2.8,(.62,.70,1.),.62),((1.,.80,.52),3.1,(.85,.72,.66),.55),((1.,.84,.62),2.7,(.95,.76,.60),.55)]
cam=camera(60); AZ,EL,D=[float(x) for x in os.environ.get('CAMV','-50,32,5.7').split(',')]; cam.data.shift_y=float(os.environ.get('SHY','-.05'))
def update(t):
    t=t%DUR+T0
    for sh,sd in((A,0),(B,1)): x,y,z,th,fl=walk.foot(sd,t); w=0.; sh.pose(x,y,z+(HZ(x)),th,0,fl)
    for f in UP: f(t)
    P=walk.body(t); u=P/TL-.5; k=math.floor(u); f_=smooth(u-k,.25,.75); a,b=LC[k%7],LC[(k+1)%7]; mix=lambda p,q_: tuple(x+(y-x)*f_ for x,y in zip(p,q_)); sl.color=mix(a[0],b[0]); sl.energy=a[1]+(b[1]-a[1])*f_; W.inputs[0].default_value=(*mix(a[2],b[2]),1); W.inputs[1].default_value=a[3]+(b[3]-a[3])*f_
    az,el=math.radians(AZ),math.radians(EL); tg=V((P-.28,-.02,.20)); aim(cam,tg+V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)))*D,tg)
def HZ(x):
    d=abs((x-walk.HX+LP/2)%LP-LP/2); k=math.floor(x/TL)%7; return .046*(1-float(smooth(d,.55,1.0))) if d<1.0 else 0.
if __name__=='__main__': run(update,'/tmp/toy/sw')
