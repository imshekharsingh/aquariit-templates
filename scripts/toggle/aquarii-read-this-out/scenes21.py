"""The six-digit code from a message, and the key that is cut from it, one tooth for every digit read out."""
exec(open(HERE+POST+'/common.py').read())
import bmesh
X2={'codekey','cut','rest','door','never'}; LENS.update({k:92 for k in X2}); XZ=(math.radians(90),0,0); CODE='482916'; KX=.50
def flat(n,p,y,d,m,cat):                                       # a flat shape from points (x,z), d thick
    bm=bmesh.new(); k=len(p); v=[bm.verts.new((x,y_,z)) for y_ in(y-d/2,y+d/2) for x,z in p]; bm.faces.new(v[:k]); bm.faces.new(v[k:][::-1]); [bm.faces.new((v[i],v[i+k],v[(i+1)%k+k],v[(i+1)%k])) for i in range(k)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(n); bm.to_mesh(me); me.materials.append(m); return reg(link(bpy.data.objects.new(n,me)),cat,n)
# the message: a phone's top with one message on it
DGX=lambda i:(i-2.5)*.415+(.06 if i>2 else -.06); DGZ=-.72
TEL=[B('tf',(0,0,0),(3.16,.16,3.46),dark,'navy',.26),B('ts',(0,-.09,0),(2.90,.04,3.20),glow,'',.16),B('tn',(0,-.12,1.665),(.62,.04,.055),glow,''),B('th',(0,-.12,-1.50),(.95,.03,.05),dark,'navy')]
CAL=[B('cb',(0,-.12,1.02),(2.68,.05,.86),blue,'blue',.14),W3('Your bank?',(0,-.18,1.07),.46,white,''),W3('calling you now',(0,-.18,.74),.25,white,'')]
MSG=[B('mb',(0,-.12,-.47),(2.68,.05,1.78),glow,'navy',.14),B('mc',(0,-.14,-.47),(2.60,.05,1.70),glow,'',.12),W3('Your code:',(0,-.18,.05),.34,dark,'navy')]
DG=[W3(c,(DGX(i),-.18,DGZ),.76,orange,'orange') for i,c in enumerate(CODE)]
# the key: bow on the left, a blade with six places; the digit decides how deep each is cut
def blade(n):
    x0=-.62; top=.17; p=[(-1.0,-.17),(2.55,-.17),(2.72,-.02)]; up=[(x0,top)]
    for i in range(6):
        a=x0+.12+i*KX; h=top-(.07+.025*int(CODE[i])) if i<n else top; up+=[(a,top),(a+.13,h),(a+.34,h),(a+.47,top)]
    return flat('ky',p+[(2.62,top)]+up[::-1]+[(-1.0,top)],0,.12,orange,'orange')
BLD=[blade(n) for n in range(7)]; BOW=[tor('kb',.50,.17,(-1.38,0,0),XZ,orange,'orange'),B('ks',(-.86,0,0),(.24,.16,.50),orange,'orange',.04)]
CHP=[B('ch',(0,0,0),(.24,.14,.16),orange,'orange',.02) for _ in CODE]
DOR=[B('dp',(0,-.05,0),(2.60,.16,3.60),blue,'blue',.05),B('sg',(0,-.18,.95),(2.06,.05,.80),glow,'',.06),W3('Your',(0,-.23,1.11),.36,dark,'navy'),W3('account',(0,-.23,.77),.36,dark,'navy'),cyl('kp',.24,.06,(-.88,-.15,-.25),XZ,glow,''),cyl('kh',.085,.07,(-.88,-.17,-.20),XZ,dark,'navy'),B('kh',(-.88,-.18,-.33),(.075,.05,.22),dark,'navy')]
FRM=[B('fr',(sx*1.44,0,.04),(.22,.30,3.84),dark,'navy',.03) for sx in(-1,1)]+[B('fr',(0,0,1.92),(3.10,.30,.22),dark,'navy',.03)]; HOL=[B('ho',(0,.14,0),(2.70,.04,3.66),dark,'navy')]
CRD=[B('ca',(0,0,0),(2.60,.06,1.52),blue,'blue',.12),B('cs',(0,-.05,.45),(2.60,.03,.30),dark,'navy'),W3('Call your bank:',(-1.12,-.06,.02),.25,white,'','LEFT')]; NUM=[B('nb',(0,-.05,-.40),(2.24,.03,.42),glow,'',.06)]+[B('nd',(x,-.09,-.40),(.13,.03,.07),orange,'orange') for x in(-.93,-.73,-.53,-.33,-.05,.15,.35,.63,.83)]
bpy.context.view_layer.update(); ALX=TEL+CAL+MSG+DG+BLD+BOW+CHP+DOR+FRM+HOL+CRD+NUM; V0=((-.7,-13.5,4.2),(0,0,2.0)); VC=((-.7,-15.6,4.4),(0,0,1.42))
def extra2(n,m):
    for o in MSK: o.hide_render=True
    hide(SHOP); hide(NB('pave')); look(*V0)
def pose2(n,u,t,k,C,rev,W_,show,walk):
    for o in ALX: rev.pop(pi_(o),None); o.hide_render=True
    def on(g,M): setg(g,M); [setattr(o,'hide_render',False) for o in g]
    def cam_(a,b,q): look(Vector(a[0]).lerp(Vector(b[0]),q),Vector(a[1]).lerp(Vector(b[1]),q))
    RZ=lambda a: mathutils.Matrix.Rotation(math.radians(a),4,'Z'); sg=lambda a,f=18,d=5: math.sin((u-a)*f)*math.exp(-d*(u-a)) if u>a else 0
    ring=(t%1.3)<.75; bz=1.3*math.sin(t*38)*ring; sw=-1.2+.7*math.sin(t*1.8)
    if n=='codekey':
        cam_(V0,VC,.45*ez((u-.85)/.40))
        M=TR(.02*math.sin(t*45)*ring,0,1.80)@RY(sw+.35*bz); on(TEL+MSG+DG,M); on(CAL,M@RY(bz)@SC_(1+.02*ring))
    if n in('cut','rest'):
        q=ez(u/.6) if n=='cut' else 1; cam_(V0,VC,.45+.55*q); a0=[W_(w)-.20 for w in('four','eight','two')] if n=='cut' else [-9]*3+[W_('every')+.02,W_('digit')+.05,W_('cuts')-.26]; a0+=[99]*(6-len(a0)); FT=.26; r=ez((u-W_('their')+.02)/.5) if n=='rest' else 0
        M=TR(0,5.0*0,1.80+.68*q+5.5*r*r)@RY(sw+.2*bz)@SC_(1-.08*q); on(TEL+MSG,M); on(CAL,M@RY(bz)@SC_(1+.02*ring))
        nc=sum(u>=a+FT for a in a0); hit=sum(-.07*math.exp(-9*max(0,u-a-FT))*math.cos((u-a-FT)*22)*(u>a+FT) for a in a0); qk=ez((u-W_('four')+.72)/.42) if n=='cut' else 1
        KP=Vector((-1.29+5.5*(1-qk),-.9,.62)).lerp(Vector((-.40,-.9,1.75)),r); SK=1.35+(.98-1.35)*r; MK=TR(KP.x,KP.y,KP.z+hit)@RY(1.2+1.0*math.sin(t*1.5)+(4*sg(W_('their')+.45,12,4) if n=='rest' else 0))@SC_(SK); on([BLD[min(nc,6)]],MK)
        if r>0: on(BOW,MK)
        for i,o in enumerate(DG):
            v=(u-a0[i])/FT
            if v<0: on([o],M@TR(DGX(i),0,DGZ)@SC_(1+.10*max(0,1+(u-a0[i])/.12) if u>a0[i]-.12 else 1)@TR(-DGX(i),0,-DGZ))
            elif v<1:
                A=M@Vector((DGX(i),-.3,DGZ)); E=MK@Vector((-.265+i*KX,-.1,.20)); P_=A.lerp(E,v*v); on([o],TR(*P_)@RY((40 if i%2 else -40)*v)@SC_(.95)@TR(-DGX(i),.18,-DGZ))
            w=u-a0[i]-FT
            if 0<=w<.45: E=MK@Vector((-.265+i*KX,-.25,.15)); on([CHP[i]],TR(E.x+(.9 if i%2 else -.7)*w,E.y,E.z+2.0*w-9*w*w)@RY(500*w))
    if n=='door':
        cam_(VC,((-1.0,-15.0,4.1),(0,0,1.38)),ez(u/.5)); q=ez(u/.42); D0=TR(5.5*(1-q),.3,1.86); z=W_('opens')-.10; op=ez((u-z)/.50); th=(62*op+6*sg(z+.5,10,4))
        on(FRM+HOL,D0); MD=D0@TR(1.30,-.05,0)@RZ(th)@TR(-1.30,.05,0); on(DOR,MD)
        p=ez((u-.30)/.42); tn=min(1,max(0,(u-z+.34)/.22)); tn=tn*tn*(3-2*tn)
        A=Vector((-.40,-.9,1.75)); H_=Vector((-.88,-.16,-.27)); S=.98-.34*p; IN=mathutils.Matrix.Identity(4)
        if p<1: T=TR(*A.lerp((D0@H_)+Vector((-.95,-1.55,0)),p))@RZ(58*p)@RY(1.2+1.0*math.sin(t*1.5)*(1-p))@SC_(S)
        else: g=ez((u-.72)/.16); T=MD@TR(*H_)@TR(-.95*(1-.62*g),-1.55*(1-.62*g),0)@RZ(58)@RX(75*tn)@SC_(S)
        on([BLD[6]]+BOW,T)
    if n=='never':
        look((-.7,-15.6,4.5),(0,0,1.80)); e=ez(u/.30)
        if u<.30: D0=TR(-6*e,.3,1.86); on(FRM+HOL,D0); on(DOR,D0@TR(1.30,-.05,0)@RZ(62*(1-ez(u/.18)))@TR(-1.30,.05,0))
        M=TR(5.5*(1-e),0,1.80)@RY(sw); on(TEL+MSG,M); h=W_('hang')+.24; c=W_('call')-.15; f=W_('never')-.10; y=max(0,u-h)
        if y<.5: on(CAL,M@TR(-9*y*y-.6*y,-.3*(y>0),0)@RY(-25*y+(bz if u<h else 0)))
        v=ez((u-c)/.35)
        if v>0: T=TR(4.5*(1-v),-.35,2.86)@RY(-4+1.2*math.sin(t*2)+4*sg(c+.33,16,6)); on(CRD,T); b=W_('number')-.05; on(NUM,T@TR(0,0,-.40)@SC_(1+.10*math.exp(-5*max(0,u-b))*(u>b)+.015*math.sin(t*5))@TR(0,0,.40))
        for i,o in enumerate(DG): p_=1+.20*math.exp(-6*max(0,u-f-.05*i))*(u>f+.05*i)+.05*math.sin(t*6-i*.9)*(u>f); on([o],M@TR(DGX(i),0,DGZ)@SC_(p_)@TR(-DGX(i),0,-DGZ))
