"""New opening of "stop the fakes": tickets sold out in seconds, and who bought them. The other scenes are the ones in anim.py."""
exec(open(HERE+POST+'/common.py').read())
X2={'sold','bots','fakeline','pwd','gate','bump'}; LENS.update(bump=57,sold=60,bots=57)
XZ=(math.radians(90),0,0)
def stand(x,w,h): return [B('fr',(x,.20,h/2),(w,.18,h),dark,'navy',.10),B('wl',(x,.08,h/2),(w-.24,.06,h-.30),glow,'',.03)]
def robot():                                                   # feet on z 0, 2.2 high
    g=[B('rl',(sx*.17,0,.26),(.17,.22,.52),dark,'fake',.03) for sx in(-1,1)]+[B('rb',(0,0,.93),(.78,.42,.84),dark,'fake',.06)]+[B('ra',(sx*.50,0,.95),(.15,.20,.66),dark,'fake',.05) for sx in(-1,1)]
    return g+[B('rh',(0,0,1.69),(.70,.44,.54),dark,'fake',.06),cyl('re',.085,.04,(-.16,-.24,1.72),XZ,orange,'orange'),cyl('re',.085,.04,(.16,-.24,1.72),XZ,orange,'orange'),B('rm',(0,-.23,1.52),(.30,.03,.05),white,'',0),B('rt',(0,0,2.06),(.04,.04,.22),dark,'fake',0),cyl('rk',.07,.08,(0,0,2.19),XZ,orange,'orange')]
RB=[robot() for _ in range(3)]
def tick(): return [B('ti',(0,0,0),(.95,.05,.46),orange,'orange',.02),W3('TICKET',(0,-.05,-.005),.21,white,'')]
PHN=stand(-.35,3.0,4.35); PG=[W3('TICKETS',(-.35,0,3.72),.52,dark,'navy'),B('bt',(-.35,.02,.62),(2.0,.05,.52),blue,'blue',.03),W3('Buy',(-.35,-.05,.61),.36,white,'')]
TS=[tick() for _ in range(6)]; TP=[(-1.03,3.05),(.33,3.05),(-1.03,2.30),(.33,2.30),(-1.03,1.55),(.33,1.55)]
STP=[B('sp',(0,0,0),(3.75,.10,1.12),orange,'orange',.05),B('sq',(0,-.07,0),(3.55,.05,.92),glow,'',.04),W3('SOLD OUT',(0,-.12,-.02),.74,orange,'orange')]
WEB=stand(2.25,1.75,3.6)+[B('bn',(2.25,.02,2.75),(1.3,.04,.80),mid,'pale',.02),B('tx',(2.15,.02,2.05),(1.1,.03,.09),dark,'',0),B('tx',(2.0,.02,1.82),(.8,.03,.09),dark,'',0),B('bt',(2.25,.02,1.15),(1.3,.05,.36),blue,'blue',.03)]
TB=[tick() for _ in range(9)]
GX=.62; POL=[B('po',(GX,-.35,.95),(.30,.30,1.9),blue,'blue',.03)]; BAR_=[B('ba',(0,0,0),(1.9,.12,.17),blue,'blue',.02)]; LMP=[cyl('lm',.20,.10,(GX,-.54,2.14),XZ,glow,'pale')]
bpy.context.view_layer.update()
RZ=lambda a: mathutils.Matrix.Rotation(math.radians(a),4,'Z')
# one small robot in a single piece, as tall as a person
import bmesh
def joined(lights):
    bm=bmesh.new(); r=[o for o in RB[0] if (CAT[o.pass_index]=='orange')==lights]
    for o in r:
        me=o.data.copy(); me.transform(o.matrix_world@SC_(1.75 if lights else 1)); bm.from_mesh(me)
    me=bpy.data.meshes.new('romesh'); bm.to_mesh(me); h0=max(v.co.z for v in P[0].vertices)-min(v.co.z for v in P[0].vertices); z0=min(v.co.z for v in P[0].vertices); k=h0/2.25*1.04; me.transform(TR(0,0,z0)@mathutils.Matrix.Diagonal((k*1.05,k*1.05,k,1))); me.materials.append(orange if lights else P[0].materials[0]); return me
ROBS=[]; ROM=joined(False); LGM=joined(True); LGT=[reg(link(bpy.data.objects.new('lgt',LGM)),'orange','lgt') for _ in range(24)]; PNAMES={x.name.split('.')[0] for x in list(P)+list(O)+list(WK)+list(WO)}
def extra2(n,m):
    for o in MSK: o.hide_render=True
    if n in('fakeline','pwd','gate'):                          # the grey ones are robots here too
        ROBS.clear()
        for o in bpy.data.objects:
            if o.type=='MESH' and not o.hide_render and m['cat'].get(o.pass_index)=='fake' and o.dimensions.z>.6 and o.data.name.split('.')[0] in PNAMES: ROBS.append(o)
        ROBS.sort(key=lambda o:(round(o.location.y,2),o.location.x)); keep=ROBS if n=='pwd' else ROBS[::4 if n=='fakeline' else 3]
        for o in ROBS: o.hide_render=o not in keep; o.data=ROM; o.scale=(o.scale.x*(1.0 if n=='pwd' else 1.38 if n=='fakeline' else 1.25),)*3
        keep[:]=keep[:24]; hide(LGT[:len(keep)],False)
        for i,o in enumerate(keep): o.rotation_euler.z=(math.radians((-38,14,-12,30,-24)[i%5]) if (i%4!=3 or n=='pwd') else o.rotation_euler.z)
    if n not in('sold','bots','bump'): return
    C=m['cat']; hide(SHOP); hide(NB('pave'),False); look((-1.3,-13.5,5.0),(0,0,2.0))
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    if n=='sold': hide(PHN+PG+STP,False); [hide(g,False) for g in TS]; hide([QB],False); man_(DAY[0][0],2.35,-1.0,(-1,.3),'pale',2.0,P[0])
    if n=='bump': hide(WEB+POL+BAR_+LMP+RB[0],False); man_(DAY[1][0],-4,-1.0,(1,0),'orange',1.95,O[1]); man_(DAY[0][0],-4,-1.0,(1,0),'pale',1.95,P[1])
    if n=='bots': hide(WEB,False); [hide(g,False) for g in RB+TB]; hide([QB],False); man_(DAY[0][0],-2.75,-1.0,(1,-.2),'pale',1.9,P[0]); DAY[0][0].location.y=-2.0
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    def rob(g,x,y,a=0,mv=0,dz=0): setg(g,TR(x,y,dz+.06*abs(math.sin(t*9+x))*mv)@RZ(a)@RY(2.5*math.sin(t*9+x)*mv)); stay(g)
    if n in('fakeline','pwd','gate'):                          # restless, each in its own time
        for o in bpy.data.objects:
            if o.data==ROM and not o.hide_render: f=(o.pass_index*37%100)/16; o.location.z=.09*abs(math.sin(t*5+f)); o.rotation_euler.y=math.radians(4)*math.sin(t*5+f)
        bpy.context.view_layer.update(); kp=[o for o in ROBS if not o.hide_render]
        for l,o in zip(LGT,kp): l.matrix_world=o.matrix_world.copy(); l.hide_render=o.hide_render; (rev.__setitem__(pi_(l),rev[pi_(o)]) if pi_(o) in rev else rev.pop(pi_(l),None))
        return
    o=DAY[0][0]
    if n=='sold':
        for i,g in enumerate(TS):                                # one ticket after the other is gone
            a=-.10+i*.15; d=max(0,u-a); x=TP[i][0]-7.5*d*d; setg(g,TR(x,-.05-.9*min(1,d*4),TP[i][1]+.5*d)@RY(-16*min(1,d*4))@SC_(1.22)); stay(g); [setattr(q,'hide_render',x<-4.6) for q in g]
        a=.80; z=max(0,1-(u-a)/.14); w=.05*math.sin((u-a-.14)*45)*math.exp(-7*(u-a-.14)) if u>a+.14 else 0
        setg(STP,TR(-.35+w,-1.0-1.4*z,2.25)@RY(-11+w*30)@SC_(1+.9*z*z+.015*math.sin(u*6))); stay(STP); [setattr(q,'hide_render',u<a) for q in STP]; C[pi_(PG[1])]='blue' if u<a else 'fake'
        c=a+.25; QB.hide_render=u<c; stay([QB,o]); QB.scale=(.7,)*3; QB.location=(2.35,-1.0,3.45+.5*max(0,1-(u-c)/.22)**2+.05*math.sin(u*6)); C[pi_(QB)]='orange'; o.rotation_euler.y=math.radians(2)*math.sin(t*4)
    if n=='bots':
        XR=(.95,-.30,-1.55)
        for i,g in enumerate(RB): q=ez((u-.02-i*.12)/.55); rob(g,XR[i]-(1-q)*5.2,-1.0,25,1,.10*abs(math.sin(t*7+i)) if q>=1 else 0)
        st=.62; dt=.27
        for j,g in enumerate(TB):                                # from the page to a robot, on its pile
            i=j%3; l=j//3; a=st+j*dt; q=ez((u-a)/.30); hb=.10*abs(math.sin(t*7+i)); e=Vector((XR[i],-1.15,2.72+l*.50+hb)); b=Vector((2.1,-.4,2.7)); p=b.lerp(e,q)+Vector((0,-.3*math.sin(math.pi*q),.9*math.sin(math.pi*q)))
            setg(g,TR(*p)@RY((-6,5,-3)[l]*(1 if i%2 else -1)-20*(1-q))@SC_(.98)); stay(g); [setattr(x,'hide_render',u<a) for x in g]
        c=W_('tap')-.15; QB.hide_render=u<c; stay([QB]); QB.scale=(.62,)*3; QB.location=(-2.75,-1.0,3.25+.5*max(0,1-(u-c)/.22)**2); C[pi_(QB)]='orange'; o.rotation_euler.y=math.radians(2.5)*math.sin(t*4)
    if n=='bump':                                             # a robot runs into the bar and is sent off; people pass
        stay(WEB+POL+BAR_+LMP); hit=.62; x=-3.2+4.0*u*.56 if u<hit else -1.81; XH=-1.62
        if u<hit: x=-3.6+(XH+3.6)*(u/hit); rob(RB[0],x,-1.0,28,1)
        else:
            v=u-hit; back=.75*(1-math.exp(-7*v)); turn=ez((v-.32)/.28); go=max(0,v-.50); tilt=-15*math.exp(-3*v)*math.cos(v*13)
            setg(RB[0],TR(XH-back-3.6*go,-1.0+min(1.7,3.4*go),.06*abs(math.sin(t*11))*(go>0))@RZ(28-100*turn)@RY(tilt)); stay(RB[0]); [setattr(q,'hide_render',XH-back-3.6*go<-4.6) for q in RB[0]]
        op=False
        for j,o_ in enumerate((DAY[1][0],DAY[0][0])):
            s0=hit+.62+j*.62; pth=[Vector((-3.9,-1.05)),Vector((1.30,-1.05)),Vector((1.95,-.35))]; L=5.2+.95; q=max(0,min(L,(u-s0)*3.5)); walk(o_,pth,min(q,L-.01),j*.4,WO if j==0 else WK); o_.scale=(1.95,)*3; o_.hide_render=u<s0 or q>=L-.02; stay([o_]); op=op or (not o_.hide_render and -1.9<o_.location.x<1.5)
        red=hit-.02<u<hit+.85; k_=.10*math.exp(-6*(u-hit))*math.sin((u-hit)*40) if u>hit else 0
        BAR_[0].matrix_world=TR(GX,-.62,1.45)@RY(68 if op else 0)@TR(-.92,0,0)@TR(0,0,k_); C[pi_(LMP[0])]='orange' if red else ('blue' if op else 'pale')
