"""Two payment codes on a tea stall's counter; one is a thief's sticker. All patterns are made up and lead nowhere."""
exec(open(HERE+POST+'/common.py').read())
import bmesh
X2={'codes','same','peel','town','slip','right'}; LENS.update({k:92 for k in X2}); XZ=(math.radians(90),0,0); Q0=1.50; RR=.15
def bend(x,z,d0,off=0.):                                       # the upper right corner rolls over towards us, fold line d0
    d=(x+z)/math.sqrt(2); e=(x-z)/math.sqrt(2)
    if d<=d0: return (x,-off,z)
    a=(d-d0)/RR
    if a<math.pi: dd,y,no=d0+RR*math.sin(a),-RR*(1-math.cos(a)),math.cos(a)
    else: dd,y,no=d0-(d-d0-math.pi*RR),-2*RR,-1
    return ((dd+e)/math.sqrt(2),y-off*no,(dd-e)/math.sqrt(2))
def mesh_(n,quads,m,cat,w=1e-4):
    bm=bmesh.new()
    for q in quads: bm.faces.new([bm.verts.new(p) for p in q])
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=w); me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); me.materials.append(m); return reg(link(bpy.data.objects.new(n,me)),cat,n)
def qr(seed,S,m,cat,d0=9.):
    R=random.Random(seed); N=17; u=S/N; cells=set()
    for fx,fz in((0,0),(N-5,0),(0,N-5)): cells|={(fx+i,fz+j) for i in range(5) for j in range(5) if i in(0,4) or j in(0,4) or (i==2 and j==2)}
    free=lambda i,j: not((i<6 and j<6) or (i>N-7 and j<6) or (i<6 and j>N-7)); cells|={(i,j) for i in range(N) for j in range(N) if free(i,j) and R.random()<.46}; L=[]
    for i,j in sorted(cells):
        x,z=-S/2+i*u,S/2-j*u
        if ((x+u/2+z-u/2)/math.sqrt(2)-d0)/RR>1.35: continue
        L.append([bend(a,b,d0,.012) for a,b in((x,z-u),(x+u,z-u),(x+u,z),(x,z))])
    return mesh_('qr',L,m,cat)
def stick(d0):                                                 # the sticker, folded back to d0: front, orange back, its pattern
    n=40; F,K=[],[]; g=lambda i,j:(-Q0/2+Q0*i/n,-Q0/2+Q0*j/n)
    for i in range(n):
        for j in range(n):
            c=[g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)]; r=(sum(a+b for a,b in c)/4/math.sqrt(2)-d0)/RR; (K if r>1.5 else F).append([bend(a,b,d0) for a,b in c])
    return [mesh_('st',F,glow,'')]+([mesh_('sk',K,orange,'orange')] if K else [])+[qr(11,1.27,dark,'navy',d0)]
def card(seed,name): return [B('cd',(0,.04,-.05),(1.66,.07,2.26),glow,'',.06),B('ct',(0,-.01,.90),(1.66,.05,.34),blue,'blue',.05),W3(name,(0,-.05,.895),.25,white,''),qr(seed,1.28,dark,'navy'),W3('PAY HERE',(0,-.01,-.96),.25,dark,'navy'),B('ft',(0,.10,-1.20),(1.2,.5,.10),dark,'navy',.03)]
CA,CB=card(3,'TEA STALL'),card(3,'TEA STALL')
DS=[.88,.80,.74,.68,.60,.48,.34,.18,.02,-.14]; STK=[stick(d) for d in DS]
RNG=[B('rg',(sx*.76,-.10,0),(.05,.04,1.57),blue,'blue') for sx in(-1,1)]+[B('rg',(0,-.10,sz*.76),(1.57,.04,.05),blue,'blue') for sz in(-1,1)]
CNT=[B('cn',(0,.6,-.10),(12,3.2,.18),glow,'',.04),B('cf',(0,-1.05,-.10),(12,.10,.26),orange,'orange',.02)]+[B('cp',(-5+i*1.0,-1.0,-1.2),(.94,.06,1.9),glow,'',.02) for i in range(11)]
GLS=[cyl('gl',.20,.20,(0,0,.52),(0,0,0),mid,'pale'),cyl('te',.21,.42,(0,0,.22),(0,0,0),orange,'orange')]
def steam(ph):
    cu=bpy.data.curves.new('sm','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.016
    for k in(-1,1):
        sp=cu.splines.new('POLY'); sp.points.add(14)
        for i,q in enumerate(sp.points): q.co=(k*.07+.035*math.sin(i*.75-ph+k),0,.70+i*.034,1)
    cu.materials.append(mid); return reg(link(bpy.data.objects.new('sm',cu)),'pale','sm')
STM=[steam(i*math.pi/3) for i in range(6)]
TEL=[B('tf',(0,0,0),(1.62,.14,2.36),dark,'navy',.16),B('ts',(0,-.08,0),(1.44,.04,2.14),glow,'',.08),W3('Paying',(0,-.12,.68),.31,dark,'navy')]
NMW=[W3('MOBILE',(0,-.13,.20),.34,orange,'orange'),W3('REPAIRS',(0,-.13,-.12),.34,orange,'orange')]; NMR=[W3('TEA',(0,-.13,.20),.38,blue,'blue'),W3('STALL',(0,-.13,-.14),.38,blue,'blue')]
BTN=[B('bn',(0,-.11,-.80),(1.10,.04,.30),mid,'pale',.06)]; BTO=[B('bo',(0,-.12,-.80),(1.10,.04,.30),blue,'blue',.06)]; CRS=[B('cx',(0,-.16,-.80),(.52,.04,.085),orange,'orange') for _ in(0,1)]
bpy.context.view_layer.update()
ALX=CA+CB+sum(STK,[])+RNG+CNT+GLS+STM+TEL+NMW+NMR+BTN+BTO+CRS; V0=((-.5,-13.5,4.7),(0,0,.68))
def extra2(n,m):
    for o in MSK: o.hide_render=True
    hide(SHOP); hide(NB('pave')); look(*V0)
def pose2(n,u,t,k,C,rev,W_,show,walk):
    for o in ALX: rev.pop(pi_(o),None); o.hide_render=True
    def on(g,M): setg(g,M); [setattr(o,'hide_render',False) for o in g]
    def cam_(a,b,q): look(Vector(a[0]).lerp(Vector(b[0]),q),Vector(a[1]).lerp(Vector(b[1]),q))
    sw=lambda p:.7*math.sin(t*1.9+p); near=lambda d:min(range(len(DS)),key=lambda i:abs(DS[i]-d)); flut=.06*max(0,math.sin(t*5.2))*(.5+.5*math.sin(t*1.7)); pop=lambda a:max(0,1-(u-a)/.35)*math.sin((u-a)*16)*(u>a)
    on(CNT,TR(0,0,0)); XA,XB=-1.0,1.0; V1=((-.35,-12.3,4.2),(0,0,.80)); S_=lambda d,M: on(STK[near(d)],M@TR(.02,-.05,-.02)@RY(-3.2))
    MA=TR(XA,0,1.25)@RY(-1.5+sw(0)); MB_=TR(XB,0,1.25)@RY(1.5+sw(2)); gx=0.
    if n=='codes':
        q=min(1,max(0,(u-.1)/.25)); gx=-.02; on(CA,MA); on(CB,MB_); S_(.62-.28*math.sin(math.pi*min(1,max(0,(u-.28)/.72)))+.07*max(0,1-abs(u-1.08)/.1),MB_)
    if n=='same':                                              # a frame looks at one code, then at the other, and finds nothing
        cam_(V0,V1,ez(u/1.2)); b=W_('almost')-.10; r=ez((u-b)/.35); on(CA,MA@SC_(1+.03*(u<b))); on(CB,MB_); S_(.60-.08*ez((u-W_('same')-.1)/.4)-flut,MB_); on(RNG,TR(XA+(XB-XA)*r,0,1.25+.10*math.sin(math.pi*r))@SC_(1+.02*math.sin(t*6))); gx=0
    CZ=((.55,-9.7,3.7),(.97,0,.92)); CT=((.75,-8.7,3.35),(1.0,0,.96)); CS=((.75,-13.9,4.5),(1.05,0,-.02)); CE=((1.7,-12.4,4.2),(2.02,0,.92))
    BIGP=TR(1.07,-1.2,.30)@RY(1.2*math.sin(t*2))
    if n=='peel':                                              # the corner keeps going, and we come close
        cam_(V1,CZ,ez(u/1.5)); f=max(0,min(1,(u-.25)/1.25)); d=.56-.70*ez(f)+.10*math.exp(-3*max(0,u-1.5))*math.sin(max(0,u-1.5)*9); on(CA,MA); M=MB_@RY(-2.5*math.sin(math.pi*f)); on(CB,M); S_(d,M)
    if n=='town':                                              # the sticker stays large; it swings back once and opens again
        cam_(CZ,CT,ez(u/2.6)); w=W_('over')-.15; d=-.14+.62*math.sin(math.pi*min(1,max(0,(u-w)/.95)))+.05*math.sin(t*3.1); on(CA,MA); on(CB,MB_); S_(d,MB_)
    if n in('slip','right'):
        M=MB_; on(CB,M)
        sheet.matrix_world=TR(0,0,-6)@BASEM[pi_(sheet)]; [setattr(o,'hide_render',True) for o in CNT[:1]+CNT[2:]]; CNT[1].matrix_world=TR(0,0,.03)@mathutils.Matrix.Diagonal((1,1,.13,1))@TR(0,0,-.03)@BASEM[pi_(CNT[1])]
        if n=='slip':                                          # the phone fills the picture, the stall's name stands right above it
            q=ez(u/.55); cam_(CT,CS,q); S_(-.14+.80*ez(u/.35)-flut,M); q2=ez((u-.12)/.45); MT=TR(0,0,-4.2*(1-q2))@BIGP@RY(pop(.57)*3)@SC_(1.45); on(TEL+BTN,MT); w=W_('this')-.1; p=1+.10*math.sin(min(1,max(0,(u-w)/.5))*math.pi)+.02*math.sin(t*6)*(u>w+.5); on(NMW,MT@SC_(p)); CB[2].matrix_world=M@TR(0,-.03,.895)@SC_(p)@TR(0,0,-.895)@BASEM[pi_(CB[2])]
            if q<1: on(CA,TR(-3.0*q,0,0)@MA); on(GLS,TR(-3.0*q,-.72,0)); on([STM[int(t*7)%6]],TR(-3.0*q,-.72,0))
        else:
            d=W_('name')+.12; c=W_('first')-.05; h=ez((u-c)/.55); cam_(CS,CE,h); E_=Vector((1.07,-1.2,.30)).lerp(Vector((2.90,-1.2,1.33)),h); MT=TR(*E_)@RY(4*h+1.2*math.sin(t*2)+pop(d)*3+pop(c+.55)*3)@SC_(1.45-.45*h); on(TEL+(BTN if u<c+.4 else BTO),MT)
            if u<c+.4: on(NMW,MT@SC_(1+.03*math.sin(t*7)))
            else: on(NMR,MT@SC_(1+.25*max(0,1-(u-c-.4)/.25)+.015*math.sin(t*3)))
            if d<u<c+.4: [on([o],MT@TR(0,0,-.80)@SC_(1.2+.9*max(0,1-(u-d)/.18))@RY(a_)@TR(0,0,.80)) for o,a_ in zip(CRS,(42,-42))]
            v=max(0,u-c-.15); dz=5.2*v*v
            if dz<3: on(STK[4],M@TR(.02-.35*v,-.05-4.5*v,-.02-dz)@RY(-3.2-70*v))
        gx=None
    if gx is not None:
        sl=ez((u+.25)/.35) if n=='codes' else 1; on(GLS,TR(gx,-.72,0)); on([STM[int(t*7)%6]],TR(gx,-.72,0))
