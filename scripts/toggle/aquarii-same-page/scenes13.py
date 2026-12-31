"""Same page, 20 years apart: a bakery page that opens on its opening hours, and the same page under three boxes."""
exec(open(HERE+POST+'/common.py').read())
CP={'twopages','boxes','peek','clean','pagend'}; X2=CP|{'carry','leave'}; LENS.update({k:63 for k in CP}); LENS.update(carry=65,leave=57)
XZ=(math.radians(90),0,0)
import bmesh
def loaf(y,m,cat):                                             # a loaf from the side
    p=[(-.33,-.13)]+[(-.36+.05*math.cos(a),.02+.05*math.sin(a)) for a in(3.1,2.4)]+[(.35*math.cos(math.pi-i*math.pi/14)*(1.0),.03+.17*math.sin(i*math.pi/14)**.6) for i in range(1,14)]+[(.36+.05*math.cos(a),.02+.05*math.sin(a)) for a in(.7,0)]+[(.33,-.13)]
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,y,z+.27)) for x,z in p]); me=bpy.data.meshes.new('loaf'); bm.to_mesh(me); me.materials.append(m); return reg(link(bpy.data.objects.new('loaf',me)),cat,'loaf')
def page(cat):                                                 # one page with its frame, 1.34 wide, 1.74 high
    g=[B('pf',(sx*(PW/2+.03),0,0),(.06,.05,PH+.12),glow,cat,.015) for sx in(-1,1)]+[B('pf',(0,0,sz*(PH/2+.03)),(PW,.05,.06),glow,cat,.015) for sz in(-1,1)]+[B('ps',(0,.03,0),(PW,.02,PH),glow,b=0)]
    g+=[W3('BAKERY',(0,-.03,.60),.20,dark,'navy'),loaf(-.03,orange,'orange')]
    for x in(-.17,0,.17): o=box('ls',(0,0,0),(.030,.015,.13),white,0); o.matrix_world=TR(x,-.05,.36)@RY(24); g.append(reg(o,'','ls'))
    return g+[W3('OPEN',(0,-.03,-.04),.17,dark,'navy'),W3('9 to 5',(0,-.03,-.32),.34,blue,'blue'),B('ln',(0,-.01,-.55),(.86,.02,.05),mid,'',0),B('ln',(0,-.01,-.67),(.62,.02,.05),mid,'',0)]
def plate(txt,sz,m,cat): return [B('bx',(0,0,0),(1.20,.05,.44),m,cat,.03),B('bw',(0,-.035,0),(1.12,.03,.36),glow,'',.02),W3(txt,(-.03,-.06,-.01),sz,m if cat!='navy' else dark,cat),W3('x',(.49,-.06,.10),.13,dark,'navy')]
PA,PB=page('navy'),page('navy'); BX=[[plate('COOKIES?',.19,blue,'blue'),plate('GET OUR APP',.145,dark,'navy'),plate('BIG SALE',.21,orange,'orange')] for _ in range(2)]
LBL=[W3('2006',(0,0,0),.26,dark,'navy'),W3('TODAY',(0,0,0),.26,orange,'orange')]
STR=[B('st',(0,0,0),(1.16,.05,.17),blue,'blue',.02),W3('Cookies: yes or no',(0,-.05,-.005),.122,white,'')]
TPP=[tor('tp',.105,.022,(0,0,0),XZ,blue,'blue'),cyl('tq',.045,.02,(0,0,0),XZ,blue,'blue')]
RNG=[tor('rg',.50,.028,(0,0,0),XZ,blue,'blue')]
LNK=[B('bu',(0,0,0),(1.46,.05,.36),blue,'blue',.12),B('sq',(0,-.035,0),(1.38,.03,.28),glow,'',.10),W3('your website',(0,-.06,-.005),.20,dark,'navy')]
def cart(): return [B('ct',(0,0,.34),(1.55,.55,.10),blue,'blue',.02)]+[cyl('cw',.17,.10,(x,-.30,.17),XZ,dark,'navy') for x in(-.5,.5)]
CT=[cart(),cart()]; ROP=[B('rp',(0,0,0),(1,.04,.04),dark,'navy',0) for _ in range(2)]
bpy.context.view_layer.update()
LAY=((-.02,.42,-5),(.05,-.02,4),(-.04,-.46,-4))              # where the three boxes lie on the page
ALLB=sum(BX[0]+BX[1],[])
def extra2(n,m):
    for o in MSK: o.hide_render=True
    C=m['cat']; hide([BDG_] if 'BDG_' in globals() else []); hide(SHOP)
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    if n in CP: hide(NB('pave')); hide(PB+sum(BX[0],[]),False); look((-1.6,-13.5,5.0),(0,0,1.75),.035)
    if n=='twopages': hide(PA+LBL,False)
    if n=='clean': hide(STR+RNG,False)
    if n=='peek': hide(TPP,False)
    if n=='pagend': hide(ALLB+LNK,False)
    if n=='carry': hide(NB('pave'),False); hide(PA+PB+sum(BX[0],[])+CT[0]+CT[1]+ROP,False); look((-1.6,-13.5,5.0),(0,0,1.85)); man_(DAY[0][0],0,-1,(1,0),'orange',1.7,WO[0]); man_(DAY[1][0],-5,.7,(1,0),'pale',1.7,WK[0])
    if n=='leave':
        hide(NB('pave'),False); hide(PB+sum(BX[0],[]),False); look((-1.6,-13.5,5.0),(0,0,1.95))
        for i in range(4): man_(DAY[i][0],0,-1.4,(1,.2),'pale',1.45,P[i%2])
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    def at(up,x,sc): return TR(*cam.location)@cam.rotation_euler.to_matrix().to_4x4()@TR(x,up,-4)@RX(-90)@SC_(sc)
    def land(g,M,x,z,r,a,big=1.0,dp=0):                               # a box slams down at time a
        q=max(0,1-(u-a)/.14); v=u-a-.14; w=.03*math.sin(v*45)*math.exp(-7*v) if v>0 else 0
        setg(g,M@TR(x+w,-.12-dp-.7*q,z)@RY(r+w*50+.8*math.sin(t*2.2+x*30))@SC_(big*(1+.9*q*q))); stay(g); [setattr(o,'hide_render',u<a) for o in g]
    def jolt(ts): return sum(.022*math.sin((u-a)*48)*math.exp(-8*(u-a)) for a in ts if u>a)
    B0=BX[0]
    if n=='twopages':
        ts=(-1,.50,.95); Z=.565*(1+.02*u); MA=at(.12,-.440,Z)@RY(.8*math.sin(t*1.7)); MB_=at(.12,.415,Z)@TR(jolt(ts),0,0)@RY(.8*math.sin(t*1.9+1))
        setg(PA,MA); setg(PB,MB_); stay(PA+PB+LBL)
        for g,(x,z,r),a in zip(B0,LAY,ts): land(g,MB_,x,z,r,a,1.04,.02*(z<0))
        for o,M in zip(LBL,(MA,MB_)): o.matrix_world=M@TR(0,-.02,-1.07)@BASEM[pi_(o)]
        return
    if n in('boxes','peek','clean','pagend'):
        zi=ez(u/.32) if n=='boxes' else 1
        kk,up=(.62+.23*zi,.065) if n!='pagend' else (.85-.07*ez(u/.3),.065-.015*ez(u/.3))
        ts=(W_('cookies')-.12,W_('our')-.12,W_('big')-.12) if n=='boxes' else (-1,-1,-1)
        if n=='pagend': c0=W_('how'); ts=[c0-.05+.22*i for i in range(6)]
        if n=='peek': X1,X2_=.42,1.30; ts=(X1+.62,X2_+.50)
        M=at(up,0,kk*(1+.010*math.sin(t*1.9)))@TR(jolt(ts),0,0)@RY(1.1*math.sin(t*1.5)); setg(PB,M); stay(PB)
        if n=='boxes':                                            # they are there already; each one shakes when it is named
            for i,(g,(x,z,r),a) in enumerate(zip(B0,LAY,ts)):
                v=u-a; e=math.exp(-4.5*v) if v>0 else 0; setg(g,M@TR(x+.03*math.sin(v*40)*e,-.12-.02*i-.25*e*(v>0),z)@RY(r+8*math.sin(v*30)*e+1.5*math.sin(t*2.6+z*7))@SC_(1.08+.16*e)); stay(g)
        if n=='peek':                                             # close one, and it is back at once
            for i,(g,(x,z,r)) in enumerate(zip(B0,LAY)):
                if i<2: setg(g,M@TR(x+.012*math.sin(t*3+z*9),-.12-.02*i,z+(.05,.13)[i]*ez((u-X1+.1)/.2))@RY(r+1.8*math.sin(t*2.6+z*7))@SC_(1.08)); stay(g); continue
                c,bk=(X1,ts[0]) if u<ts[0] else (X2_,ts[1])
                if u<c: q=max(0,1-(u-ts[0])/.12) if u>=ts[0] else 0; k_=1.08+.7*q
                elif u<bk: k_=1.08*max(0,1-(u-c)/.14)
                else: k_=1.24+.7*max(0,1-(u-bk)/.12)
                setg(g,M@TR(x,-.18-.3*max(0,k_-1.24),z)@RY(r+1.8*math.sin(t*2.6)+(5*math.sin((u-bk)*40)*math.exp(-6*(u-bk)) if u>bk else 0))@SC_(max(k_,.01))); stay(g); [setattr(o,'hide_render',k_<=.02) for o in g]
            pr=ez((u-.02)/.32); s_=1.15+.5*max(0,1-abs(u-X1)/.10)+.5*max(0,1-abs(u-X2_)/.10)+.06*math.sin(t*6)
            for o in TPP: o.matrix_world=M@TR(.50+.30*(1-pr),-.75,-.33-.35*(1-pr)-.10*max(0,math.sin((u-.75)*3.2)))@SC_(s_)@BASEM[pi_(o)]
            stay(TPP)
        if n=='clean':
            a=W_('let')-.10
            for i,(g,(x,z,r),(vx,vz,vr)) in enumerate(zip(B0,LAY,((-1,.5,-120),(1,.35,150),(-1,-.2,-140)))):
                v=max(0,u-a-.17*i); setg(g,M@TR(x+vx*(2.2*v+7*v*v),-.12-.5*min(v,1),z+vz*2*v-2*v*v)@RY(r+vr*v)@SC_(1.10)); stay(g); [setattr(o,'hide_render',v>.62) for o in g]
            c=W_('read')-.15; q=ez((u-c)/.25); s_=1.6-.6*q+.05*math.sin(t*4)
            for o in RNG: o.matrix_world=M@TR(0,-.10,-.31)@mathutils.Matrix.Diagonal((s_*1.02,1,s_*.46,1))@BASEM[pi_(o)]; o.hide_render=u<c
            e=W_('small')-.15; z=ez((u-e)/.22); setg(STR,M@TR(0,-.08,-.70-.30*(1-z)+.012*math.sin(t*4))); stay(STR+RNG); [setattr(o,'hide_render',u<e) for o in STR]
        if n=='pagend':
            c=W_('message')-.30; P6=((-.05,.55,-6),(.06,.22,5),(-.03,-.12,-3),(.07,-.44,6),(-.10,.05,9),(.02,.38,-9))
            for i,g in enumerate(BX[0]+BX[1]):
                x,z,r=P6[i]; v=max(0,u-c-.05*(i%3)); land(g,M,x,z,r,ts[i],1.08,.10*i)
                if v>0: setg(g,M@TR(x+(.4 if i%2 else -.4)*v,-.12-.10*i,z-1.2*v-9*v*v)@RY(r+(60 if i%2 else -60)*v)@SC_(1.08)); [setattr(o,'hide_render',v>.42) for o in g]
            q=ez((u-c-.30)/.30)
            setg(LNK,M@TR(.10+1.6*(1-q),-.85,-.50+.03*math.sin(t*4))@RY(-4+2*math.sin(t*3))@SC_(1.06)); stay(LNK); [setattr(o,'hide_render',u<c+.30) for o in LNK]
        return
    if n=='carry':
        o=DAY[0][0]; e=DAY[1][0]; stay(PA+PB+CT[0]+CT[1]+ROP+[o,e]+ALLB); ts=(W_('box')-.05,W_('bring')+.05,W_('code')-.10)
        x=-.6; v0=(1.5,.95,.55,.22); q_=0; seg=[0]+list(ts)+[99]                 # every box makes the cart slower
        for i in range(4): d=max(0,min(u,seg[i+1])-seg[i]); x+=v0[i]*d; q_+=(1.5,1.15,.8,.5)[i]*d
        cnt=sum(u>a for a in ts); lean=cnt*7; o.data=step(WO,q_,0); o.location=Vector((x,-1.0,0)); o.rotation_euler=(0,0,o.rotation_euler.z); o.matrix_world=TR(x,-1.0,.03*abs(math.sin(q_*9)))@RY(lean)@mathutils.Euler((0,0,math.pi/2)).to_matrix().to_4x4()@SC_(1.7)
        def pull(c_,g,r_,mx,y,ld,sag=0):
            cx=mx-1.75; setg(c_,TR(cx,y,0)); setg(g,TR(cx,y-.05,1.25-sag+.02*math.sin(t*12)*(ld==0))@RY(1.5*math.sin(t*(6-ld)))); a_,b_=Vector((cx+.75,y-.1,.42)),Vector((mx-.05,y-.1,1.15)); d=b_-a_; r_.matrix_world=TR(*((a_+b_)/2))@RY(-math.degrees(math.atan2(d.z,d.x)))@mathutils.Matrix.Diagonal((d.length,1,1,1)); return cx
        cx=pull(CT[0],PB,ROP[0],x,-1.0,cnt)
        for i,(g,a) in enumerate(zip(B0,ts)):                     # they pile up on the page
            z=max(0,1-(u-a)/.20); setg(g,TR(cx+(-.05,.06,-.02)[i],-1.12,2.36+.46*i+2.6*z*z)@RY((-4,5,-3)[i]+1.5*cnt*math.sin(t*5+i))@SC_(1.05)); [setattr(q,'hide_render',u<a) for q in g]
        s0=W_('page')-.55; xe=-4.6+3.1*max(0,u-s0); e.matrix_world=TR(xe,.9,0)@mathutils.Euler((0,0,math.pi/2)).to_matrix().to_4x4()@SC_(1.7); e.data=step(WK,t,.3); pull(CT[1],PA,ROP[1],xe,.9,0)
        for q in PA+CT[1]+[ROP[1],e]: q.hide_render=u<s0
    if n=='leave':
        M=TR(1.25,-.2,1.78)@SC_(1.95)@RY(.8*math.sin(t*1.8)); setg(PB,M); stay(PB+ALLB)
        for g,(x,z,r) in zip(B0,LAY): setg(g,M@TR(x,-.12,z)@RY(r+1.5*math.sin(t*2.6+z*7))@SC_(1.10))
        XS_=(-.95,-1.75,-.20,-2.5); a0=W_('some')-.35
        for i in range(4):
            o=DAY[i][0]; stay([o]); a=a0+(.30,.0,.62,.95)[i]; v=max(0,u-a); y=-1.5-.35*(i%2); d=2.9*v
            if v<=0: o.data=P[i%2]; o.matrix_world=TR(XS_[i],y,.04*abs(math.sin(t*4+i)))@mathutils.Euler((0,math.radians(2.5)*math.sin(t*3.4+i),math.radians(105))).to_matrix().to_4x4()@SC_(1.55)
            else: o.data=step(WK,t,i*.3); o.matrix_world=TR(XS_[i]-d,y-.12*d,0)@mathutils.Euler((0,0,math.radians(-84))).to_matrix().to_4x4()@SC_(1.55)
            o.hide_render=XS_[i]-d<-4.4
