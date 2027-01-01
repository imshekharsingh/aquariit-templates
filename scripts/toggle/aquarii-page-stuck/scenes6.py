"""Pictures for "why is this page so slow?": photos too big for the phone they are sent to."""
exec(open(HERE+POST+'/common.py').read())
X2={'slowpg','queue','toobig','shrink','readers'}; LENS.update(slowpg=62,readers=62,queue=62,toobig=57,shrink=62)
XZ=(math.radians(90),0,0)
def tri(n,p,y,m,cat):                                          # a flat shape from points (x,z)
    bm=bmesh.new(); k=len(p); v=[bm.verts.new((x,y_,z)) for y_ in(y-.02,y+.02) for x,z in p]; bm.faces.new(v[:k]); bm.faces.new(v[k:][::-1]); [bm.faces.new((v[i],v[i+k],v[(i+1)%k+k],v[(i+1)%k])) for i in range(k)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(n); bm.to_mesh(me); me.materials.append(m); return reg(link(bpy.data.objects.new(n,me)),cat,n)
def photo(sky=mid,sc='pale',hill=orange,hc='orange'):          # 2.4 wide, 1.9 high, standing on z 0
    return [B('pf',(0,0,.95),(2.4,.10,1.9),glow,'',.02),B('ps',(0,-.06,.95),(2.16,.04,1.66),sky,sc,.0),tri('ph',[(-1.08,.12),(-.35,1.12),(.05,.62),(.45,.98),(1.08,.12)],-.10,hill,hc),cyl('su',.17,.05,(.62,-.10,1.42),XZ,glow)]
PIC=[photo() if i%2==0 else photo(hill=blue,hc='blue') for i in range(5)]
SPN=[cyl('sp',.036,.02,(.23*math.sin(i*math.pi/4),-.03,.23*math.cos(i*math.pi/4)),XZ,dark,'navy') for i in range(8)]
# a phone that stands on the ground; the photos have to go in on the left
def stand(x,w,h): return [B('fr',(x,.20,h/2),(w,.18,h),dark,'navy',.10),B('wl',(x,.08,h/2),(w-.24,.06,h-.30),glow,'',.03)]
QX,QW,QH=.35,2.35,3.95; DOOR=stand(QX,QW,QH); SML=stand(1.95,1.15,2.05); SMP=photo()
FUL=[B('tx',(QX-.90+w_/2,.03,z),(w_,.03,.09),dark,'',.0) for w_,z in((1.8,1.98),(1.35,1.78))]+[B('bt',(QX,.02,.40),(1.8,.05,.32),blue,'blue',.03)]; SLT=[B('sl',(QX,.04,z),(1.85,.03,h),glow,'',.0) for z,h in((2.93,1.45),(1.12,.88))]
BDG=reg(word('SHOP',(0,-.075,2.24),.52,white,(math.pi/2,0,0),ext=.015),'','name')
bpy.context.view_layer.update()
PY=-.30
def extra2(n,m):
    for o in MSK: o.hide_render=True
    C=m['cat']; hide([BDG]); hide(SHOP); hide(NB('pave'),False)
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    V=((-1.2,-13.5,5.0),(.45,0,1.9))
    if n in('slowpg','queue','shrink','readers'): hide(DOOR,False); look(*V)
    if n in('slowpg','queue','shrink'): hide(SPN,False); man_(DAY[0][0],2.45,-.9,(-1,.35),'pale',2.0,P[1])
    if n=='queue': [hide(g,False) for g in PIC[:3]]
    if n=='toobig': hide(PIC[0]+SML+SMP,False); look((-1.6,-13.5,5.0),(0,0,1.85))
    if n=='shrink': hide(FUL+SLT+PIC[0]+PIC[1],False)
    if n=='readers':
        hide(FUL+SLT+PIC[0]+PIC[1],False)
        for i,(x,y,c,d) in enumerate(((2.05,-.9,0,(-1,.4)),(-1.6,-.8,1,(1,.35)),(2.72,-.1,1,(-1,.3)))): man_(DAY[i][0],x,y,d,'orange' if c else 'pale',(2.0,1.95,2.05,1.9)[i],(O if c else P)[1 if i<2 else 0])
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    def spin(M_):
        for i,o in enumerate(SPN): d=(i-int(t*8))%8; o.matrix_world=M_@BASEM[pi_(o)]@SC_(.6+.75*(d/7)); C[pi_(o)]='navy' if d>3 else 'pale'
    TOP=lambda g,f=1.: setg(g,TR(QX,-.02,2.24)@SC_(.70*f))
    LOW=lambda g,dz=0: setg(g,TR(QX,-.02,.70+dz)@SC_(.44))
    def tap(o):                                                # waiting: a foot that taps, a small impatient sway
        o.data=P[0]; o.location.z=.05*abs(math.sin(t*8)); o.rotation_euler.y=math.radians(2.2)*math.sin(t*4)
    if n=='slowpg': spin(TR(QX,-.05,2.05)@SC_(2.1)); tap(DAY[0][0])
    if n=='queue':
        stay(DOOR+SPN+SLT+[DAY[0][0]]); q=ez(u/.8); spin(TR(QX,-.05,2.05)@SC_(2.1)); tap(DAY[0][0]); T0=Vector((.45,0,1.9)); T1=Vector((-.45,0,1.9)); b=W_('often')-.45
        r=ez((u-b)/.8); c0=cam.location.copy(); cam.location=c0+Vector((-.6*r,0,0))
        for i,g in enumerate(PIC[:3]):
            z=ez((u-b-i*.16)/.6); e=W_('photos')+.1; push=.10*abs(math.sin((u-e)*7+i*.5)) if u>e else 0; setg(g,TR(-2.05-.75*i-(1-z)*4.5+push,-.95+.3*i,.05)@SC_(1.22)); stay(g); [setattr(o,'hide_render',u<b) for o in g]
    if n=='toobig':
        q=ez((u-.05)/.7); setg(PIC[0],TR(-.55,.35,.05)@SC_(1.95*(.75+.25*q))); setg(SMP,TR(1.95,-.02,.62)@SC_(.375)); stay(PIC[0])
    if n=='shrink':
        a=W_('send')-.1; q=ez((u-a)/.7); A=Vector((-1.75,-.8,.05)); E=Vector((QX,-.02,2.24)); setg(PIC[0],TR(*A.lerp(E,ez((u-a-.35)/.6)))@SC_(1.2-.50*q)); stay(PIC[0])
        dn=a+1.0; o=DAY[0][0]; f=W_('now')-.1
        for x in SPN: x.hide_render=u>=dn
        if u<dn: spin(TR(QX,-.05,2.05)@SC_(2.1)); tap(o)
        c=W_('rest')-.1; g=PIC[1]; r=ez((u-c)/.55); LOW(g,-.0); setg(g,TR(-1.9-1.6*(1-min(1,r*2)),-.8,.05)@SC_(.8)) if r<.5 else setg(g,TR(*Vector((-1.9,-.8,.05)).lerp(Vector((QX,-.02,.70)),2*r-1))@SC_(.8-.36*(2*r-1))); [setattr(x,'hide_render',u<c) for x in g]; stay(g)
        show(FUL+SLT,dn,.2,.05)
        if u>=f: L=min(u-f,3.); walk(o,[Vector((2.45,-.9)),Vector((5.2,-1.7))],min(L*1.25,2.8),0,WK); o.scale=(2.,)*3
    if n=='readers':
        stay(DOOR+SLT+FUL+PIC[0]+PIC[1]); TOP(PIC[0]); LOW(PIC[1])
        for i in range(3): o=DAY[i][0]; o.rotation_euler.y=math.radians(1.2)*math.sin(t*2.2+i)
