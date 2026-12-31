"""New opening for "same password": a bank account empties next to a pizza, then why. The rest is scenes4.py."""
exec(open(HERE+POST+'/scenes4.py').read())
X2=X2|{'drain','twosame'}; LENS.update(drain=63,twosame=57); XZ=(math.radians(90),0,0); old_extra2,old_pose2=extra2,pose2
FRM=[B('pf',(sx*(PW/2+.03),0,0),(.06,.05,PH+.12),glow,'navy',.015) for sx in(-1,1)]+[B('pf',(0,0,sz*(PH/2+.03)),(PW,.05,.06),glow,'navy',.015) for sz in(-1,1)]+[B('ps',(0,.03,0),(PW,.02,PH),glow,b=0)]
FRM+=[B('tb',(0,-.005,.63),(PW,.03,.30),blue,'blue',0),W3('YOUR BANK',(0,-.04,.625),.165,white,''),B('ln',(0,-.01,-.02),(.70,.02,.05),mid,'',0),B('ln',(0,-.01,-.14),(.50,.02,.05),mid,'',0)]
NUM=[W3(x_,(0,-.12,.26),.40,dark if i<5 else orange,'navy' if i<5 else 'orange') for i,x_ in enumerate(('2,400','1,950','1,400','800','250','0'))]
def note(): return [B('nt',(0,0,0),(.30,.012,.16),mid,'pale',.004),cyl('nc',.045,.008,(0,-.010,0),XZ,blue,'blue')]
NTS=[note() for _ in range(17)]
PZ=[cyl('pz',.40,.05,(0,0,0),XZ,orange,'orange'),cyl('pw',.325,.04,(0,-.03,0),XZ,glow,'')]+[cyl('pp',.070,.03,(.19*math.cos(a),-.06,.19*math.sin(a)),XZ,orange,'orange') for a in(.40,2.45,3.3,4.15,5.05,5.85)]+[]
for i in (0,1,3): o=box('pc',(0,-.055,0),(.62,.010,.008),dark,0); o.matrix_world=TR(0,-.055,0)@RY(45*i+22); PZ.append(reg(o,'navy','pc'))
import bmesh
def wedge(r,y,m,cat,a0,a1):                                    # the slice that somebody took
    bm=bmesh.new(); f=[bm.verts.new((0,y,0))]+[bm.verts.new((r*math.cos(math.radians(a0+(a1-a0)*i/8)),y,r*math.sin(math.radians(a0+(a1-a0)*i/8)))) for i in range(9)]; bm.faces.new(f); me=bpy.data.meshes.new('wd'); bm.to_mesh(me); me.materials.append(m); return reg(link(bpy.data.objects.new('wd',me)),cat,'wd')
PZ.append(wedge(.43,-.10,glow,'',68,113))
PZW=[B('pl',(0,0,0),(.62,.05,.22),orange,'orange',.03),W3('PIZZA',(0,-.045,-.005),.155,white,'')]
bpy.context.view_layer.update()
def extra2(n,m):
    if n=='twosame': old_extra2('twodoors',m); return
    old_extra2(n,m)
    for g in NTS+[NUM,FRM,PZ,PZW]: hide(g)
    if n=='drain':
        for o in MSK: o.hide_render=True
        hide(NB('pave')); hide(FRM+NUM+PZ+PZW,False); [hide(g,False) for g in NTS]; look((-1.6,-13.5,5.0),(0,0,1.75),.035)
def pose2(n,u,t,k,C,rev,W_,show,walk):
    cam.data.shift_x=0 if n=='drain' else .007*math.sin(t*1.6)
    if n=='twosame': return old_pose2('twodoors',u,t,k,C,rev,lambda w: W_('can')+.30 if w=='pizza' else W_('same')+.35 if w=='bank' else W_(w),show,walk)
    if n!='drain': return old_pose2(n,u,t,k,C,rev,W_,show,walk)
    a0,st=.28,.19; i=max(0,min(5,int((u-a0)/st)+1)) if u>=a0 else 0; e=a0+4*st; w=.03*math.sin((u-e)*45)*math.exp(-6*(u-e)) if u>e else 0
    M=TR(*cam.location)@cam.rotation_euler.to_matrix().to_4x4()@TR(-.04,-.235,-4)@RX(-90)@SC_((1.04+.015*u)*(1+.006*math.sin(t*1.9)))@TR(w,0,0)@RY(1.0*math.sin(t*1.5))
    for o in FRM: o.matrix_world=M@BASEM[pi_(o)]
    for j,o in enumerate(NUM):
        p=1+.16*max(0,1-(u-a0-(j-1)*st)/.12) if j else 1; p=p if j<5 else 1.30+.9*max(0,1-(u-e)/.16)**2+.05*math.sin(t*5)
        o.matrix_world=M@TR(0,-.12,.26)@SC_(p)@RY(5*math.sin(t*10)*(j==5))@TR(0,.12,-.26)@BASEM[pi_(o)]; o.hide_render=j!=i
    for j,g in enumerate(NTS):                                 # the money leaves, note by note
        late=j>=12; v=u-a0-(j*.085 if not late else 1.0+(j-12)*.17); q=max(0,v); s_=(-1,1)[j%2]; x=s_*(.08+(.55 if late else .9)*q+.8*q*q); z=-.13+.75*max(0,abs(x)-.42)+.03*math.sin(j*2.1); setg(g,M@TR(x,-.045-.002*j,z)@RY(s_*(20+160*q)+j*23)@SC_(1+.5*q)); [setattr(o,'hide_render',v<0 or abs(x)>1.2) for o in g]
    a=.10*math.sin(t*2.3); setg(PZ,M@TR(.30,-.30,-.50+.02*math.sin(t*3))@RY(5*math.sin(t*1.8))@SC_(.98)); setg(PZW,M@TR(-.28,-.34,-.50)@RY(-8+3*math.sin(t*2.4))@SC_(1.12))
    for o in FRM+NUM+PZ+PZW+sum(NTS,[]): rev.pop(pi_(o),None)
