"""Good evening: a cat presses one switch, climbs the house ledge by ledge, and every window it passes wakes up. python evening.py still t1,t2 pct spp | anim a b spp"""
from kit import *
T0=.45; CP,RP,NC,NR_=2.1,1.78,3,5; Z0=1.75; WW,WH_=1.62,1.30; X=lambda c:(c-1)*CP; ZF=lambda r:Z0+r*RP; HT=ZF(NR_)-.10
conc=mat('conc',(.66,.655,.63),.8); conc2=mat('conc2',(.50,.51,.505),.8); frame=mat('frame',(.045,.055,.065),.5); wood=mat('wood',(.40,.25,.145),.55); cloth_=mat('cloth',(.13,.24,.31),.9); sagem=mat('sage',(.33,.42,.31),.85); cream=mat('cream',(.82,.77,.67),.7); pave=mat('pave',(.33,.36,.375),.85); steamM=mat('steam',(1,1,1),1.,emit=.25,ecol=(1.,.9,.8)); steamM.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.35
RW=[mat('rw%d'%i,c,.85) for i,c in enumerate([(.63,.56,.45),(.40,.50,.47),(.62,.44,.33),(.36,.45,.53),(.55,.53,.48)])]
ANI=[]; ROOM={}
# ---------------- the house: piers, bands, ledges, rooms
W_=NC*CP+.3
for r in range(NR_):
    z=ZF(r); box('band',0,.95,z-.30,W_,1.95,.28,conc,.02); box('ledge',0,-.30,z-.11,W_+.10,.62,.10,white,.025)
    box('head',0,.10,z+WH_,W_,.24,RP-.30-WH_+.02,conc,.0)
    for c in range(NC+1): box('pier',(c-1.5)*CP,.085,z-.02,CP-WW+(.012 if 0<c<NC else .012),.25,RP,conc,.0)
    for c in range(NC):
        x=X(c); m=RW[(c*2+r*3)%5]; box('back',x,1.80,z-.02,CP,.06,RP,m,0); [box('side',x+q*(CP/2-.02),.95,z-.02,.05,1.75,RP,m,0) for q in(-1,1)]
        box('floor',x,.95,z-.02,CP,1.75,.03,wood,0); box('fr',x,.02,z+WH_-.03,WW,.05,.045,frame,0); [box('fr',x+q*(WW/2-.02),.02,z,.04,.05,WH_,frame,0) for q in(-1,1)]
        l=bpy.data.lights.new('rl','AREA'); l.shape='RECTANGLE'; l.size=1.1; l.size_y=.7; l.color=(1.,.66,.36); lo=link(bpy.data.objects.new('rl',l)); lo.location=(x,.85,z+WH_+.10)
        b=ball('bulb',x+.0,1.0,z+WH_-.12,.075,bulbM); tube('cord',[(x,1.0,z+WH_-.06),(x,1.0,z+WH_+.3)],.01,frame,6)
        ROOM[(c,r)]=dict(l=l,b=b,x=x,z=z,col=(1.,.66,.36),e=62.)
box('band',0,.95,ZF(4)+WH_+.17,W_,1.95,.22,conc,.0); box('roof',0,.75,HT,W_+.25,2.35,.16,white,.03); box('para',0,-.34,HT+.16,W_+.25,.10,.24,conc,.02); [box('para',q*(W_/2+.07),.75,HT+.16,.10,2.3,.24,conc,.02) for q in(-1,1)]
box('ground',-1.55,.95,0,W_-3.1+.0,1.9,Z0-.3,conc2,.02); box('ground2',1.6,1.05,0,W_-3.2,1.7,Z0-.3,conc2,.02)
for i,(x,w) in enumerate(((-2.55,1.0),(1.75,1.35))): o=box('gw',x,-.02,.34,w,.05,.82,winM,.01); o['on']=i
box('door',-.05,-.03,0,.86,.06,1.16,frame,.02); o=box('dg',-.05,-.07,.12,.62,.03,.92,winM,.01); o['on']=2; box('canopy',-.05,-.28,1.24,1.25,.6,.06,RED,.015)
# ---------------- the glass lift
LX=W_/2+.84; [tube('post',[(LX+a,y,0),(LX+a,y,HT+.55)],.035,frame,8) for a in(-.74,.74) for y in(-.42,.65)]; [box('lb',LX,y,z,1.54,.05,.05,frame,0) for z in [ZF(r)-.05 for r in range(NR_)]+[HT+.5] for y in(.65,)]
box('ltop',LX,.18,HT+.55,1.66,1.2,.16,conc,.03); LIFT=empty('lift'); box('lf',0,0,-.04,1.36,.98,.05,frame,.01,par=LIFT); box('lr',0,0,1.30,1.36,.98,.06,RED,.02,par=LIFT); box('lbk',0,.46,0,1.36,.03,1.30,cream,0,par=LIFT); LIFT.location=(LX,.17,0); lb=ball('lbulb',0,.15,1.20,.07,bulbM,par=LIFT); ll=bpy.data.lights.new('ll','POINT'); ll.color=(1.,.72,.42); ll.shadow_soft_size=.1; q=link(bpy.data.objects.new('ll',ll)); q.parent=LIFT; q.location=(0,-.1,.95); CAB=tube('cable',[(0,.2,1.33),(0,.2,12)],.012,frame,6); CAB.parent=LIFT
# ---------------- little lives
def peg(x,y,z,m,h=.62,par=None):
    e=empty('peg',par); lathe('pb',[(0,0),(.125*h/.62,0),(.14*h/.62,.06),(.10*h/.62,.43*h/.62),(0,.45*h/.62)],seg=36,m=m).parent=e; ball('ph',0,0,.545*h/.62,.105*h/.62,cream,1,14,e); e.location=(x,y,z); e['h']=(x,y,z); return e
def hop(e,t,on,f,a,ph=0): x,y,z=e['h']; e.location=(x,y,z+a*abs(math.sin(math.pi*f*t+ph))*on)
def life(c,r):
    def deco(f): R_=ROOM[(c,r)]; g=f(R_['x'],R_['z']+.01); ANI.append((c,r,g)); return f
    return deco
P_=lambda o,e:(setattr(o,'parent',e),o)[1]
@life(0,0)
def _(x,z):        # reading, a page now and then
    box('ch',x-.30,.95,z,.42,.42,.24,cloth_,.05); box('chb',x-.30,1.15,z,.42,.10,.62,cloth_,.05); p=peg(x-.30,.92,z+.20,RED); bk=empty('bk'); bk.location=(x-.16,.62,z+.50); L=[box('pg',q*.09,0,0,.18,.015,.22,white,0,par=bk) for q in(-1,1)]; pg=empty('pgr',bk); box('pg',.09,0,0,.18,.012,.22,cream,0,par=pg); box('sh',x+.52,1.55,z,.42,.24,.95,wood,.02); [box('bo',x+.38+.07*i,1.42,z+.2+.33*(i%2),.05,.1,.22,[RED,cloth_,cream,sagem][i%4],0) for i in range(5)]
    def g(t,on): q=(t*.55)%1; pg.rotation_euler[2]=math.pi*smooth(q,.55,.95)*on; bk.rotation_euler=(-.45,0,-.3)
    return g
@life(1,0)
def _(x,z):        # a ceiling fan and a plant that leans in its wind
    f=empty('fan'); f.location=(x,.8,z+1.06); [P_(box('bl',.33*math.cos(a),.33*math.sin(a),0,.52,.13,.02,wood,.01,a),f) for a in(0,TAU/3,2*TAU/3)]; ball('fh',0,0,0,.09,frame,.6,par=f); pl=empty('pl'); pl.location=(x+.42,.8,z+.24); cyl('pt',x+.42,.8,z,.15,.26,RED,.02,r2=.18); lv=[P_(tube('lf',[(0,0,0),(.10*math.cos(a),.10*math.sin(a),.25),(.30*math.cos(a),.30*math.sin(a),.42)],.035,sagem,8,rad=[.5,1.3,.2]),pl) for a in np.linspace(0,TAU,8)[:-1]]; p=peg(x-.40,.85,z,cream)
    def g(t,on): f.rotation_euler[2]=TAU*1.5*t*on; pl.rotation_euler=(.12*math.sin(5*t)*on,.14*math.sin(4*t+1)*on,0); hop(p,t,on,1,.03)
    return g
@life(2,0)
def _(x,z):        # soup
    box('hob',x+.12,.9,z,1.0,.5,.42,cream,.02); cyl('pot',x+.20,.8,z+.43,.17,.18,frame,.015); lid=cyl('lid',x+.20,.8,z+.61,.18,.03,RED,.01); p=peg(x-.42,.75,z,cloth_); S_=[ball('st',0,0,0,.07,steamM,1,10) for _ in range(5)]
    def g(t,on):
        lid.location.z=z+.615+.035*abs(math.sin(14*t))*on; lid.rotation_euler[1]=.12*math.sin(11*t)*on; hop(p,t,on,1.5,.05)
        for i,o in enumerate(S_): u=(t*.7+i/5)%1; o.location=(x+.20+.08*math.sin(6*u+i),.78,z+.68+.5*u); s=(.4+1.1*u)*(1-u**3)*on; o.scale=(max(s,.001),)*3; o.hide_render=on<.05
    return g
@life(2,1)
def _(x,z):        # a record and two dancers
    box('cb',x+.45,1.1,z,.5,.4,.36,wood,.02); d=cyl('rec',x+.45,1.02,z+.37,.17,.02,frame,.0); dt=box('lab',0,.0,.02,.12,.05,.005,RED,0,par=d); a=peg(x-.40,.8,z,RED); b=peg(x-.02,.75,z,cloth_)
    def g(t,on):
        d.rotation_euler[2]=-TAU*.8*t*on
        for i,e in enumerate((a,b)): w=TAU*.45*t; e.location=(x-.2+.24*math.cos(w+i*math.pi)*on+(1-on)*(.2*(-1)**(i+1)),.75+.16*math.sin(w+i*math.pi)*on,z+.07*abs(math.sin(math.pi*1.8*t))*on); e.rotation_euler[1]=.14*math.sin(math.pi*1.8*t+i)*on
    return g
@life(1,1)
def _(x,z):        # an aquarium with one fish that is far too big
    box('tb',x,.95,z,1.2,.5,.30,wood,.02); aq=mat('aq',(.10,.42,.48),.2,emit=0.); n=aq.node_tree.nodes['Principled BSDF']; n.inputs['Emission Color'].default_value=(.10,.55,.62,1); box('aqb',x,1.12,z+.30,1.1,.03,.58,aq,0); [box('aqf',x,y,zz,1.14,.03,.03,frame,0) for y in(.72,1.14) for zz in(z+.30,z+.87)]; F=[]
    for i in range(4):
        e=empty('fish'); s=.8 if i else 1.; m=cream if i else RED
        if i: P_(ball('fb',0,0,0,.055*s,m,.75,12),e).scale=(1.5,.6,1); P_(mesh('ft',[(-.07*s,0,0),(-.14*s,0,.05*s),(-.14*s,0,-.05*s)],[(0,1,2)],[m],smooth=False),e)
        else:
            P_(ball('fb',0,0,0,.215,m,.86,20),e).scale=(1.42,.42,1); tl=empty('ftl',e); tl.location=(-.27,0,0); P_(mesh('ft',[(.03,0,.03),(.03,0,-.03),(-.17,0,-.17),(-.11,0,0),(-.17,0,.17)],[(0,3,4),(0,1,3),(1,2,3)],[m],smooth=False),tl); P_(mesh('fn',[(.08,0,.16),(-.14,0,.15),(-.10,0,.24)],[(0,1,2)],[m],smooth=False),e); P_(ball('few',.19,-.075,.05,.045,white,1,12),e); P_(ball('fep',.205,-.112,.05,.024,frame,1,10),e)
        F.append(e)
    def g(t,on):
        n.inputs['Emission Strength'].default_value=1.1*on
        for i,e in enumerate(F):
            if i==0:
                k=smooth(t,PF-.2,PF+.12)*(1-smooth(t,PF+.75,PF+1.3)); w=TAU*t*3/16; xx=.13*math.sin(w)*(1-k)+.20*k; e.location=(x+xx,.93,z+.585+.012*math.sin(4*t)); a=0 if k>.5 or math.cos(w)>0 else math.pi; e.rotation_euler=(0,-.10*k*math.sin(TAU*3*(t-PF)),a); tl.rotation_euler[2]=.5*math.sin(TAU*1.6*t); continue
            w=TAU*(t*(1/16*(4+i)))+i*1.7; e.location=(x+(.40)*math.sin(w),1.05,z+(.36+.19*(i-1)*.75+.02)+.02*math.sin(3*t+i)); e.rotation_euler[2]=0 if math.cos(w)>0 else math.pi
    return g
@life(0,1)
def _(x,z):        # washing on the line
    tube('ln',[(x-.8,.55,z+1.02),(x,.55,z+.97),(x+.8,.55,z+1.02)],.01,frame,6); L=[]
    for i,(m,w,h) in enumerate(((RED,.30,.42),(cream,.34,.52),(cloth_,.30,.36))): e=empty('wash'); e.location=(x-.62+.40*i,.55,z+.98); box('w',0,0,-h,w,.02,h,m,.005,par=e); L.append(e)
    p=peg(x+.52,.95,z,sagem)
    def g(t,on): [setattr(e,'rotation_euler',(.38*math.sin(3.3*t+.8*i)*on,0,.05*math.sin(2*t+i))) for i,e in enumerate(L)]; hop(p,t,on,1.2,.05)
    return g
SHP=[]
@life(0,2)
def _(x,z):        # three sheep in front of the television
    box('tvs',x+.55,1.2,z,.34,.5,.30,wood,.02); sc=mat('tv',(.1,.2,.3),.3); n=sc.node_tree.nodes['Principled BSDF']; n.inputs['Emission Color'].default_value=(.35,.70,1.,1); tv=box('tv',x+.52,1.05,z+.32,.62,.05,.42,frame,.02,rot=-.5); box('tvp',0,-.03,.03,.56,.012,.36,sc,0,par=tv); L=[]
    for i in range(3):
        e=empty('sh'); ball('a',0,0,.20,.14,wool,.85,par=e); ball('a',-.08,0,.21,.12,wool,.85,par=e); ball('h',.17,0,.31,.065,frame,1.1,par=e); [cyl('lg',a,b,0,.018,.12,frame,0,10,e) for a in(-.08,.07) for b in(-.05,.05)]; e.location=(x-.50+.27*i,.65+.18*(i%2),z); e.rotation_euler[2]=.35; L.append(e)
    def g(t,on):
        n.inputs['Emission Strength'].default_value=(2.2+.5*math.sin(5*t)+.35*math.sin(8.3*t))*on
        for i,e in enumerate(L): e.location.z=z+.05*max(0,math.sin(TAU*.5*t+i*2.1))**3*on; e.rotation_euler[1]=-.05*math.sin(2*t+i)*on
    return g
@life(1,2)
def _(x,z):        # a tall clock and a rocking chair
    box('ck',x+.48,1.4,z,.32,.26,1.15,wood,.02); cyl('cf',x+.48,1.25,z+.95,.12,.02,cream,0).rotation_euler[0]=math.pi/2; pn=empty('pn'); pn.location=(x+.48,1.22,z+.75); tube('r',[(0,0,0),(0,0,-.42)],.012,RED,6).parent=pn; ball('bb',0,0,-.44,.065,RED,1,12,pn); rk=empty('rk'); rk.location=(x-.28,.85,z+.02); [P_(tube('rr',[(.36*math.sin(a),q,.36-.36*math.cos(a)) for a in np.linspace(-.8,.8,12)],.02,wood,8),rk) for q in(-.16,.16)]; box('rs',0,0,.14,.38,.36,.05,cloth_,.02,par=rk); box('rb',-.17,0,.14,.05,.36,.52,cloth_,.02,par=rk); p=peg(0,0,.19,cream,par=rk)
    def g(t,on): pn.rotation_euler[1]=.35*math.sin(TAU*.75*t)*on; rk.rotation_euler[1]=.16*math.sin(TAU*.5*t)*on
    return g
@life(2,2)
def _(x,z):        # juggling
    p=peg(x,.8,z,cloth_); B=[ball('jb',0,0,0,.062,RED,1,14) for _ in range(3)]; box('stl',x+.55,1.3,z,.3,.3,.3,wood,.02)
    def g(t,on):
        for i,o in enumerate(B): u=(t*.9+i/3)%1; s=1 if u<.5 else -1; v=(u*2)%1; o.location=(x+s*(-.26+.52*v)*on+(1-on)*(.12*(i-1)),.62,z+(.40+.62*4*v*(1-v)*.95)*on+(1-on)*.07)
        hop(p,t,on,1.8,.03)
    return g
@life(2,3)
def _(x,z):        # a washing machine that wants to leave
    e=empty('wm'); box('wb',0,0,0,.62,.55,.72,white,.04,par=e); r=cyl('wr',0,-.27,.36,.21,.04,frame,.01,par=e); r.rotation_euler[0]=math.pi/2; d=empty('dr',e); d.location=(0,-.33,.36); [P_(ball('cl',.10*math.cos(a),0,.10*math.sin(a),.07,m,.8,10),d) for a,m in((0,RED),(2.1,cream),(4.2,cloth_))]; p=peg(x-.52,.8,z,sagem)
    def g(t,on): e.location=(x+.22+.025*math.sin(31*t)*on,.95,z+.02*abs(math.sin(27*t))*on); e.rotation_euler[1]=.02*math.sin(23*t)*on; d.rotation_euler[1]=TAU*1.1*t*on; hop(p,t,on,2,.05)
    return g
@life(1,3)
def _(x,z):        # a cot under a mobile
    m_=empty('mob'); m_.location=(x,.8,z+1.02); [(tube('ar',[(0,0,0),(.32*math.cos(a),.32*math.sin(a),0),(.32*math.cos(a),.32*math.sin(a),-.18)],.008,frame,6).__setattr__('parent',m_),ball('mb',.32*math.cos(a),.32*math.sin(a),-.24,.065,[RED,cream,cloth_,cream][i],1,12,m_)) for i,a in enumerate(np.linspace(0,TAU,5)[:-1])]; c=empty('cot'); box('cb',0,0,.12,.80,.42,.07,white,.02,par=c); [box('cs',a,b,.12,.03,.03,.34,white,0,par=c) for a in np.linspace(-.38,.38,7) for b in(-.20,.20)]; [box('ct',0,b,.45,.82,.04,.035,white,.01,par=c) for b in(-.20,.20)]; ball('hd',-.24,0,.27,.09,cream,1,14,c); bl=box('bl',.10,0,.19,.46,.34,.10,cloth_,.04,par=c); c.location=(x,.8,z)
    def g(t,on): m_.rotation_euler[2]=TAU*.25*t*on; c.rotation_euler[1]=.07*math.sin(TAU*.5*t)*on; bl.scale=(1,1,1+.18*math.sin(TAU*.4*t)*on)
    return g
@life(0,3)
def _(x,z):        # a sheep on a trampoline
    cyl('tr',x,.8,z+.14,.42,.03,frame,.01); [cyl('tl',x+.36*math.cos(a),.8+.36*math.sin(a),z,.02,.15,frame,0,10) for a in np.linspace(0,TAU,6)[:-1]]
    e=empty('shb'); bd=empty('shbd',e); bd.location=(0,0,.20); ball('a',.02,0,0,.14,wool,.88,par=bd); ball('a',-.09,0,.01,.12,wool,.88,par=bd); ball('h',.18,0,.10,.066,frame,1.1,par=bd); [ball('er',.155,q*.075,.125,.026,frame,.6,10,bd) for q in(-1,1)]; [ball('ew',.232,q*.030,.115,.015,white,1,8,bd) for q in(-1,1)]; ball('ta',-.215,0,.02,.040,wool,1,10,bd); lg=[]
    for a in(-.08,.07):
        for b in(-.05,.05): q=empty('lg',bd); q.location=(a,b,-.07); cyl('lgc',0,0,-.13,.019,.13,frame,0,10,q); lg.append((q,a,b))
    def g(t,on):
        u=((t-PT)*1.35+.10)%1; up=4*u*(1-u); n_=math.floor((t-PT)*1.35+.10); sq=max(0,1-6*min(u,1-u))*on; e.location=(x,.8,z+.17+.35*up*on); e.scale=(1.42*(1+.10*sq),1.42*(1+.10*sq),1.42*(1-.22*sq))
        w=smooth(u); e.rotation_euler=(0,0,-.55+(TAU/8*math.sin(TAU*(t*3/16)))*on); bd.rotation_euler=(0,(.30 if n_%2 else -.30)*math.sin(math.pi*u)*on,0)
        for q,a,b in lg: f=up*on; q.rotation_euler=((1 if b>0 else -1)*.75*f,(-1 if a>0 else 1)*.95*f,0)
    return g
@life(0,4)
def _(x,z):        # a small party
    b=ball('disco',x,.85,z+.98,.15,mat('mir',(.8,.8,.82),.12,1.),1,16); b.data.shade_flat(); L=[peg(x+(-.52,-.24,.40)[i],.75+.14*(i%2),z,m) for i,m in enumerate((cloth_,RED,cream))]
    def g(t,on): b.rotation_euler[2]=TAU*.4*t; [hop(e,t,on,1.9,.09,i*1.05) for i,e in enumerate(L)]; [setattr(e,'rotation_euler',(0,.16*math.sin(TAU*.95*t+i*2)*on,0)) for i,e in enumerate(L)]
    return g
@life(1,4)
def _(x,z):        # a telescope looking for the moon
    [tube('tp',[(x+.05,.6,z+.52),(x+.05+.22*math.cos(a),.6+.22*math.sin(a),z)],.016,frame,6) for a in(0,2.1,4.2)]; tl=empty('tl'); tl.location=(x+.05,.6,z+.54); o=lathe('tb',[(0,-.30),(.045,-.30),(.045,.05),(.075,.06),(.075,.40),(0,.40)],seg=32,m=white); o.parent=tl; lathe('tc',[(.077,.33),(.082,.33),(.082,.40),(.077,.40)],seg=32,m=RED).parent=tl; p=peg(x-.32,.7,z,sagem)
    def g(t,on): tl.rotation_euler=(.35,.85-.35*math.sin(TAU*.12*t)*on,0); hop(p,t,on,.7,.02)
    return g
@life(2,4)
def _(x,z):        # already in bed
    box('bd',x,.95,z+.10,1.25,.62,.12,wood,.02); box('mt',x,.95,z+.22,1.2,.58,.12,white,.05); box('pw',x-.44,.95,z+.33,.26,.42,.09,cream,.04); ball('hd',x-.42,.90,z+.46,.105,cream,1,14); bl=box('bk',x+.18,.95,z+.32,.80,.60,.20,RED,.08); ZZ=[]
    def g(t,on): bl.scale=(1,1,1+.30*math.sin(TAU*.33*t))
    return g
# ---------------- roof, street, the switch
cyl('tank',-2.1,.9,HT+.62,.55,.85,conc2,.03); lathe('tk',[(0,0),(.60,0),(0,.36)],seg=48,m=frame).location=(-2.1,.9,HT+1.47); [tube('tl',[(-2.1+.4*math.cos(a),.9+.4*math.sin(a),HT+.1),(-2.1+.4*math.cos(a),.9+.4*math.sin(a),HT+.65)],.035,frame,8) for a in(.8,2.4,3.9,5.5)]
STR=[]; sp=[(-1.4+4.0*u,-.25,HT+1.25-.42*math.sin(math.pi*((u*2)%1))) for u in np.linspace(0,1,41)]; tube('sl',sp,.009,frame,6); [tube('spole',[(x,-.25,HT+.1),(x,-.25,HT+1.27)],.025,frame,8) for x in(-1.4,.6,2.6)]
for i in range(1,40,3): STR.append(ball('sb',sp[i][0],-.25,sp[i][2]-.06,.055,bulbM,1.1,12))
for i in range(4): e=ball('rt',.2+.62*i,1.1,HT+.5,.30,leaf[i%3],1.1); cyl('rp',.2+.62*i,1.1,HT+.12,.16,.22,RED if i==2 else cream,.02)
mesh('street',[(-40,-30,-.06),(40,-30,-.06),(40,60,-.06),(-40,60,-.06)],[(0,1,2,3)],[mat('tar',(.115,.145,.165),.6)],smooth=False); box('pav',.35,-1.0,-.06,12.5,5.6,.06,pave,.02)
SY,SXx=-2.15,-.2; seat=rbox('seat',3.0,1.36,.10,.68,white,.045,32,z0=-.02); seat.location=(SXx,SY,0)
trM=mat('track',(.30,.32,.33),.5); q=N(trM); gq=q.n('ShaderNodeSeparateColor',{0:q.n('ShaderNodeObjectInfo').outputs['Color']}).outputs[0]; q.l(q.n('ShaderNodeMix',{0:gq,6:(.30,.33,.345,1),7:(.78,.115,.030,1)},data_type='RGBA').outputs[2],q.b.inputs['Base Color'])
TR=rbox('tray',2.66,1.02,.03,.51,trM,0,32,z0=.075); TR.location=(SXx,SY,0); KN=lathe('knob',[(0,0),(.40,0),(.43,.03),(.43,.20),(.40,.25),(.34,.265),(0,.25)],seg=120,m=white,bevel=.01,sharp=50)
SLM=[]
for x,y in((-3.75,-1.25),(5.5,-1.4)):
    tube('slp',[(x,y,0),(x,y,2.5)],.045,frame,12); o=ball('slb',x,y,2.62,.17,lampM); l=bpy.data.lights.new('sl','POINT'); l.color=(1,.62,.30); l.shadow_soft_size=.15; p=link(bpy.data.objects.new('sl',l)); p.location=(x,y-.05,2.35); SLM.append((o,l))
for x,y,s in((-4.7,.2,1.),(-5.3,-1.4,.8),(5.6,.4,1.05)): cyl('tt',x,y,0,.07*s,.8*s,trunk,0,14); ball('tc',x,y,1.55*s,.85*s,leaf[int(x)%3],1.15)
BK=empty('bike'); [P_(tube('bw',[(q+.24*math.cos(a),0,.25+.24*math.sin(a)) for a in np.linspace(0,TAU,40)[:-1]],.018,frame,8,cyc=True),BK) for q in(-.33,.33)]; P_(tube('bf',[(-.33,0,.25),(-.12,0,.55),(.24,0,.56),(.0,0,.25),(-.33,0,.25)],.02,RED,8),BK); P_(tube('bh',[(.33,0,.25),(.22,0,.66),(.30,0,.70)],.018,frame,8),BK); P_(tube('bs',[(0,0,.25),(-.14,0,.62)],.018,frame,8),BK); BK.location=(2.0,-.45,0); BK.rotation_euler=(-.18,0,0)
# ---------------- the cat
catM=mat('cat',(.86,.30,.07),.85,emit=.10,ecol=(1.,.34,.08)); catW=mat('catw',(.88,.82,.72),.9,emit=.10,ecol=(1.,.9,.8)); CAT=empty('cat'); BD=empty('bd',CAT); BD.location=(0,0,.30); PARTS=[]
def part(o,par): o.parent=par; o.hide_render=True; PARTS.append(o); return o
part(tube('sp',[(-.27,0,-.005),(-.20,0,.030),(-.10,0,.052),(.0,0,.045),(.10,0,.022),(.19,0,.028),(.26,0,.075),(.31,0,.13)],1.,catM,18,rad=[.075,.108,.108,.100,.102,.104,.082,.068]),BD)
part(ball('hip',-.19,0,.005,.112,catM,1.08,16),BD); part(ball('che',.17,0,-.005,.098,catM,1.12,16),BD)
HDc=empty('hd',BD); HDc.location=(.345,0,.165); part(ball('ch',0,0,0,.112,catM,.90,16),HDc); part(ball('cm0',.07,0,-.035,.058,catM,.8,12),HDc); ball('cm',.092,0,-.040,.047,catW,.8,12,HDc); ball('cn',.136,0,-.020,.013,frame,1,8,HDc); [ball('ce',.093,s_*.048,.022,.017,frame,1.15,10,HDc) for s_ in(-1,1)]
for s_ in(-1,1): part(mesh('ear',[(.035,s_*.030,.07),(-.05,s_*.040,.075),(-.01,s_*.105,.045),(-.012,s_*.083,.190)],[(0,1,2),(0,3,1),(1,3,2),(2,3,0)],[catM],smooth=False),HDc)
LEG=[]
for i,(x,y) in enumerate(((.18,.055),(.18,-.055),(-.20,.06),(-.20,-.06))):
    e=empty('lg',BD); e.location=(x,y,-.02); f_=i<2; part(tube('lu',[(0,0,.03),(-.004,0,-.05),(0,0,-.135)],1.,catM,12,rad=[.055,.050,.034] if f_ else [.080,.066,.036]),e); k_=empty('kn',e); k_.location=(0,0,-.135); part(tube('ll',[(0,0,.01),(0,0,-.07),(.004,0,-.125)],1.,catM,12,rad=[.034,.028,.028]),k_); ball('pw',.016,0,-.127,.036,catW,.72,12,k_).scale=(1.25,1,1); LEG.append((e,k_))
TL=[]; pr=BD
for i in range(18):
    e=empty('tl',pr); e.location=(-.30,0,.02) if i==0 else (-.028,0,0); o=ball('tb',-.014,0,0,.033-.0005*i,catM if i<15 else catW,1,10); 
    if i<15: part(o,e)
    else: o.parent=e
    TL.append(e); pr=e
SK=mesh('skin',[(0,0,0),(.01,0,0),(0,.01,0)],[(0,1,2)],[catM]); SK.parent=CAT; ng=bpy.data.node_groups.new('cat','GeometryNodeTree'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry'); go_=ng.nodes.new('NodeGroupOutput'); jn=ng.nodes.new('GeometryNodeJoinGeometry')
for o in PARTS: q=ng.nodes.new('GeometryNodeObjectInfo'); q.transform_space='RELATIVE'; q.inputs['Object'].default_value=o; ng.links.new(q.outputs['Geometry'],jn.inputs[0])
ng.links.new(jn.outputs[0],go_.inputs[0]); SK.modifiers.new('g','NODES').node_group=ng; md=SK.modifiers.new('r','REMESH'); md.mode='VOXEL'; md.voxel_size=.010; md.use_smooth_shade=True; md=SK.modifiers.new('s','SMOOTH'); md.factor=.5; md.iterations=9
CAT.scale=(1.35,)*3
# path: (time, x, y, z, how) ; walks along each ledge, leaps to the next
XL,XR=-2.62,2.62; LY=-.34; step=1.86; t1=1.18; KP=[(-.60,LX-.1,.0,0,'w'),(-.12,1.75,-1.75,0,'w'),(.12,1.35,-2.05,0,'w'),(T0,.62,SY,.36,'j'),(.62,.60,SY,.36,'s'),(t1,XL,LY,ZF(0),'j')]; PASS={}; ta=t1; WK=1.36
for r in range(NR_):
    d=1 if r%2==0 else -1; sp_=(XR-XL)/WK; stop={1:X(1)+1.28,3:X(0)+1.28}.get(r); wait={1:.72,3:.68}.get(r,0)
    f_=lambda x:ta+abs(x-(-d*XR))/sp_+(wait if stop is not None and x<stop else 0)
    if stop is not None: ts=ta+abs(stop+d*XR)/sp_; KP+=[(ts,stop,LY,ZF(r),'w'),(ts+wait,stop,LY,ZF(r),'p')]
    tb=f_(d*XR); KP.append((tb,d*XR,LY,ZF(r),'w'))
    for c in range(NC): PASS[(c,r)]=f_(X(c))
    if r==1: PF=ts; PASS[(1,1)]=ts+.05
    if r==3: PT=ts; PASS[(0,3)]=ts+.05
    if r<NR_-1: KP.append((tb+.38,d*XR,LY,ZF(r+1),'j')); ta=tb+.38
TE=KP[-1][0]; TI=11.75; TD0,TD1=12.35,15.0; KP+=[(TI-.45,XR,LY,ZF(4),'s'),(TI,LX-.05,-.02,ZF(4),'w'),(TD0,LX-.05,-.02,ZF(4),'S'),(TD1,LX-.05,-.02,0.02,'l'),(16-.62,LX-.05,-.02,0,'S'),(16-.12,1.75,-1.75,0,'w'),(16.12,1.35,-2.05,0,'w')]
print('PASS',PF,PT,TE,flush=True)
def cat(t):
    for a,b in zip(KP,KP[1:]):
        if a[0]<=t<=b[0]:
            u=(t-a[0])/max(1e-6,b[0]-a[0]); h=b[4]
            if h=='j': k=u; z=a[3]+(b[3]-a[3])*u+(.42+.18*abs(b[3]-a[3]))*4*u*(1-u); 
            elif h=='l': k=u; z=lift(t)
            else: k=u; z=a[3]+(b[3]-a[3])*u
            p=V((a[1]+(b[1]-a[1])*k,a[2]+(b[2]-a[2])*k,z)); d=V((b[1]-a[1],b[2]-a[2],0)); return p,d,h,u
def lift(t): return ZF(4)*(1-smooth(t,TD0,TD1)) if t<15.6 else 0.
hd_=[0.]
def heading(t):
    p,d,h,u=cat(t); 
    if d.length>.05 and h in'wj': return math.atan2(d.y,d.x)
    return None
HT_=[];last=math.pi
for f in range(481):
    q=heading(f/30); last=q if q is not None else last; HT_.append(last)
HT_=np.unwrap(np.array(HT_)); HT_=np.array([np.mean(HT_[max(0,i-3):i+4]) for i in range(481)])
# ---------------- light: dusk to night and back
SKY=mat('sky',(0,0,0),1.); nk=N(SKY); gz=nk.n('ShaderNodeSeparateXYZ',{0:nk.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]; mr=nk.n('ShaderNodeMapRange',{'Value':gz,'From Min':-6.,'From Max':26.}).outputs[0]; mixs=nk.n('ShaderNodeMix',{0:mr},data_type='RGBA'); nk.l(mixs.outputs[2],nk.b.inputs['Emission Color']); nk.b.inputs['Emission Strength'].default_value=1.; bk=mesh('skyp',[(-70,40,-20),(70,40,-20),(70,40,60),(-70,40,60)],[(0,1,2,3)],[SKY],smooth=False); bk.visible_diffuse=bk.visible_glossy=False
moonM=mat('moonm',(.9,.88,.8),1.,emit=1.6,ecol=(1.,.93,.78)); MO=ball('moon',3.5,30,0,1.25,moonM,1,30); MO.visible_diffuse=False
CITY=mat('city',(.16,.19,.25),.95); FARW=[]
for i,(x,w,h) in enumerate(((-13,4,6.5),(-9.3,3.2,9.2),(-6.4,2.4,5.6),(6.6,2.6,7.4),(9.4,3.0,5.2),(12.6,3.4,8.6),(-17,4,8),(17,5,6),(-2.5,5,5),(2.5,4,6))):
    box('ct',x,17+(i%3),-.1,w,2.5,h,CITY,0)
    for _ in range(9):
        o=box('fw',x+R.uniform(-.38,.38)*w,15.7+(i%3),R.uniform(.12,.9)*h,.20,.02,.28,winM,0); o['t']=R.uniform(3.2,8.5); FARW.append(o)
STAR=[]; 
for i in range(70): o=ball('star',R.uniform(-17,17),38,R.uniform(9,30),R.uniform(.035,.085),bulbM,1,6); o['a']=R.random(); STAR.append(o)
CLO=[cloud_ for cloud_ in []]
def cloud(s,x,y,z):
    e=empty('cloud'); [ball('cl',a*s,b*s,c*s,r*s,cloudm,.8,par=e) for a,b,c,r in((0,0,0,.52),(.55,.05,-.06,.38),(-.55,0,-.08,.40),(.98,0,-.14,.24),(-.98,.04,-.15,.25),(.22,-.1,.18,.36))]; e.location=(x,y,z); e['x']=x; CLO.append(e)
cloud(1.5,-4.8,8,13.4); cloud(1.2,5.6,9,10.6)
SUN=bpy.data.lights.new('sun','SUN'); SUN.angle=math.radians(3); sun=link(bpy.data.objects.new('sun',SUN)); sun.rotation_mode='QUATERNION'; sun.rotation_quaternion=V((.72,.60,-.40)).to_track_quat('-Z','Y'); SUN.color=(1.,.50,.24)
MN=bpy.data.lights.new('mn','SUN'); MN.angle=math.radians(6); MN.color=(.45,.62,1.); mn=link(bpy.data.objects.new('mn',MN)); mn.rotation_mode='QUATERNION'; mn.rotation_quaternion=V((-.4,.7,-.6)).to_track_quat('-Z','Y')
cam=camera(85)
CK=[(0.,(.62,0,1.88),8.2,10.,-13.),(.55,(.42,0,1.90),7.95,10.,-13.),(1.3,(-.70,0,2.35),7.9,9.,-12.),(2.55,(.75,0,2.95),8.1,7.,-5.),(3.5,(.35,0,4.0),8.3,6.,-2.),(5.0,(-.72,0,4.6),8.4,5.,1.),(6.6,(.72,0,5.9),8.7,4.,3.),(8.9,(-.70,0,7.6),8.9,3.,5.),(9.8,(-.05,0,8.5),9.8,3.,6.),(10.7,(.60,0,8.3),12.0,4.,6.),(12.0,(1.0,0,6.7),17.4,5.,5.),(12.7,(1.15,0,6.4),17.4,6.,3.),(14.2,(2.1,0,3.7),12.2,8.,-4.),(15.1,(1.78,0,2.3),9.2,9.,-9.),(15.7,(1.0,0,1.96),8.5,9.8,-12.),(16.,(.62,0,1.88),8.2,10.,-13.),(17.5,(.62,0,1.88),8.2,10.,-13.)]
CS=spline([k[0] for k in CK],[(*k[1],k[2],k[3],k[4]) for k in CK])
def off(r): return TD0+.15+(TD1-TD0-.3)*(1-(r+.5)/NR_)               # the lights go out as the lift comes by
def onat(c,r,t): p=PASS[(c,r)]-.10; return ramp(t,p,p+.13)*(1-ramp(t,off(r),off(r)+.18))
# keep the whole cat (and the whole switch until it has finished sliding) inside the picture: the target slides sideways, smoothly
def _need(f):
    t=f/30; c=CS(t); pi_,ya=math.radians(c[4]),math.radians(c[5]); D=c[3]*85/36; tg=V(c[:3]); bk=V((math.sin(ya)*math.cos(pi_),-math.cos(ya)*math.cos(pi_),math.sin(pi_))); o=tg+bk*D; rt=V((math.cos(ya),math.sin(ya),0)); hw=HWX*c[3]
    p=cat(t)[0]; h=HT_[min(480,f)]; e=V((math.cos(h),math.sin(h),0)); P=[p+e*.62+V((0,0,.4)),p-e*.86+V((0,0,.5))] if .7<t<12. or t>15.3 else []
    if t<1.02: P=[V((SXx-1.45,SY,.1)),V((SXx+1.45,SY,.1))]
    lo,hi=-9.,9.
    for q in P:
        dp=(o-q).dot(bk)/D; x=(q-tg).dot(rt); w=hw*.90*dp; lo=max(lo,x-w); hi=min(hi,x+w)
    return (lo+hi)/2 if lo>hi else min(max(0,lo),hi)
HWX=.5*1080/1920   # half the width seen at the target, per unit of camera size
SH=np.array([_need(f%480) for f in range(480)])
SHR=SH.copy()
_k=np.exp(-.5*(np.arange(-24,25)/8.)**2); _k/=_k.sum(); _p=lambda a:np.concatenate([a[-30:],a,a[:30]])
_mx=lambda a:np.array([a[max(0,i-9):i+10].max() for i in range(len(a))])
SH=(np.convolve(_mx(np.maximum(_p(SH),0)),_k,'same')-np.convolve(_mx(np.maximum(-_p(SH),0)),_k,'same'))[30:-30]
def shift(t): return float(np.interp((t*30)%480,range(481),np.append(SH,SH[0])))
GW=[o for o in bpy.data.objects if o.name.startswith(('gw','dg'))]
def update(t):
    t=t%DUR; ni=smooth(t,2.6,8.6)*(1-smooth(t,13.6,15.9)); k=ramp(t,T0,T0+.12)*(1-smooth(t,14.95,15.2)); KN.location=(SXx-.82+1.64*k,SY,.10); TR.color=(k,0,0,1)
    lerp=lambda a,b:[x+(y-x)*ni for x,y in zip(a,b)]
    mixs.inputs[6].default_value=(*lerp((1.05,.42,.20),(.050,.085,.20)),1); mixs.inputs[7].default_value=(*lerp((.24,.27,.50),(.006,.014,.050)),1); W.inputs[0].default_value=(*lerp((.42,.44,.66),(.05,.09,.22)),1); W.inputs[1].default_value=.52-.22*ni; SUN.energy=3.4*(1-ni)**1.5; MN.energy=.05+.32*ni
    for (c,r),q in ROOM.items(): o=onat(c,r,t); q['l'].energy=q['e']*o*.42; setc(q['b'],9*o); q['b'].hide_render=False
    for c,r,g in ANI: g(t,smooth(onat(c,r,t)))
    for o in GW: setc(o,2.2*ramp(t,T0+.10+.12*o['on'],T0+.25+.12*o['on'])*(1-ramp(t,14.9,15.1)))
    for o,l in SLM: v=ramp(t,T0+.05,T0+.2)*(1-smooth(t,14.95,15.3)); setc(o,6*v); l.energy=(18+60*ni)*v
    for i,o in enumerate(STR): setc(o,8*ramp(t,TE-.2+.05*i,TE+.05*i)*(1-ramp(t,TD0,TD0+.2)))
    for o in FARW: setc(o,1.1*ramp(t,o['t'],o['t']+.12)*(1-ramp(t,11.5+.25*o['t'],11.6+.25*o['t'])))
    for o in STAR: v=max(0,ni-.55)/.45; o.scale=(max(.01,v),)*3; setc(o,1.6*v*(.75+.25*math.sin(TAU*(3+int(6*o['a']))*t/DUR+9*o['a']))); o.hide_render=v<.02
    MO.location=(3.6,30,1+13.2*smooth(t,3.,11.)-13.2*smooth(t,13.2,15.9)); 
    for i,e in enumerate(CLO): e.location.x=e['x']+.7*math.sin(TAU*t/DUR+i*2)
    L_=lift(t) if t>=TD0 else (0 if t<9.4 else ZF(4)*smooth(t,9.2,11.4)); LIFT.location.z=L_+.02; setc(lb,7*ramp(t,T0,T0+.2)*(1-ramp(t,15.2,15.4))); ll.energy=16*ramp(t,T0,T0+.2)*(1-ramp(t,15.2,15.4))
    p,d,h,u=cat(t); CAT.location=p; i=min(480,t*30); a=float(np.interp(i,range(481),HT_)); CAT.rotation_euler=(0,0,a)
    fr=lambda x:sum(cat(min(15.99,max(0,x+q*.025)))[2]=='w' for q in range(-3,4))/7
    w=fr(t); ph=TAU*2.7*t; si=ramp(t,TI+.02,TI+.40)*(1-ramp(t,15.08,15.34)); si=si*si*(3-2*si); j_=h=='j'; big=1 if p.z>.45 else .6
    pit=-.70*(1-2*u)*big if j_ else 0; st=math.sin(math.pi*u) if j_ else 0; BD.rotation_euler=(0,pit*(1-si)-.62*si,0); BD.location.z=.30+.010*w*math.sin(2*ph)+.005*si; BD.scale=(1+.07*st,1,1-.04*st)
    for i_,(e,k_) in enumerate(LEG):
        f_=i_<2; q=ph+(0,math.pi,math.pi*1.45,math.pi*.45)[i_]; sw=.50*math.sin(q); kn=.75*max(0,math.cos(q))
        hp=-sw*w+((-1.05 if f_ else 1.0)*st); kk=(kn*w if f_ else -kn*w*.0+kn*w)+(.35*st if f_ else .2*st)
        e.rotation_euler[1]=hp*(1-si)+(.60 if f_ else -.80)*si; k_.rotation_euler[1]=kk*(1-si)+(0. if f_ else 1.45)*si; e.scale=(1,1,1+(.16 if f_ else -.25)*si)
    lk=max(smooth(t,q0-.12,q0+.10)*(1-smooth(t,q0+.52,q0+.80)) for q0 in(PF,PT)); HDc.rotation_euler=(0,-pit*.65*(1-si)+.62*si+.04*w*math.sin(2*ph)-.10*lk,-1.15*lk+si*(-.5+.5*math.sin(TAU*.3*(t-TD0))))
    for i_,e in enumerate(TL): e.rotation_euler=(0,((.135 if i_<9 else -.075)*(1-si)+(.095 if i_<9 else -.03)*si)+.030*math.sin(TAU*.8*t-i_*.2),.066*math.sin(TAU*.8*t-i_*.23)+.13*si)
    c=CS(t); pi_,ya=math.radians(c[4]),math.radians(c[5]); tg=V(c[:3])+V((math.cos(ya),math.sin(ya),0))*shift(t); D=c[3]*85/36; aim(cam,tg+V((math.sin(ya)*math.cos(pi_),-math.cos(ya)*math.cos(pi_),math.sin(pi_)))*D,tg)
if __name__=='__main__' and sys.argv[1]=='shift': print('SHR',[(i/30,round(float(SHR[i]),2),round(float(SH[i]),2)) for i in range(0,480,8)]); sys.exit()
if __name__=='__main__': run(update,'/tmp/toy/e')
