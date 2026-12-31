"""Still scenes for the picture posts, in the film's own shop. python scenes.py lum|id [names]. Then slides.py inks them and sets the words."""
import sys,os,json,math,random
MODE=sys.argv[1]; WANT=sys.argv[2:]; PEN=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'+'aquarii-busiest-day/'; sys.argv=['x',MODE,'0','1','1']
__file__=PEN+'world.py'; exec(open(PEN+'world.py').read().replace("word('yourwebsite.com',(0,-.075,2.24),.40","word('your website',(0,-.075,2.24),.46").split("s.cycles.use_animated_seed=False")[0])
s.cycles.use_animated_seed=False; s.render.resolution_x,s.render.resolution_y=(540,675) if LUM else (1440,1800); s.render.resolution_percentage=100
if LUM: s.cycles.samples=16
ALL=lambda:list(OB.values()); BASE=[o for o in ALL()]; NB=lambda *n:[o for o in ALL() if NAME[o.pass_index] in n]
def cyl(n,r,h,loc,rot,m,cat=''):
    bpy.ops.mesh.primitive_cylinder_add(vertices=72,radius=r,depth=h,location=loc,rotation=rot); o=bpy.context.object; o.data.materials.append(m); return reg(o,cat,n)
def tor(n,R_,r,loc,rot,m,cat=''):
    bpy.ops.mesh.primitive_torus_add(major_segments=72,minor_segments=16,major_radius=R_,minor_radius=r,location=loc,rotation=rot); o=bpy.context.object; o.data.materials.append(m); return reg(o,cat,n)
def hide(l,h=True):
    for o in l: o.hide_render=h
# a clock on the roof
CL=[cyl('cl',1.0,.16,(0,.25,3.75),(math.radians(80),0,0),frame),cyl('clf',.88,.18,(0,.235,3.75),(math.radians(80),0,0),white)]
def hand(a,L,w,cat,m):
    o=box('h',(0,0,L/2-.06),(w,.05,L),m,.01); o.location=(0,.12,3.75); o.rotation_mode='YXZ'; o.rotation_euler=(math.radians(-10),a,0); return reg(o,cat,'hand')
CL+=[hand(math.radians(0),.72,.07,'',dark),hand(math.radians(118),.52,.09,'orange',orange)]
for k in range(12):
    a=k*math.pi/6; o=box('tk',(0,0,.76),(.05,.05,.13),dark,.0); o.location=(0,.13,3.75); o.rotation_mode='YXZ'; o.rotation_euler=(math.radians(-10),a,0); CL.append(reg(o,'','tick'))
# letters and two trays
def tray(x,w,cat):
    g=[]; y=0
    for c,d in (((x,y,.06),(2.5,1.7,.1)),((x,y-.85,.5),(2.5,.08,1.0)),((x,y+.85,.5),(2.5,.08,1.0)),((x-1.21,y,.5),(.08,1.7,1.0)),((x+1.21,y,.5),(.08,1.7,1.0))): g.append(B('tray',c,d,white))
    g.append(reg(word(w,(x,y-.90,.5),.62,blue if cat=='blue' else orange,(math.pi/2,0,0),ext=.02),cat,'trayw')); return g
def letter(x,y,z,rx,rz,cat=''):
    g=[]; M_4=mathutils.Matrix.Translation((x,y,z))@mathutils.Matrix.Rotation(rz,4,'Z')@mathutils.Matrix.Rotation(rx,4,'X')
    for c,d,ry in (((0,0,0),(1.15,.05,.76),0),((-.27,-.035,.17),(.66,.02,.03),math.radians(33)),((.27,-.035,.17),(.66,.02,.03),math.radians(-33))):
        o=box('let',(0,0,0),d,white if d[1]>.03 else dark,.0); o.matrix_world=M_4@mathutils.Matrix.Translation(c)@mathutils.Matrix.Rotation(ry,4,'Y'); g.append(reg(o,cat if d[1]>.03 else '','letter'))
    return g
MAIL=tray(-1.55,'SPAM','orange')+tray(1.55,'INBOX','blue'); rm=random.Random(4)
for i in range(9): MAIL+=letter(-1.55+rm.uniform(-.55,.55),-.55+i*.14,1.02+rm.uniform(-.1,.22),math.radians(-14+rm.uniform(-6,6)),rm.uniform(-.28,.28),'pale' if i%3 else '')
MAIL+=letter(1.6,.1,.95,math.radians(-12),.1,'pale')
MAG=[tor('mg',1.0,.09,(1.1,5.4,3.2),(math.radians(35),0,0),blue,'blue')]
o=box('mh',(0,0,-1.75),(.2,.2,1.5),blue,.05); o.location=(1.1,5.4,3.2); o.rotation_euler=(math.radians(35-90),0,0); 
T=mathutils.Matrix.Translation; o.matrix_world=T((1.1,5.4,3.2))@mathutils.Matrix.Rotation(math.radians(35),4,'X')@mathutils.Matrix.Rotation(math.radians(-140),4,'Z')@mathutils.Matrix.Rotation(math.radians(90),4,'X'); MAG.append(reg(o,'blue','mh'))
# big single things: letters, a seal, a padlock, a calendar, a gate, more copies, a hundred people
def big(x,y,z,k,rz,cat):
    g=[]; M_4=mathutils.Matrix.Translation((x,y,z))@mathutils.Matrix.Rotation(rz,4,'Z')@mathutils.Matrix.Rotation(math.radians(-14),4,'X')
    def add(c,d,ry,m,ct):
        o=box('L',(0,0,0),tuple(v*k for v in d),m,.0); o.matrix_world=M_4@mathutils.Matrix.Translation(tuple(v*k for v in c))@mathutils.Matrix.Rotation(ry,4,'Y'); g.append(reg(o,ct,'big')); return o
    add((0,0,0),(1.5,.06,.98),0,white,cat); add((-.36,-.045,.22),(.86,.02,.025),math.radians(33),dark,''); add((.36,-.045,.22),(.86,.02,.025),math.radians(-33),dark,''); return g,M_4,add
BL1,_m,_a=big(0,0,1.7,2.9,.10,'pale'); BL2,_m,_a=big(0,0,1.7,2.9,.10,'pale')
_s=cyl('seal',.62,.14,(0,0,0),(0,0,0),blue,'blue'); _s.matrix_world=_m@mathutils.Matrix.Translation((0,-.17,-.12))@mathutils.Matrix.Rotation(math.radians(90),4,'X'); BL2.append(_s)
for c_,d_,a_ in (((-.065,-.10,-.075),(.12,.03,.04),40),((.045,-.10,-.035),(.24,.03,.04),-48)): BL2.append(_a(c_,d_,math.radians(a_),white,''))
QM=[reg(word('?',(0,0,0),1.5,orange,(0,0,0),ext=.03),'orange','q')]; QM[0].matrix_world=_m@mathutils.Matrix.Translation((0,-.16,-.45))@mathutils.Matrix.Rotation(math.radians(90),4,'X')
LOCK=[B('lockb',(0,-.2,1.05),(2.5,.9,2.1),blue,'blue',.12),cyl('key',.24,.1,(0,-.68,1.2),(math.radians(90),0,0),dark),B('keyb',(0,-.68,.86),(.18,.1,.5),dark)]
def arch(n,R_,r,z0,cat,m):
    cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=6; sp=cu.splines.new('POLY'); P_=[(-R_,0,2.0)]+[(-R_*math.cos(a*math.pi/24),0,z0+R_*math.sin(a*math.pi/24)) for a in range(25)]+[(R_,0,2.0)]; sp.points.add(len(P_)-1)
    for q_,p_ in zip(sp.points,P_): q_.co=(p_[0],-.2,p_[2],1)
    cu.materials.append(m); return reg(link(bpy.data.objects.new(n,cu)),cat,n)
LOCK.append(arch('shackle',.78,.17,2.7,'',mid))
CALN=[B('cal',(0,0,1.75),(3.4,.16,3.1),white),B('calh',(0,-.06,3.02),(3.4,.14,.62),blue,'blue')]
for x_ in(-.95,.95): CALN.append(B('ring',(x_,-.12,3.38),(.14,.2,.42),dark))
for i_ in range(5):
    for j_ in range(4): CALN.append(B('day',(-1.28+i_*.64,-.10,2.32-j_*.56),(.44,.03,.36),orange if (i_,j_)==(3,2) else mid,'orange' if (i_,j_)==(3,2) else '',.0))
CALN.append(tor('circ',.46,.045,(.64,-.16,1.2),(math.radians(90),0,0),dark))
GATE=[B('gpost',(x_,-2.2,1.05),(.16,.16,2.1),blue,'blue') for x_ in(-.75,.75)]+[B('gtop',(0,-2.2,2.2),(1.9,.2,.34),blue,'blue')]
for sg_ in(-1,1): GATE+=[B('gf',(sg_*2.35,-2.2,z_),(3.0,.07,.09),frame) for z_ in(.35,.8)]+[B('gs',(sg_*(1.3+k_*1.25),-2.2,.5),(.09,.09,1.0),frame) for k_ in range(3)]
def stand(x,y):
    g=[B('leg',(x+dx,y,.45),(.06,.06,.9),frame,b=.01) for dx in(-.5,.5)]+[B('page',(x,y,1.55),(1.62,.08,1.5),white),B('bar_',(x,y-.05,2.19),(1.62,.05,.22),mid,b=.01),B('pic',(x-.36,y-.05,1.62),(.66,.03,.72),mid,b=.01),B('btn',(x+.42,y-.05,1.36),(.56,.03,.2),orange,'orange',.01)]
    for i,w in enumerate((.56,.46,.36)): g.append(B('txt',(x+.14+w/2,y-.05,1.92-i*.14),(w,.03,.05),dark,b=0))
    return g
FARC=stand(-2.6,-9.6)+stand(1.75,-10.6)+stand(-.2,-6.6)
MAIL2=tray(-1.55,'SPAM','orange')+tray(1.55,'INBOX','blue')
for i in range(9): MAIL2+=letter(1.55+rm.uniform(-.55,.55),-.55+i*.14,1.02+rm.uniform(-.1,.22),math.radians(-14+rm.uniform(-6,6)),rm.uniform(-.28,.28),'pale' if i%3 else '')
BIGC=[cyl('bc',1.75,.3,(.35,0,1.95),(math.radians(90),0,0),frame),cyl('bcf',1.55,.34,(.35,0,1.95),(math.radians(90),0,0),white)]
for a_,L_h,w_,ct_,m_ in ((0,1.2,.12,'',dark),(118,.95,.14,'orange',orange)):
    o=box('bh',(0,0,L_h/2-.1),(w_,.06,L_h),m_,.01); o.location=(.35,-.21,1.95); o.rotation_euler=(0,math.radians(a_),0); BIGC.append(reg(o,ct_,'bh'))
for k in range(12):
    o=box('bt',(0,0,1.35),(.09,.06,.22),dark,.0); o.location=(.35,-.19,1.95); o.rotation_euler=(0,k*math.pi/6,0); BIGC.append(reg(o,'','bt'))
CROWD=[m for m in MEN]; NEW=[o for o in ALL() if o not in BASE]
def put(o,p,d,k=1.,me=None): o.hide_render=False; o.location=(p[0],p[1],0); o.rotation_euler=(0,0,math.atan2(d[1],d[0])+math.pi/2); o.scale=(k,)*3; o.data=me or o.data
LENS=dict(copies=54,till=50,racks=50,racksok=50,road=44,near=44,clock=55,hundred=50,fakeline=50,gate=54,unsigned=60,signed=60,mailgood=53,lock=58,cal=56,end=74,check=50,mail=53); NOW=''
def look(pos,tgt,sh=.0):
    cam.location=pos; cam.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); cam.data.shift_y=sh; cam.data.lens=LENS.get('end' if NOW.startswith('end') else NOW,57)
SHOP=NB('roof','side','backw','fascia','post','sill','pane','door','bar','awn','name','rail','floor','roof')
def scene(n):
    global NOW; NOW=n
    hide(ALL()); hide([sheet]+NB('pave'),False); C={k:v for k,v in CAT.items() if v and not v.startswith(('led','wire'))}; F=((-5.2,-15.5,6.6),(.1,-.3,1.75))
    if n not in('mail','mailgood','unsigned','signed','lock','cal','clock','hundred'): hide(SHOP,False)
    if n in('open','end') or n.startswith('end'):
        OPN.hide_render=False; hide(NB('door','bar')); W_=[(-.1,-.6,0,1,1),(.35,-1.9,0,1,0),(-1.9,-2.3,.8,1,0),(1.9,-1.8,-1,.7,1),(-.6,-3.6,.2,1,0),(2.9,-3.3,-1,1,0),(-3.0,-3.9,1,1,1)]
        pool=[o for o,i in DAY]; 
        for i,(x,y,dx,dy,oo) in enumerate(W_): put(pool[i],(x,y),(dx,dy),1.,(WO if oo else WK)[i%4]); C[pool[i].pass_index]='orange' if oo else 'pale'
        if n=='endstay': hide(COP,False)
        if n=='endfast': hide(OPN if isinstance(OPN,list) else [OPN]); hide(NB('rail')); hide(CL,False)
        if n=='endfake': hide(GATE,False)
        if n=='endmail':
            hide(BL2,False)
            for o in set(BL2): o.matrix_world=mathutils.Matrix.Translation((-3.5,-2.9,.3))@mathutils.Matrix.Scale(.72,4)@o.matrix_world
        if n=='endcheck':
            hide(MAG,False)
            for o in MAG: o.matrix_world=mathutils.Matrix.Translation((-.2,-6.6,-1.2))@o.matrix_world
        look(*F,.035) if n=='open' else look((-9,-28,11.5),(.2,0,1.6),.07)
    if n=='down':
        DWN.hide_render=False
        for m in MEN: put(m['o'],m['e'],-m['e']+Vector((0,.2)),m['k'],m['st'])
        look(*F,.035)
    if n=='slow':
        hide(CL,False); hide(NB('rail')); j=0
        for i,(x,y) in enumerate(((0,-.75),(.1,-1.5),(-.05,-2.25),(.12,-3.0),(.0,-3.75),(.1,-4.5))): 
            o=DAY[i][0]; put(o,(x,y),(0,1) if i%2 else (.35,1),1.,P[i%4] if i not in(1,4) else O[0]); C[o.pass_index]='orange' if i in(1,4) else 'pale'
        look((-5.2,-15.5,6.6),(.1,-.3,2.1),.05)
    if n=='fake':
        OPN.hide_render=False; q=[m for m in MEN if m['e'].y>-3.6 and abs(m['e'].x)<3.2]
        for i,m in enumerate(MEN):
            if m in q: put(m['o'],m['e'],-m['e']+Vector((0,.2)),m['k'],P[0]); C[m['o'].pass_index]='fake'
        for i,(x,y) in enumerate(((-3.2,-4.6),(-1.2,-5.1),(1.6,-4.7))): put(QUE[i],(x,y),(-x*.3,1),1.05,O[i%2])
        look(*F,.035)
    if n=='mail':
        hide(MAIL,False); hide(NB('pave')); look((-3.2,-10.5,5.6),(0,0,.75),.03)
    if n=='check':
        hide(ROOF+NB('rail','door','bar')); hide(TILL,False); hide(COP,False)
        for g in RK+LED: hide(g,False)
        hide(W0+W[0]+W[1]+[SW],False); hide(MAG,False); put(OWN,(-.6,5.6),(.4,-1),1.06,OW[1]); OWN.location.z=.06
        for k,v in CAT.items():
            if v=='led0' or v=='wire0': C[k]='blue'
            if v=='led1': C[k]='orange'
        look((-6.6,-13.5,17.5),(-.1,2.6,.4),.085)
    blue_=lambda m: [C.__setitem__(k,'blue') for k,v in CAT.items() if v in(f'led{m}',f'wire{m}')]
    if n=='copies':
        OPN.hide_render=False; hide(COP,False); hide(NB('door','bar'))
        for m in MEN:
            if m['g'] and not m['cat']: g=m['g']; put(m['o'],g,Vector((1.72 if g.x>0 else -1.72,-1.5))-g,m['k'],m['st']); C[m['o'].pass_index]='pale'
            else: C.pop(m['o'].pass_index,None)
        for i in range(9): put(QUE[i],(.03*math.sin(i*9),-1.2-i*.62),(0,1),1.,WO[i%4]); C[QUE[i].pass_index]='orange'
        look(*F,.035)
    if n in('till','fakeline'):
        hide(ROOF+NB('rail')); hide(TILL+ROPE,False); put(OWN,(.95,4.72),(-.35,-1),1.06,OW[1])
        SL=[(-.45,3.62),(-.88,3.62),(-1.31,3.62),(-1.74,3.62),(-1.75,3.20),(-1.75,2.80),(-1.75,2.20),(-1.75,1.6)]
        for i,p in enumerate(SL): put(QUE[i],p,(1,.1) if i<4 else (0,1),1.,O[i%2] if n=='till' or i==9 else P[0]); C[QUE[i].pass_index]='orange' if n=='till' or i==9 else 'fake'
        put(QUE[9],(.35,2.2) if n=='till' else (.1,1.9),(-.1,-1) if n=='till' else (-.6,1),1.,WO[0]); C[QUE[9].pass_index]='orange'
        look((-4.4,-5.2,9.6),(-.3,3.4,.75),.03)
    if n in('racks','racksok'):
        hide(ROOF+NB('rail','fascia','awn','name')); 
        for g in RK+LED: hide(g,False)
        hide(W0+W[0]+W[1]+[SW],False); put(OWN,(0,6.0) if n=='racksok' else (0,6.9),(-.2,-1),1.06,OW[1]); blue_(1)
        if n=='racks': hide(X,False)
        else: blue_(0)
        look((-3.0,-2.6,9.0),(0,6.5,.85),.0)
    if n in('road','near'):
        OPN.hide_render=False; W_=[(-1.7,-10.9,1,1),(1.5,-11.6,-.3,1),(.5,-8.9,0,1),(-2.2,-8.0,.5,1),(2.6,-8.4,-.4,1)] if n=='road' else [(-2.2,-10.8,-.2,1),(-3.1,-11.0,.3,1),(1.4,-11.9,.1,1),(2.2,-11.8,-.4,1),(-.4,-7.9,.1,1),(.4,-7.8,-.3,1)]
        for i,(x,y,a,b) in enumerate(W_): o=DAY[i][0]; put(o,(x,y),(a,b),1.,(P+O)[i%4]); C[o.pass_index]='orange' if i in(1,4) else 'pale'
        for i in(1,4): DAY[i][0].data=O[0]
        if n=='near': hide(FARC,False)
        look((-3.4,-21.5,7.2),(.0,-4.2,1.2),.05)
    if n=='clock':
        hide(BIGC,False); o=DAY[0][0]; put(o,(-2.3,-.6),(1,-.25),1.5,P[0]); C[o.pass_index]='pale'; look((-4.2,-13,5.0),(-.4,0,1.85),.03)
    if n=='hundred':
        rr=random.Random(8); bad=set(rr.sample(range(100),40)); hide(NB('pave'))
        for i in range(100):
            o=MEN[i]['o']; put(o,((i%10-4.5)*.62,(i//10-4.5)*.78),(-.35,-1),1.,P[0] if i in bad else P[i%4]); C[o.pass_index]='fake' if i in bad else 'pale'
        look((-5.0,-13.5,11.5),(0,0,.4),.02)
    if n=='gate':
        OPN.hide_render=False; hide(GATE,False); hide(NB('door','bar')); q=[m for m in MEN if -4.7<m['e'].y<-2.75 and (m['e'].x<-.65)]
        for m in MEN: C.pop(m['o'].pass_index,None)
        for m in q: put(m['o'],m['e'],(-m['e'].x*.6,1),m['k'],P[0]); C[m['o'].pass_index]='fake'
        for i,(x,y,oo) in enumerate(((0,-.9,1),(.05,-2.2,0),(.1,-3.2,1),(.5,-4.1,0),(1.1,-4.9,1))): o=DAY[i][0]; put(o,(x,y),(-x*.3,1),1.,(WO if oo else WK)[i%4]); C[o.pass_index]='orange' if oo else 'pale'
        look(*F,.035)
    if n in('unsigned','signed'):
        hide(NB('pave')); hide(BL1+QM if n=='unsigned' else BL2,False); look((-2.6,-12.5,4.2),(0,0,1.65),.0)
    if n=='mailgood': hide(MAIL2,False); hide(NB('pave')); look((-3.2,-10.5,5.6),(0,0,.75),.03)
    if n=='lock': hide(LOCK,False); look((-4.2,-13,5.4),(0,0,1.75),.02)
    if n=='cal': hide(CALN,False); look((-4.2,-13,5.0),(0,0,1.75),.02)
    bpy.context.view_layer.update(); return dict(t=0,cat=C,rev={},pave=[o.pass_index for o in FL],sheet=sheet.pass_index,clean=[k for k,v in NAME.items() if v in('name','TILLw','copyw','trayw')])
os.makedirs(os.environ['BL_OUT']+f'/ps/{MODE}',exist_ok=True)
for n in WANT or ['open','down','slow','fake','mail','check','end']:
    meta=scene(n); s.render.filepath=os.environ['BL_OUT']+f'/ps/{MODE}/{n}.png'; bpy.ops.render.render(write_still=True)
    if not LUM: json.dump(meta,open(os.environ['BL_OUT']+f'/ps/id/{n}.json','w'))
