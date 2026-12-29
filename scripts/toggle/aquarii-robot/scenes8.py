"""Pictures for "are you a robot?": people and robots in front of a website, and a gate that tells them apart."""
exec(open(HERE+POST+'/common.py').read())
X2={'askr','tickbot','many','gatein','quiet','gateend'}; LENS.update(askr=60,tickbot=60,many=57,gatein=57,quiet=57,gateend=57)
XZ=(math.radians(90),0,0)
def stand(x,w,h): return [B('fr',(x,.20,h/2),(w,.18,h),dark,'navy',.10),B('wl',(x,.08,h/2),(w-.24,.06,h-.30),glow,'',.03)]
def robot():                                                   # feet on z 0, 2.2 high
    g=[B('rl',(sx*.17,0,.26),(.17,.22,.52),dark,'fake',.03) for sx in(-1,1)]+[B('rb',(0,0,.93),(.78,.42,.84),dark,'fake',.06)]+[B('ra',(sx*.50,0,.95),(.15,.20,.66),dark,'fake',.05) for sx in(-1,1)]
    return g+[B('rh',(0,0,1.69),(.70,.44,.54),dark,'fake',.06),cyl('re',.085,.04,(-.16,-.24,1.72),XZ,orange,'orange'),cyl('re',.085,.04,(.16,-.24,1.72),XZ,orange,'orange'),B('rm',(0,-.23,1.52),(.30,.03,.05),white,'',0),B('rt',(0,0,2.06),(.04,.04,.22),dark,'fake',0),cyl('rk',.07,.08,(0,0,2.19),XZ,orange,'orange')]
LIM=[cyl('lb',.085,1,(0,0,0),(0,0,0),dark,'fake'),B('lh',(0,0,0),(.24,.22,.24),dark,'fake',.06)]; RB=[robot() for _ in range(4)]
PHN=stand(0,2.5,3.95); BOX=[B('cx',(-.72,.02,1.95),(.42,.05,.42),glow,'',.03),W3("I'm not",(.22,.02,2.13),.33,dark,'navy'),W3('a robot',(.22,.02,1.77),.33,dark,'navy'),B('cl',(0,.03,1.95),(2.02,.03,1.05),glow,'',.03)]
TK=[]
for a_,l_,c_ in((-40,.18,(-.80,1.90)),(38,.36,(-.62,1.98))): o=box('tk',(0,0,0),(.07,.05,l_),blue,.01); o.matrix_world=TR(c_[0],-.05,c_[1])@RY(a_); TK.append(reg(o,'blue','tk'))
WEB=stand(2.05,1.75,3.6)+[B('bn',(2.05,.02,2.75),(1.3,.04,.80),mid,'pale',.02),B('tx',(1.95,.02,2.05),(1.1,.03,.09),dark,'',0),B('tx',(1.80,.02,1.82),(.8,.03,.09),dark,'',0),B('bt',(2.05,.02,1.15),(1.3,.05,.36),blue,'blue',.03)]
KB=key(orange,'orange'); TIC=[B('ti',(0,0,0),(.95,.05,.46),orange,'orange',.02),W3('TICKET',(0,-.05,-.005),.21,white,'')]; TI2=[B('ti',(0,0,0),(.95,.05,.46),orange,'orange',.02),W3('TICKET',(0,-.05,-.005),.21,white,'')]
GX=.35; POL=[B('po',(GX,-.35,.75),(.26,.26,1.5),blue,'blue',.03)]; BAR_=[B('ba',(0,0,0),(1.75,.10,.14),blue,'blue',.02)]; LMP=[cyl('lm',.17,.10,(GX,-.52,1.72),XZ,glow,'pale')]
bpy.context.view_layer.update()
def extra2(n,m):
    for o in MSK: o.hide_render=True
    C=m['cat']; hide(SHOP); hide(NB('pave'),False)
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    look((-1.2,-13.5,5.0),(0,0,1.9)) if n in('askr','tickbot') else look((-1.6,-13.5,5.0),(0,0,1.9))
    if n in('askr','tickbot'): hide(PHN+BOX+TK+RB[0]+LIM,False); hide([QB],False); man_(DAY[0][0],2.15,-1.0,(-1,.3),'pale',2.0,P[0])
    if n=='many': hide(WEB+KB+TIC+TI2,False); [hide(g,False) for g in RB[:3]]
    if n in('gatein','quiet','gateend'):
        hide(WEB+POL+BAR_+LMP+RB[0]+RB[1],False)
        for i in range(4): man_(DAY[i][0],-4,-1.0,(1,0),'orange' if i in(1,) else 'pale',1.95,P[1] if i!=1 else O[1])
RZ=lambda a: mathutils.Matrix.Rotation(math.radians(a),4,'Z')
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    def rob(g,x,y,a=0,mv=0): setg(g,TR(x,y,.06*abs(math.sin(t*9+x))*mv)@RZ(a)@RY(2.5*math.sin(t*9+x)*mv)); stay(g)
    if n in('askr','tickbot'):
        if n=='tickbot': stay(PHN+BOX+TK+[DAY[0][0]])
        DAY[0][0].rotation_euler.y=math.radians(1.5)*math.sin(t*3); rob(RB[0],-2.15,-1.0,20+(6*math.sin(t*2.6) if n=='askr' else 0),0)
        a=W_('tick')-.35 if n=='tickbot' else 99; b=W_('box')+.05 if n=='tickbot' else 99; q=ez((u-a)/.4)
        for i,o in enumerate(TK): o.hide_render=u<a+.35+.08*i; C[pi_(o)]='orange'
        S_=Vector((-1.66,-1.08,1.22)); H_=Vector((-1.62,-1.2,.62)).lerp(Vector((-.86,-.30,1.80)),q); v=H_-S_
        LIM[0].matrix_world=TR(*((S_+H_)/2))@v.to_track_quat('Z','Y').to_matrix().to_4x4()@mathutils.Matrix.Diagonal((1,1,v.length,1)); LIM[1].matrix_world=TR(*H_); RB[0][4].hide_render=True; stay(LIM)
        c=W_('alone')-.1 if n=='tickbot' else 99; QB.hide_render=u<c; rev.pop(pi_(QB),None); QB.scale=(.62,)*3; QB.location=(2.15,-1.0,3.35+.4*max(0,1-(u-c)/.25)**2); C[pi_(QB)]='orange'
    if n=='many':
        for i,g in enumerate(RB[:3]):                           # they come in one after the other
            q=ez((u-.05-i*.22)/.9); X=(.55,-.95,-2.40)[i]; rob(g,X-4.6*(1-q),-1.0,25,1-q)
        a=W_('stolen')-.2; z=max(0,1-(u-a)/.25); setg(KB,TR(.75,-1.35,3.45+.3*z*z)@SC_(.62)); [setattr(o,'hide_render',u<a) for o in KB]; stay(KB)
        b=W_('buy')-.05
        for i,(g,x) in enumerate(((TIC,-.95),(TI2,-2.30))): c=b+i*.22; z=max(0,1-(u-c)/.25); setg(g,TR(x,-1.35,2.75+1.0*z*z)@RY(-8+14*i)@SC_(1.15)); [setattr(o,'hide_render',u<c) for o in g]; stay(g)
    if n in('gatein','quiet','gateend'):
        if n!='gatein': stay(WEB+POL+BAR_+LMP)
        def goer(o,s,sp=1.55):                                   # a person walks in on the left, passes the gate, reaches the page
            p=[Vector((-3.7,-1.05)),Vector((1.15,-1.05)),Vector((1.75,-.35))]; L=4.85+.92; d=max(0,min(L,(t-s)*sp)); walk(o,p,min(d,L-.01),s,WO if C[pi_(o)]=='orange' else WK); o.scale=(1.95,)*3; o.hide_render=t<s or d>=L-.02; x=o.location.x; stay([o]); return (not o.hide_render) and GX-2.0<x<GX+.95
        T=S0=0; T=t-u; op=False
        if n=='gatein':
            g=W_('lets')-.1; h=0
            rob(RB[0],-3.9+min(1.80,max(0,(u-.05)*1.9)),-1.05,25,1 if u<1.0 else 0); op=goer(DAY[0][0],T+g-1.15,2.1) if u>g-1.2 else (setattr(DAY[0][0],'hide_render',True) or False)
            if u>g-1.2:                                         # the robot is sent aside so the person can pass
                f=ez((u-g+1.2)/.6); rob(RB[0],-2.10-.35*f,-1.05+1.25*f,25,.3 if f<1 else 0)
            [setattr(DAY[i][0],'hide_render',True) for i in(1,2,3)]; [setattr(o,'hide_render',True) for o in RB[1]]; red=u<g-.3 and u>1.0
        else:
            t0=[q for q in SC if q['scene']=='quiet'][0]['from']; rob(RB[0],-2.45-2.2*ez((t-t0-.9)/1.2),.20,25,0); b=t0+[q for q in [z for z in SC if z['scene']=='quiet'][0]['w'] if q[0]=='stop'][0][1]-t0-.4
            for i in range(4): op=goer(DAY[i][0],(t0-.35+i*1.0) if i<2 else (b+1.75+(i-2)*1.15),2.3) or op
            if t>b+3.6:
                for i in range(2): op=goer(DAY[i][0],b+4.05+i*1.15,2.3) or op
            red=n=='quiet' and t>b+.35; x=min(1.,max(0,(t-b)/.8)); f=ez((t-b-1.25)/.6); rob(RB[1],-4.0+1.90*x-.35*f,-1.05+1.25*f,25,1-x); [setattr(o,'hide_render',t<b) for o in RB[1]]
        ang=-68 if op else 0; o=BAR_[0]; pv=TR(GX,-.62,1.22); o.matrix_world=pv@RY(ang if op else 0)@TR(-.80,0,0); rev.pop(pi_(o),None)
        C[pi_(LMP[0])]='orange' if red and not op else ('blue' if op else 'pale')
