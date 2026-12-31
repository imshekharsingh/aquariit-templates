"""Pictures for "one password in two places"."""
exec(open(HERE+POST+'/common.py').read())
X2={'signin','twodoors','leak','tryall','each','ring','enddoor'}; LENS.update(signin=63,twodoors=57,leak=57,tryall=57,each=57,ring=57)
def house(x,name,w=2.0,bank=False):
    g=[B('hb',(x,.6,1.35),(w,1.2,2.7),white,b=.02),B('hr',(x,.55,2.76),(w+.24,1.4,.12),frame,b=.01),B('hs',(x,-.06,2.30),(w-.12,.10,.56),frame,b=.01),W3(name,(x,-.13,2.29),min(.50,(w-.3)/len(name)*1.42),white,'')]
    d=[B('hd',(x,-.03,.86),(.92,.08,1.72),mid,'',.02)]; k=[cyl('hk2',.10,.05,(x+.26,-.10,.92),(math.radians(90),0,0),dark),B('hk3',(x+.26,-.10,.78),(.07,.05,.17),dark,b=0)]
    if bank:
        g+=[B('col',(x+sx*(w/2-.14),-.22,1.0),(.17,.17,2.0),white,b=.03) for sx in(-1,1)]
        bm=bmesh.new(); v=[bm.verts.new(p) for y_ in(-.1,1.25) for p in((x-w/2-.12,y_,2.83),(x+w/2+.12,y_,2.83),(x,y_,3.5))]; bm.faces.new(v[:3]); bm.faces.new(v[3:][::-1]); [bm.faces.new((v[i],v[i+3],v[(i+1)%3+3],v[(i+1)%3])) for i in range(3)]
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('ped'); bm.to_mesh(me); me.materials.append(white); g.append(reg(link(bpy.data.objects.new('ped',me)),'','ped'))
    return dict(all=g+d+k,door=d[0],hole=k,x=x)
HP,HB=house(-1.75,'PIZZA',2.3),house(1.75,'BANK',2.3,True)
RX4=(-2.70,-.90,.90,2.70); R4=[house(x,t_,1.62,t_=='BANK') for x,t_ in zip(RX4,('SHOP','PHOTOS','BANK','GAMES'))]
KB=key(blue,'blue'); KO=key(orange,'orange'); K4=[key(m,c) for m,c in((blue,'blue'),(orange,'orange'),(dark,'navy'),(mid,'pale'))]
SGN=[W3('Password',(-.36,-.03,.33),.115,dark,'navy','LEFT'),B('pf',(0,-.01,.10),(.80,.02,.20),glow,b=0)]+[cyl('pd',.026,.02,(-.30+i*.085,-.04,.10),(math.radians(90),0,0),dark,'navy') for i in range(6)]+[B('pbt',(0,-.02,-.26),(.80,.03,.22),blue,'blue',.02),W3('Sign in',(0,-.05,-.265),.115,white,'')]
SCR=[B('scr',(0,.02,0),(PW,.02,PH),glow,b=0)]
SAFE=[B('sf',(1.35,.2,1.95),(2.3,.16,3.8),dark,'navy',.10),B('sfm',(1.35,.10,1.95),(2.06,.08,3.5),glow,'',.03)]; WPM=[W3('Password',(1.35,.03,3.22),.40,dark,'navy'),W3('manager',(1.35,.03,2.88),.40,dark,'navy')]
ROW=[B('rw',(1.35,.05,2.40-i*.56),(1.76,.05,.46),white,'',.03) for i in range(4)]+[B('ink',(1.75,.01,2.40-i*.56),(.66,.03,.05),dark,b=0) for i in range(4)]; ARM=armof(); BDG=reg(word('SHOP',(0,-.075,2.24),.52,white,(math.pi/2,0,0),ext=.015),'','name')
XD=[]
for a_ in(48,-48): o=box('xd',(0,0,0),(.20,.06,2.0),orange,.01); o.matrix_world=TR(-1.75,-.22,.95)@RY(a_); XD.append(reg(o,'orange','xl'))
bpy.context.view_layer.update()
SMK=lambda k_: SC_(k_)
def extra2(n,m):
    for o in MSK: o.hide_render=n!='signin'
    hide(ARM+[BDG]); C=m['cat']; hide(SHOP) if not n.startswith('end') else None
    if not n.startswith('end'): hide(NB('pave'),False)
    def man_(o,x,y,d,cat,k=1.45,me=None): put(o,(x,y),d,k,me); C[pi_(o)]=cat
    V=((-1.6,-13.5,5.0),(0,0,1.75))
    if n=='signin': hide(PHO+SGN+SCR,False); hide(NB('pave')); look((-1.6,-13.5,5.0),(0,0,1.75),.035)
    if n in('twodoors','leak'):
        hide(HP['all']+HB['all']+KB,False); look(*V)
        if n=='twodoors': man_(DAY[0][0],-2.95,-2.0,(.6,1),'pale',1.6,P[1])
        if n=='leak': hide(XD,False); man_(DAY[2][0],-.10,-1.9,(-1,.35),'fake',1.7,P[1])
    if n in('tryall','each'):
        for h in R4: hide(h['all'],False)
        look((-1.6,-13.5,5.0),(0,0,1.75))
        if n=='tryall': hide(KB,False); man_(DAY[2][0],RX4[0]-.55,-1.4,(1,.3),'fake',1.6,P[1])
        else: [hide(g,False) for g in K4]
    if n=='ring': hide(SAFE+WPM+ROW,False); [hide(g,False) for g in K4]; man_(DAY[0][0],-2.2,-.8,(1,-.2),'pale',2.1,P[1]); look((-1.6,-13.5,5.2),(0,0,1.9))
    if n=='enddoor': hide(NB('name')); hide([BDG],False); hide(KB,False); setg(KB,TR(-3.1,-3.1,2.35)@SC_(1.25)); cam.data.lens=82
def pose2(n,u,t,k,C,rev,W_,show,walk):
    global ST_END; ST_END=SC[k]['to']-SC[k]['from']
    def stay(l):
        for o in l: rev.pop(pi_(o),None)
    def ky(g,p,s_=.62,a=0): setg(g,TR(*p)@RY(a)@SC_(s_)); stay(g)
    lay=lambda A,E,q,h=.7: (lambda p: (p.x,p.y,p.z+h*4*q*(1-q)))(Vector(A).lerp(Vector(E),q))
    if n=='signin':
        M_=phone(.755*(1+.028*u)); 
        for o in SGN+SCR: o.matrix_world=M_@BASEM[pi_(o)]
        for i,o in enumerate(SGN[2:8]): o.hide_render=u<.05+i*.11 and u>.001
    if n=='twodoors':
        b=W_('bank')-.45; a=W_('pizza')-.35; A=(-.1,-1.2,3.9); D1=(-1.49,-.75,1.78); D2=(2.01,-.75,1.78)
        ky(KB,lay(A,D1,ez((u-a+.35)/.5),.1) if u<b else lay(D1,D2,ez((u-b)/.5),.9))
        if u>=a+.15: C[pi_(HP['door'])]='blue'
        if u>=b+.5: C[pi_(HB['door'])]='blue'
    if n=='leak':
        stay(HP['all']+HB['all']); a=W_('broken')-.05; show(XD,a,.2,.12); b=W_('password')-.05; K0=Vector((-1.49,-.75,1.78)); K1=Vector((-1.0,-2.3,2.35)); q=ez((u-b)/.6); kp=lay(K0,K1,q,.12); ky(KB,kp,.62,.18*math.sin(q*3.1)); r_=ez((u-b+.45)/.4); hd=Vector((-.55,-2.1,1.35)).lerp(Vector((-1.30,-.95,1.86)),r_) if u<b else Vector(kp)+Vector((.19*(1-.6*q),-.2,.08*(1-q)))
        if u>=b-.45: reach(ARM,(-.27,-1.95,1.42),hd); stay(ARM)
        if u<a: C[pi_(HP['door'])]='blue'
        else: C[pi_(HP['door'])]='orange'
        C[pi_(HB['door'])]='blue'; o=DAY[2][0]; w=W_('into')-.2; o.hide_render=u<w; rev[pi_(o)]=ez((u-w)/.35)
    if n=='tryall':
        a=W_('they')-.1; st=max(.35,(ST_END-a-.35)/4); xs=[x-(1.05 if x>2 else .55) for x in RX4]; q=max(0,(u-a)/st); i=min(3,int(q)); f=ez(min(1,(q-i)/.45)) if i else 1; x=xs[i]+(0 if not i else -(xs[i]-xs[i-1])*(1-f)); mv=i and (q-i)<.45
        o=DAY[2][0]; put(o,(x,-1.5),(1,.2) if mv else (.35,1),1.6,step(WK,t,0) if mv else P[1]); ky(KB,(x+.80,-1.75,1.85),.5,.15*math.sin(t*9)); reach(ARM,(x+.14,-1.6,1.32),(x+.78,-1.92,1.82)); stay(ARM)
        for j,h in enumerate(R4):
            if u>a+j*st+.45*st+.1: C[pi_(h['door'])]='orange'
    if n=='each':
        stay(sum([h['all'] for h in R4],[])); a=W_('give')-.1
        for j,(g,h) in enumerate(zip(K4,R4)):
            b=a+j*.22; z=max(0,1-(u-b)/.28); ky(g,(h['x']+.0,-.8,1.75+1.6*z*z),.62)
            for o in g: o.hide_render=u<b
            if u>=b+.25: C[pi_(h['door'])]=''
    if n=='ring':
        a=W_('app')-.1
        for j,g in enumerate(K4):
            b=a+j*.28; q=ez((u-b)/.6); p=lay((-2.35+.44*j,-1.3,3.75+.12*(j%2)+.05*math.sin(t*3+j)),(.70,-.12,2.40-j*.56),q,.35); setg(g,TR(*p)@RY(-90*q+.12*math.sin(t*3+j)*(1-q))@SC_(.58-.37*q)); stay(g)
