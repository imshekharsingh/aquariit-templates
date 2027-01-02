"""A website with its shutter down: customers rattle at it, the owner sits behind it and hears nothing, until a bell tells them."""
exec(open(HERE+POST+'/common.py').read())
X2={'front1','front2','back1','back2','raise1'}; LENS.update({k:92 for k in X2}); XZ=(math.radians(90),0,0); RZ=lambda a: mathutils.Matrix.Rotation(math.radians(a),4,'Z')
# the browser window is the shop front: address on top, a roller shutter where the page should be
WW,WH=4.2,4.4; IH=3.30; IZ=1.72
def front_():
    return [B('wf',(sx*(WW/2-.07),0,WH/2),(.16,.34,WH),dark,'navy',.05) for sx in(-1,1)]+[B('wf',(0,0,.06),(WW,.34,.12),dark,'navy',.04),B('wt',(0,0,WH-.50),(WW,.34,1.0),blue,'blue',.10)]
def bar_(w):
    return [B('wa',(.30,-.20,WH-.50),(3.20,.08,.62),glow,'',.16),W3(w,(.30,-.27,WH-.50-.02),.42,dark,'navy')]+[cyl('wd',.085,.06,(-1.85+.21*i,-.19,WH-.50),XZ,glow,'') for i in range(2)]
WIN,BAR=front_(),bar_('www.shop.example'); WI2,BA2=front_(),bar_('next.example'); SG2=[B('sg',(0,0,0),(1.90,.08,.80),blue,'blue',.10),W3('OPEN',(0,-.07,-.03),.54,white,'')]+[cyl('sr',.018,math.hypot(.65,.60),(sx*.325,.01,.68),(0,-sx*math.atan2(.65,.60),0),dark,'navy') for sx in(-1,1)]+[cyl('sn',.06,.06,(0,-.02,.98),XZ,dark,'navy')]
SLT=[B('sl%d'%(i%2),(0,.02,.12+IH/14*(i+.5)),(WW-.30,.12,IH/14-.012),mid if i%2 else white,'pale' if i%2 else '',.03) for i in range(14)]+[B('sb',(0,-.02,.17),(WW-.30,.20,.16),dark,'navy',.03),B('sh',(0,-.14,.34),(.62,.08,.10),dark,'navy',.03)]
SGN=[B('sg',(0,0,0),(2.50,.08,.98),orange,'orange',.10),W3('CLOSED',(0,-.07,-.04),.62,white,'')]+[cyl('sr',.018,math.hypot(.85,.60),(sx*.425,.01,.76),(0,-sx*math.atan2(.85,.60),0),dark,'navy') for sx in(-1,1)]+[cyl('sn',.06,.06,(0,-.02,1.05),XZ,dark,'navy')]
# behind it: a counter, a cup, a clock, and a bell
DSK=[B('dk',(0,0,.50),(2.9,.70,1.0),white,'',.05),B('dt',(0,0,1.03),(3.1,.84,.10),dark,'navy',.03)]
CUP=[cyl('cu',.13,.26,(0,0,.13),(0,0,0),blue,'blue'),tor('ch',.09,.025,(.16,0,.14),XZ,blue,'blue')]
CLK=[cyl('ck',.46,.08,(0,0,0),XZ,dark,'navy'),cyl('cf',.39,.10,(0,-.01,0),XZ,glow,'')]; HM=[B('hm',(0,-.08,.13),(.04,.03,.28),dark,'navy',0)]; HH=[B('hh',(0,-.08,.09),(.05,.03,.20),orange,'orange',0)]
def cr(P,n=5):                                                 # smooth through the given points
    O=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(n): t=k/n; O.append(tuple(.5*(2*y+(z-x)*t+(2*x-5*y+4*z-w)*t*t+(3*y-x-3*z+w)*t**3) for x,y,z,w in zip(a,b,c,d)))
    return O+[P[-1]]
def bell():
    pr=[(0,.62)]+[q[:2] for q in cr([(.05,.62),(.17,.595),(.27,.50),(.325,.32),(.365,.08),(.44,-.12),(.55,-.24)])]+[(.57,-.28),(.55,-.32),(0,-.32)]; bm=bmesh.new(); K=48; R=[[bm.verts.new((r_*math.cos(2*math.pi*k/K),r_*math.sin(2*math.pi*k/K),z)) for k in range(K)] for r_,z in pr[1:-1]]
    for a,b in zip(R,R[1:]): [bm.faces.new((a[i],a[(i+1)%K],b[(i+1)%K],b[i])) for i in range(K)]
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('be'); bm.to_mesh(me); me.materials.append(orange)
    for p in me.polygons: p.use_smooth=len(p.vertices)<5
    return [reg(link(bpy.data.objects.new('be',me)),'orange','be'),cyl('bc',.11,.16,(0,0,-.37),(0,0,0),dark,'navy'),tor('br',.10,.035,(0,0,.70),XZ,dark,'navy')]
import bmesh
BEL=bell()
def tube(n,P,r_,m,cat):
    cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r_; cu.bevel_resolution=3; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
    for q_,p_ in zip(sp.points,P): q_.co=(*p_,1)
    cu.materials.append(m); return reg(link(bpy.data.objects.new(n,cu)),cat,n)
def cart(col,cat):                                             # a shopping cart, its front to the right (+x), wheels on z 0
    T0=[(-.62,-.40,1.24),(.84,-.33,1.10),(.84,.33,1.10),(-.62,.40,1.24)]; B0=[(-.50,-.33,.62),(.58,-.27,.62),(.58,.27,.62),(-.50,.33,.62)]; g=[]
    L=lambda a,b,t: tuple(a[i]+(b[i]-a[i])*t for i in range(3))
    bm=bmesh.new(); V=[bm.verts.new(v) for v in T0+B0]
    for i in range(4): bm.faces.new((V[i],V[(i+1)%4],V[4+(i+1)%4],V[4+i]))
    bm.faces.new(V[4:][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('cb'); bm.to_mesh(me); me.materials.append(col); o=link(bpy.data.objects.new('cb',me)); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.03; g.append(reg(o,cat,'cb'))
    for i in range(4):
        a,b,c_,d=T0[i],T0[(i+1)%4],B0[i],B0[(i+1)%4]; n_=7 if i%2==0 else 4
        for j in range(1,n_): g.append(tube('cw',[L(a,b,j/n_),L(c_,d,j/n_)],.014,glow,''))
        for h in(.34,.67): g.append(tube('cw',[L(a,c_,h),L(b,d,h)],.014,glow,''))
    g.append(tube('cr',T0+[T0[0]],.040,dark,'navy'))
    for y in(-1,1): g+=[tube('cf',[(-.62,y*.40,1.24),(-.86,y*.40,1.36)],.035,dark,'navy'),tube('cf',[(-.50,y*.33,.62),(-.60,y*.33,.24),(.66,y*.28,.24),(.58,y*.27,.62)],.032,dark,'navy')]
    g.append(tube('cn',[(-.86,-.46,1.36),(-.86,.46,1.36)],.055,dark,'navy'))
    for x in(-.52,.60):
        for y in(-.31,.31): g.append(cyl('cl_',.115,.07,(x,y,.115),XZ,dark,'navy')); g.append(cyl('cm_',.045,.09,(x,y,.115),XZ,glow,''))
    return g
CAR=[cart(orange,'orange'),cart(mid,'pale'),cart(blue,'blue')]
# the till: nothing sold today; and a spike for orders with nothing on it
TIL=[B('ti',(0,0,.26),(1.25,.70,.52),blue,'blue',.07),B('tk',(0,-.36,.17),(1.05,.05,.24),dark,'navy',.03),B('tp',(0,.12,.66),(.14,.14,.40),dark,'navy'),B('ts',(0,.08,1.05),(1.35,.16,.62),dark,'navy',.07),B('tg_',(0,-.01,1.05),(1.19,.05,.46),glow,'',.04),W3('Orders:',(-.14,-.06,1.06),.25,dark,'navy')]
ZER=[W3(c_,(.42,-.06,1.03),.46,m_,k_) for c_,m_,k_ in(('0',orange,'orange'),('1',blue,'blue'))]; STM=[tube('ss',[(0,0,0),(0,0,.01)],.016,dark,'navy') for _ in(0,1)]; LAS=TJ['caps'][-1]['from']
SPK=[cyl('sp',.24,.07,(0,0,.035),(0,0,0),dark,'navy'),cyl('sq',.018,.80,(0,0,.44),(0,0,0),dark,'navy')]
CRD=[B('ca',(0,0,0),(3.75,.10,1.12),glow,'navy',.16),B('cc',(0,-.04,0),(3.63,.08,1.00),glow,'',.13),W3('Your website',(.48,-.10,.20),.42,dark,'navy'),W3('is down',(.48,-.10,-.24),.44,orange,'orange')]
bpy.context.view_layer.update(); ALX=SG2+WI2+BA2+CRD+WIN+BAR+SLT+SGN+DSK+CUP+CLK+HM+HH+BEL+sum(CAR,[])+TIL+SPK+ZER+STM
def extra2(n,m):
    for o in MSK: o.hide_render=True
    hide(SHOP); hide([OPN,DWN]); look((-1.5,-16.5,5.2),(0,0,2.3))
def pose2(n,u,t,k,C,rev,W_,show,walk):
    for o in ALX: rev.pop(pi_(o),None); o.hide_render=True
    def on(g,M): setg(g,M); [setattr(o,'hide_render',False) for o in g]
    V=lambda a,b,q:(tuple(x+(y-x)*q for x,y in zip(a[0],b[0])),tuple(x+(y-x)*q for x,y in zip(a[1],b[1])))
    osc=lambda d,f=34,k=4: math.sin(d*f)*math.exp(-k*d) if d>0 else 0
    OUT1,OUT2=((-1.5,-16.5,5.2),(0,0,2.55)),((-1.5,-17.0,5.2),(0,0,1.70)); INS=((-1.2,-16.5,5.2),(0,0,1.95)); M0=TR(0,.6,0)
    def front(hits,lift=0,bar=1.,sign=True):                   # the shop front from outside; it shakes at every bump
        r=sum(osc(t-h) for h in hits); on(WIN,M0); c=TR(.30,-.2,WH-.5); on(BAR,M0@c@SC_(bar)@c.inverted())
        for i,o in enumerate(SLT):
            if .12+IH/14*(min(i,13)+.5)+lift<WH-1.05 or i>13 and .2+lift<WH-1.05: on([o],M0@TR(.02*r,0,.04*abs(r)+lift))
        if sign: on(SGN,M0@TR(.12,-.16,2.25)@TR(0,0,1.05)@RY(-5+11*r+2*math.sin(t*3))@TR(0,0,-1.05))
    def ride(c,h,x0=-.45,vi=3.5,go=0):                              # up to the shutter, bump at second h, back a little, turn, off to the right
        d=t-h
        if d<-1.6: return
        if d<0: on(CAR[c],TR(x0+d*vi*.95,-.80+d*vi*(.18 if h<1 else .62),0)@RZ(36)@RY(0)@SC_(1.25)); return
        b=.42*(1-math.exp(-7*d)); q=ez((d-.28)/.45); v=max(0,d-.38); x=x0-b*.8+2.2*v+2.6*v*v
        if go: w=ez((d-.38)/1.05); x=x0-b*.8+(5.0-x0)*w; on(CAR[c],TR(x,-.80-b*.55-.35*q*(1-w)+2.2*max(0,w-.72)/.28,0)@RZ(36-44*q+40*ez((w-.6)/.4))@RY(-8*osc(d))@SC_(1.25)); return
        if x<4.6: on(CAR[c],TR(x,-.80-b*.55-.55*q,0)@RZ(36-44*q)@RY(-8*osc(d))@SC_(1.25))
    H=[.42,2.62,4.72]                                           # the three bumps, in film seconds
    if n=='front1':
        q=ez((u-1.72)/.34); look(*V(OUT1,OUT2,q)); front(H); ride(0,H[0]); ride(1,H[1])
    if n=='front2':
        w=W_('website'); v_=W_('then')-.05; pn=ez((u-v_)/.40)*(1-ez((u-v_-1.25)/.28)); z=ez((u-v_-1.25)/.36); NXT=((2.6,-17.0,5.2),(3.95,0,1.70)); look(*V(V(OUT2,NXT,pn),((-1.3,-14.6,4.75),(0,0,1.80)),z)); p=max(0,u-w); front(H,0,1+.10*math.exp(-4*p)*(p>0)+(.05*ez(p/.2)*(1-ez((p-1.3)/.3)))); ride(0,H[0]); ride(1,H[1]); ride(2,H[2],-.40,3.5,1)
        if pn>0: X_=TR(4.85,.6,0); on(WI2+BA2,X_); on(SG2,X_@TR(0,-.05,2.32)@TR(0,0,.98)@RY(4*math.sin(t*3))@TR(0,0,-.98))
    def inside(r=0,jump=0,steam=1.,num=0):
        M=TR(0,1.6,0); on(WIN,M); on(SLT,M@TR(.02*r,0,.03*abs(r))); on(DSK,TR(0,-.3,0)@SC_(1.12)); z=1.22; N=TR(-.52,-.35,z+jump*.5)@RZ(-6)@RY(1.2*r)@SC_(1.22); on(TIL+[ZER[num]],N)
        cz=z+jump; on(CUP,TR(1.10,-.50,cz)@RY(9*jump/.16)@SC_(1.35))
        if steam>.06:
            for j,o in enumerate(STM):
                cu=o.data; cu.splines.clear(); sp=cu.splines.new('POLY'); sp.points.add(18)
                for i,q_ in enumerate(sp.points): f=i/18; q_.co=(1.04+.13*j+.06*math.sin(f*7-t*5+j*1.5)*f,-.55,cz+.42+.62*steam*f,1)
                o.matrix_world=mathutils.Matrix.Identity(4); o.hide_render=False
    def clock(r=0):
        q=TR(1.10,1.2,2.72)@SC_(1.1)@RY(8*r); on(CLK,q); on(HM,q@RY(t*260)); on(HH,q@RY(60+t*22))
    KN=[t-u+.95,t-u+2.05]                                     # the bumps heard from inside
    if n=='back1':
        z=ez((u+.1)/1.1); look(*V(((-1.05,-14.3,4.80),(0,0,2.00)),INS,z)); inside(sum(osc(t-h,30,5) for h in KN)*.8,0,1-.75*ez(u/2.6)); clock()
    if n=='back2':
        look(*INS); d=u-W_('who')+.50; z0=W_('message')-.05; g=max(0,u-z0); a=ez(g/.15)*(1-ez((u-3.15)/.35)); r=math.sin(g*15); drop=max(0,1-d/.24)**2*3.2 if d>0 else 9
        j=.16*abs(math.sin(g*15*1.0))*a; inside(0,j*.8,.25*(1-ez(u/.6))); clock(.25*r*a)
        if d>0:
            K=TR(0,-1.0,3.78+drop*.7+.10*osc(d-.24,26,7)+.04*abs(r)*a)@RY(2.2*r*a+.8*math.sin(t*2.6)); on(CRD,K); on(BEL,K@TR(-1.28,-.30,.02)@TR(0,0,.35)@RY(26*r*a)@TR(0,0,-.35)@SC_(.78))
    if n=='raise1':
        e=ez((t-LAS+.45)/.6); look(*V(OUT2,((-1.5,-20.5,5.6),(0,0,2.62)),e)); z=.38; L_=3.4*ez((u-z)/.75)**1.3; front([],L_,1,False); f=max(0,u-z)
        on(SGN,M0@TR(.12+.5*f,-.16-.9*f,2.25+1.0*f-7*f*f)@RY(-5-120*f)) if f<1.0 else None
        M=TR(0,2.9,0); h=W_('set')+.12; num=int(u>=h); N=TR(-.05,2.6,1.22)@RY(1.5*osc(u-h,30,6))@SC_(1.35*(1+.12*max(0,1-abs(u-h-.08)/.16))); on(DSK,M@SC_(1.05)); on(TIL+[ZER[num]],N)
        c=ez((u-.55)/(h-.60)); on(CAR[0],TR(-3.7+2.75*c,-2.0+2.75*c,0)@RZ(40-22*c)@RY(-4*osc(u-h+.05,20,5))@SC_(1.18))
