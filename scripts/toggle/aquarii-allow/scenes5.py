"""Pictures for "should you tap Allow?": the phone as a building with four doors, the app as somebody with a torch."""
exec(open(HERE+POST+'/common.py').read())
X2={'askb','rooms','opened','needs','shut','endask'}; LENS.update(askb=63,rooms=57,opened=57,needs=57,shut=57)
XZ=lambda: (math.radians(90),0,0)
# what the phone asks
def askbox():
    return [B('dlg',(0,-.02,-.10),(1.06,.03,1.12),glow,'',.03),W3('Torch app wants',(0,-.05,.27),.128,dark,'navy'),W3('your contacts',(0,-.05,.11),.128,dark,'navy'),B('ok',(0,-.04,-.17),(.88,.03,.24),blue,'blue',.02),W3('Allow',(0,-.07,-.175),.14,white,''),B('no',(0,-.04,-.47),(.88,.03,.24),glow,'',.02),W3("Don't allow",(0,-.07,-.475),.125,dark,'navy')]
ASK=askbox(); SCR=[B('scr',(0,.02,0),(PW,.02,PH),glow,b=0)]
# the phone as a building
BX,BZ=1.05,2.02
BLD=[B('fr',(BX,.45,BZ),(3.95,.5,4.02),dark,'navy',.12),B('wl',(BX,.18,BZ),(3.62,.08,3.70),glow,'',.03)]
RM=[]
def icon(k,x,z):
    y=-.02
    if k=='CONTACTS': return [cyl('ic',.17,.06,(x,y,z+.24),XZ(),orange,'orange'),B('ic',(x,y,z-.14),(.56,.06,.34),orange,'orange',.12)]
    if k=='PHOTOS': return [B('ic',(x,y,z),(.66,.05,.60),white,'',.02),B('ic',(x,y-.05,z-.12),(.56,.04,.24),orange,'orange',.02),cyl('ic',.08,.05,(x+.14,y-.05,z+.14),XZ(),orange,'orange')]
    if k=='CAMERA': return [B('ic',(x,y,z),(.68,.06,.46),orange,'orange',.05),B('ic',(x-.12,y,z+.27),(.24,.06,.12),orange,'orange',.02),cyl('ic',.16,.06,(x,y-.05,z),XZ(),white)]
    return [B('ic',(x,y,z+.14),(.24,.08,.50),orange,'orange',.11),B('ic',(x,y,z-.22),(.05,.05,.24),dark,'navy',0),B('ic',(x,y,z-.35),(.34,.06,.05),dark,'navy',0)]
for t_,x,z in(('CONTACTS',BX-.88,3.02),('PHOTOS',BX+.88,3.02),('CAMERA',BX-.88,1.22),('MIC',BX+.88,1.22)):
    RM.append(dict(x=x,z=z,back=[B('rb',(x,.10,z-.12),(1.12,.06,1.20),white,'',.01)],lab=[W3(t_,(x,.08,z+.66),.27,dark,'navy')],ic=icon(t_,x,z-.12),door=[B('dr',(x,-.10,z-.12),(1.14,.05,1.22),mid,'',.02),cyl('kn',.06,.05,(x+.38,-.15,z-.12),XZ(),dark,'navy')]))
RALL=lambda k: sum([r[k] for r in RM],[])
# a torch, held or on a page: points along +x, grip at the origin
def torchof(m=dark,cat='navy'):
    return [cyl('tg',.10,.62,(0,0,0),(0,math.radians(90),0),m,cat),cyl('th',.18,.24,(.40,0,0),(0,math.radians(90),0),m,cat)]
def beamof():
    bm=bmesh.new(); v=[bm.verts.new(p) for y_ in(-.02,.02) for p in((.54,y_,.15),(.54,y_,-.15),(.92,y_,-.34),(.92,y_,.34))]; bm.faces.new(v[:4]); bm.faces.new(v[4:][::-1]); [bm.faces.new((v[i],v[i+4],v[(i+1)%4+4],v[(i+1)%4])) for i in range(4)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('beam'); bm.to_mesh(me); me.materials.append(yel); return [reg(link(bpy.data.objects.new('beam',me)),'pale','beam')]
yel=mid; TC=torchof(); BM=beamof(); ARM=armof()
NAMEAPP=[W3('TORCH APP',(-2.35,-1.2,3.05),.32,dark,'navy')]
# two phones side by side: a map, a torch
def pgof(x): return [B('fr',(x,.25,2.05),(2.45,.16,3.7),dark,'navy',.10),B('wl',(x,.14,2.05),(2.2,.08,3.4),glow,'',.03)]
MAP=pgof(-1.45)+[W3('Map',(-1.45,.04,3.38),.40,dark,'navy')]+[B('rd',c,d,mid,'pale',.0) for c,d in(((-1.45,.08,2.45),(2.0,.03,.20)),((-1.45,.08,1.20),(2.0,.03,.20)),((-1.95,.08,1.80),(.20,.03,2.2)),((-.95,.08,1.80),(.20,.03,2.2)))]
TOR=pgof(1.45)+[W3('Torch',(1.45,.04,3.38),.40,dark,'navy')]
def pinof(m,cat): return [cyl('pn',.32,.12,(0,0,.62),XZ(),m,cat),cone_('pc',.27,.62,(0,0,.27),m,cat),cyl('pw',.13,.06,(0,-.09,.62),XZ(),white)]
def cone_(n,r,h,c,m,cat):
    bm=bmesh.new(); v=[bm.verts.new((c[0]+x,c[1]+y_,c[2]+z)) for y_ in(-.05,.05) for x,z in((-r,h*.42),(r,h*.42),(0,-h*.42))]; bm.faces.new(v[:3]); bm.faces.new(v[3:][::-1]); [bm.faces.new((v[i],v[i+3],v[(i+1)%3+3],v[(i+1)%3])) for i in range(3)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(n); bm.to_mesh(me); me.materials.append(m); return reg(link(bpy.data.objects.new(n,me)),cat,n)
P1=pinof(blue,'blue'); P2=pinof(mid,'pale'); XD=[W3('Not needed',(1.45,.04,.98),.30,dark,'navy')]
TIT=[W3('Torch',(0,-.03,PH/2-.135),.17,dark,'navy')]; AB=[B('dlg',(0,0,.05),(1.0,.05,1.05),glow,'',.03),W3('Allow?',(0,-.05,.33),.25,dark,'navy'),B('ok',(0,-.04,.0),(.76,.03,.24),blue,'blue',.02),B('no',(0,-.04,-.30),(.76,.03,.24),white,'',.02)]; BDG=reg(word('SHOP',(0,-.075,2.24),.52,white,(math.pi/2,0,0),ext=.015),'','name')
bpy.context.view_layer.update()
def extra2(n,m):
    for o in MSK: o.hide_render=n!='askb'
    C=m['cat']; hide(ARM+[BDG])
    if not n.startswith('end'): hide(SHOP); hide(NB('pave'),False)
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    V=((-1.6,-13.5,5.0),(0,0,1.95))
    if n=='askb': hide(PHO+ASK+SCR+TIT,False); hide(PHO[5:]); hide(NB('pave')); look((-1.6,-13.5,5.0),(0,0,1.75),.035)
    if n in('rooms','opened','shut'):
        hide(BLD+RALL('back')+RALL('lab')+RALL('ic')+RALL('door')+TC+BM+ARM,False); look(*V); man_(DAY[2][0],-2.55,-1.4,(1,-.25),'fake',1.75,P[1])
        if n=='rooms': hide(NAMEAPP,False)
    if n=='needs': hide(MAP+TOR+P1+P2+XD+TC+BM,False); look(*V)
    if n=='endask': hide(NB('name')); hide([BDG]+AB,False); setg(AB,TR(-3.0,-3.1,1.25)@SC_(2.1)); cam.data.lens=82
def pose2(n,u,t,k,C,rev,W_,show,walk):
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    def torch(x,y,z,a,on=True,s=1.):
        M_=TR(x,y,z)@RY(a)@SC_(s); setg(TC,M_); setg(BM,M_); [setattr(o,'hide_render',not on) for o in BM]; stay(TC+BM)
    def doors(o_):                                              # 0 shut .. 1 open, per room: the door slides up out of the way
        for r,q in zip(RM,o_):
            for o in r['door']: o.matrix_world=TR(r['x']-.57*q,0,0)@mathutils.Matrix.Diagonal((1-.92*q,1,1,1))@TR(-r['x']+0*q,0,0)@BASEM[pi_(o)]
            if q>.04: C[pi_(r['door'][0])]='orange'
            r['door'][1].hide_render=q>.3
            for o in r['ic']: o.hide_render=q<.05
    if n=='askb':
        M_=phone(.755*(1+.028*u))
        for o in ASK+SCR+TIT: o.matrix_world=M_@BASEM[pi_(o)]
        w=.5+.5*math.sin(u*5-1.2)
        for o in ASK[3:5]: o.matrix_world=M_@TR(0,0,-.17)@SC_(1+.07*w)@TR(0,0,.17)@BASEM[pi_(o)]
    if n in('rooms','opened','shut'):
        o=DAY[2][0]; H=(-1.88,-1.75,1.55); a=0
        if n=='rooms':
            c=W_('contacts')-.35; a=-38*ez((u-c)/.4); doors([0]*4); torch(H[0]+.1,H[1]-.1,H[2],a)
            if u>=c+.25: C[pi_(RM[0]['door'][0])]='orange'
        if n=='opened':
            C[pi_(RM[0]['door'][0])]='orange'
            stay(BLD+RALL('back')+RALL('lab')+RALL('door')+[o]+ARM); b=W_('opens')-.15; doors([ez((u-b-i*.38)/.35) for i in range(4)]); a=(-38,-20,-8,8)[max(0,min(3,int((u-b)/.38)))] ; torch(H[0]+.1,H[1]-.1,H[2],a)
        if n=='shut':
            b=W_('take')-.1; qs=[1-ez((u-b-i*.36)/.3) for i in range(4)]; doors(qs); torch(H[0]+.1,H[1]-.1,H[2],0,u<b+1.3)
            for r,q in zip(RM,qs):
                if q<.05: C[pi_(r['door'][0])]='blue'
        reach(ARM,(-2.42,-1.5,1.45),(H[0]-.05,H[1],H[2])); stay(ARM)
    if n=='needs':
        a=W_('location')-.15; z=max(0,1-(u-a)/.28); setg(P1,TR(-.95,-.30,1.24+1.9*z*z)@SC_(.95)); [setattr(o,'hide_render',u<a) for o in P1]; stay(P1)
        torch(1.15,-.25,1.95,-22,True,1.05); b=W_('torch')-.1; z=max(0,1-(u-b)/.25); setg(P2,TR(1.45,-.40,1.62+1.4*z*z)@SC_(.95)); [setattr(o,'hide_render',u<b) for o in P2]; stay(P2)
        for o in TC+BM: o.hide_render=u>=b
        show(XD,W_('doesnt')-.05,.2,.1)
