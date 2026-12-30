"""The foil box has a lock (Turns Out): the tabs in both ends hold the roll. Moves in state(), camera in CK, foil in foil_sheet.py. 1 unit = 1 cm
    python foil_box.py still 0,5.3 30 12      python foil_box.py anim 0 430 16 0 8"""
from workbench import *
from foil_sheet import chain,DS
FPS_=24; e=lambda x,a,b: smooth(x,a,b)
SAGE=mat('sage',(.13,.255,.40),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE
def paper(name,c,rough=.42,coat=.25):
    "printed card: a faint grain, slightly worn"
    m=mat(name,c,rough,coat=coat,coat_r=.35); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; f=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':9.,'Detail':5.}).outputs[0]; g=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':.5,'Detail':2.}).outputs[0]
    k.l(k.ramp(f,[(.3,tuple(x*.96 for x in c)),(.7,tuple(min(1,x*1.03) for x in c))]),k.b.inputs['Base Color']); k.bump(k.math('ADD',k.math('MULTIPLY',f,.25),g),.10,.06); return m
FOREST=paper('forest',(.010,.030,.095)); CREAM=paper('creamp',(.86,.80,.66)); BOARD=paper('board',(.58,.50,.39),.8,0.); TANG=paper('tang',(1.,.20,.02)); TUBE_=paper('tubem',(.62,.44,.27),.8,0.); BLADE=mat('blade',(.7,.7,.7),.3,1.)
def foil_mat():
    m=mat('foil',(.88,.885,.89),.15,1.); k=N(m); uv=k.n('ShaderNodeUVMap').outputs[0]; cr=k.n('ShaderNodeAttribute',attribute_name='cr').outputs['Fac']
    v=k.n('ShaderNodeTexVoronoi',{'Vector':k.n('ShaderNodeVectorMath',{0:uv,1:(.0,.0,.0)},operation='ADD').outputs[0],'Scale':.55},feature='F1',distance='EUCLIDEAN').outputs['Distance']; v2=k.n('ShaderNodeTexVoronoi',{'Vector':uv,'Scale':1.7}).outputs['Distance']; n=k.n('ShaderNodeTexNoise',{'Vector':uv,'Scale':.35,'Detail':3.}).outputs[0]
    h=k.math('ADD',k.math('ADD',v,k.math('MULTIPLY',v2,.28)),k.math('MULTIPLY',n,.8)); li=k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeMapping',{'Vector':uv,'Scale':(9.,.05,1.)}).outputs[0],'Scale':3.,'Detail':2.}).outputs[0]      # the fine lines from rolling
    k.bump(k.math('ADD',k.math('MULTIPLY',h,k.math('MULTIPLY',cr,.34)),k.math('MULTIPLY',li,.004)),1.,1.); k.l(k.ramp(li,[(.3,(.13,)*3),(.7,(.20,)*3)]),k.b.inputs['Roughness']); return m
FOIL=foil_mat()
# ---------- the box: long along x, open top, a lid hinged at the back ----------
L,W,H,TH=15.,2.75,5.5,.07; AX=(0.,2.62); RO,RI,RT=2.25,1.62,1.45
BOX=empty('box'); LIDE=empty('lid',BOX); LIDE.location=(0,W,H)
def panel(name,loops,M,out=FOREST,parent=BOX):
    "card with its printed side outwards; M puts its xy plane in the box"
    a=plate(name,loops,TH,BOARD,.012); b=plate(name+'p',loops,.012,out,.004)
    for o,z in((a,0),(b,TH)): o.data.transform(Matrix.Translation((0,0,z+(TH/2 if z==0 else .006)))); o.location=(0,0,0); o.parent=parent; o.matrix_local=M
    return a,b
X_=lambda o,x,y,n: Matrix(((x[0],y[0],n[0],o[0]),(x[1],y[1],n[1],o[1]),(x[2],y[2],n[2],o[2]),(0,0,0,1)))
rect=lambda x0,x1,y0,y1,r=.05: rrect(x0,x1,y0,y1,r,4)
FH=4.7      # the front wall is lower, the foil comes out over it
FRONT=panel('front',[rect(-L,L,0,FH)],X_((0,-W+TH,0),(1,0,0),(0,0,1),(0,-1,0))); BACK=panel('back',[rect(-L,L,0,H)],X_((0,W-TH,0),(-1,0,0),(0,0,1),(0,1,0))); BOTTOM=panel('bottom',[rect(-L,L,-W,W)],X_((0,0,TH),(1,0,0),(0,-1,0),(0,0,-1)))
TW,TB,TT=.80,AX[1]-.78,AX[1]+.80      # the tab: hinge below, round top
def tabloop(g=0.):
    P=[(-TW+g,TB+(.0 if g else -.0)),(TW-g,TB)]; c=TT-TW; P+=[((TW-g)*math.cos(a),c+(TW-g)*math.sin(a)) for a in np.linspace(0,math.pi,22)]; return P
ENDS=[]; TABS=[]
for s in(1,-1):
    M=X_((s*(L-TH),0,0),(0,s,0),(0,0,1),(s,0,0)); ends=panel(f'end{s}',[rect(-W,W,0,H),tabloop()],M,CREAM); ENDS.append(ends); T=empty(f'tab{s}',BOX); T.location=(s*L,0,TB); T.rotation_mode='XYZ'
    M2=X_((-s*TH,0,-TB),(0,s,0),(0,0,1),(s,0,0)); panel(f'tb{s}',[tabloop(.035)],M2,TANG,T); TABS.append(T)
LT=panel('lidtop',[rect(-L-.06,L+.06,0,2*W+.12)],X_((0,0,.02),(1,0,0),(0,-1,0),(0,0,1)),FOREST,LIDE); LT[0].data.transform(Matrix.Identity(4))
LF=panel('lidfront',[rect(-L-.06,L+.06,-2.3,.08)],X_((0,-2*W-.12,.02),(1,0,0),(0,0,1),(0,-1,0)),FOREST,LIDE)
teeth=[(-L+.3+i*.15,-2.3-(.16 if i%2 else 0)) for i in range(int((2*L-.6)/.15))]; bl=plate('blade',[[(-L+.3,-2.0)]+teeth+[(L-.3,-2.0)]],.03,BLADE,.004); bl.data.transform(Matrix.Translation((0,0,-.02))); bl.parent=LIDE; bl.matrix_local=X_((0,-2*W-.12,.02),(1,0,0),(0,0,1),(0,-1,0))
FONT_=bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cover','InterDisplay-Bold.otf'))
def word(t,size,M,parent,m=CREAM):
    c=bpy.data.curves.new('w'+t,'FONT'); c.body=t; c.font=FONT_; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.001; c.materials.append(m); o=link(bpy.data.objects.new('w'+t,c)); o.parent=parent; o.matrix_local=M; return o
WT=word('FOIL',4.4,X_((0,-W-.03,.10),(1,0,0),(0,-1,0),(0,0,1)),LIDE); WT.matrix_local=X_((0,-W-.03,.112),(1,0,0),(0,1,0),(0,0,1)); STR=plate('stripe',[rect(-L,L,.35,.75)],.004,CREAM,.001); STR.parent=BOX; STR.matrix_local=X_((0,-W-.014,0),(1,0,0),(0,0,1),(0,-1,0))
# ---------- the roll: whole, and cut in half ----------
ROLL=empty('roll'); HALF=empty('half'); RL=14.1; E_=[]
def turned(name,ro,ri,half,m,a0=0,a1=360,ext=0.,cut=None):
    o=lathe(name,[(ri,-half-ext),(ro-.03,-half-ext),(ro,-half-ext+.03),(ro,half+ext-.03),(ro-.03,half+ext),(ri,half+ext)],a0,a1,160,m,cut); o.data.transform(Matrix.Rotation(math.pi/2,4,'Y')); return o
def cr_uv(o,cr):
    me=o.data; u=me.uv_layers.new(name='uv'); me.attributes.new('cr','FLOAT','POINT').data.foreach_set('value',[cr]*len(me.vertices)); vi=np.empty(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',vi); co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)[vi]; u.data.foreach_set('uv',np.stack([co[:,0],np.arctan2(co[:,1],co[:,2])*RO],1).ravel())
LAY=mat('layers',(.62,.625,.63),.34,1.); k=N(LAY); tc=k.n('ShaderNodeTexCoord').outputs['Object']; g=k.n('ShaderNodeSeparateXYZ',{'Vector':tc}); rr=k.math('SQRT',k.math('ADD',k.math('POWER',g.outputs[1],2.),k.math('POWER',g.outputs[2],2.))); k.bump(k.n('ShaderNodeTexNoise',{'W':k.math('MULTIPLY',rr,38.),'Detail':2.},noise_dimensions='1D').outputs[0],.5,.02)
for P,(a0,a1) in((ROLL,(0,360)),(HALF,(-90,90))):      # cut: the front half is gone
    for nm,ro,ri,h,m,ext,c in(('f',RO,RI,RL,FOIL,0,LAY),('t',RI,RT,RL,TUBE_,.12,TUBE_)):
        o=turned(nm+P.name,ro,ri,h,m,a0,a1,ext,c); o.parent=P; cr_uv(o,.05) if nm=='f' else None
# ---------- the sheet ----------
NX=57; XS=np.linspace(-13.9,13.9,NX); SHE=mesh('sheet',[(0,0,0),(1,0,0),(0,1,0)],[(0,1,2)],[FOIL])
from mathutils import noise as nz
def grid(P,s,cr):
    "P [nx][ns] = x,y,z; s = where it is along the foil; cr = how crumpled"
    nx,ns=P.shape[:2]; me=bpy.data.meshes.new('sheet'); me.vertices.add(nx*ns); me.vertices.foreach_set('co',P.astype('f4').ravel()); i=np.arange((nx-1)*ns).reshape(nx-1,ns)[:,:-1].ravel(); q=np.stack([i,i+ns,i+ns+1,i+1],1).astype('i4'); me.loops.add(q.size); me.loops.foreach_set('vertex_index',q.ravel()); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(0,q.size,4,dtype='i4')); me.update()
    u=me.uv_layers.new(name='uv'); U=np.stack(np.broadcast_arrays(XS[:nx,None],s[None]),2).reshape(-1,2); u.data.foreach_set('uv',U[q.ravel()].astype('f4').ravel()); me.attributes.new('cr','FLOAT','POINT').data.foreach_set('value',np.broadcast_to(cr,(nx,ns)).astype('f4').ravel()); me.shade_smooth(); me.materials.append(FOIL); old=SHE.data; SHE.data=me; bpy.data.meshes.remove(old)
CUTS=[0,2.65,6.55,11.55,17.9]; END=CUTS[-1]
def hop(t):
    "the roll leaves the box: up and over the front, two bounces, then it rolls to us, slower than life"
    y=-1.5-35.*(1-math.exp(-.95*t)); z=11.+15*t-26*t*t; T1=.95
    if t>T1: u=t-T1; z=RO+max(0,12.5*u-26*u*u)
    if t>T1+.48: u=t-T1-.48; z=RO+max(0,4.5*u-26*u*u)
    return y,max(z,RO),RO
def out_len(t): return 24+115*(1-math.exp(-.9*t))
SIM=None
def sim():
    global SIM
    if SIM is None: SIM=np.stack([chain(hop,out_len,3.1,seed=s) for s in(1,2,3,4)])
    return SIM
def flying(i,t):
    C=sim()[:,min(i,SIM.shape[1]-1)]; from scipy.interpolate import CubicSpline
    m=int(out_len(t)/DS); D=np.stack([C[0],C[1],C[2],C[3]])[:,:m+1]; mean=D.mean(0); D=mean+(D-mean)*.36; f=CubicSpline(np.linspace(-13.9,13.9,4),D,axis=0)(XS); ss=np.linspace(0,m,m*2+1); g=np.stack([[np.interp(ss,np.arange(m+1),f[a,:,c]) for c in(0,1)] for a in range(NX)]); P=np.stack([np.broadcast_to(XS[:,None],(NX,len(ss))),g[:,0],g[:,1]],2).copy(); s=(m-ss)*DS; s0=out_len(t)-ss*DS
    # creases that belong to the foil: small and sharp
    far=np.clip((m-ss)/12,0,1); Z=noise2(XS,ss*DS); P[:,:,2]+=Z*far*.55; P[:,:,0]+=np.roll(Z,7,0)*far*.35; P[:,:,2]=np.maximum(P[:,:,2],.04); grid(P,ss*DS,np.clip(far,.05,1)); return P
NO={}
def noise2(x,s):
    k=len(s)
    if NO.get('n',0)<k: q=np.arange(700)*DS/2; NO['a']=np.array([[abs(nz.noise(Vector((a*.28,b*.28,3.))))*1.3+abs(nz.noise(Vector((a*.7,b*.7,9.))))*.55-.45 for b in q] for a in x]); NO['n']=700
    return NO['a'][:,:k]
def pulled(d,shut=0.,cut=0.):
    "foil drawn over the front wall and along the table: d cm have come out"
    y0,z0=AX[0]-RO*.45,AX[1]+RO*.893; pts=[(y0,z0),(-W-.03,FH+.10-.02*shut),(-W-.55+.48*shut,FH-.25-.5*shut),(-W-2.6+1.7*shut,1.7+.5*shut),(-W-5.2+.8*shut,.35),(-W-8,.10),(-W-60,.10)]; from scipy.interpolate import PchipInterpolator
    q=np.array(pts); c=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; ss=np.arange(0,d,.3); ss=ss if cut<=0 else np.arange(4.3,d,.3); sp=ss+cut; y=PchipInterpolator(c,q[:,0])(sp); z=PchipInterpolator(c,q[:,1])(sp); k=np.ones(5)/5; pad=lambda v: np.convolve(np.pad(v,2,'edge'),k,'valid'); y,z=pad(y),pad(z)
    tail=np.clip((ss-(d-3.4))/3.4,0,1); z=z+tail**2*1.5; P=np.stack([np.broadcast_to(XS[:,None],(NX,len(ss))),np.broadcast_to(y,(NX,len(ss))),np.broadcast_to(z,(NX,len(ss)))],2).copy(); mat_=d-ss; w=np.clip((ss-5)/9,0,1); zig=.07*((np.arange(NX)%2)*2-1)*(cut>0); P[:,0,1]+=zig; back=.5*np.exp(-(ss-4.3)/2.2)*min(1,cut/6)*(cut>0); P[:,:,2]+=back+w*(.16*np.sin(XS[:,None]*.42+.5)*np.sin(mat_*.27)+.10*np.sin(XS[:,None]*.9+mat_*.35))+.0; P[:,:,2]=np.maximum(P[:,:,2],.04); grid(P,mat_,np.clip(w*.24,.03,1))
def state(t,skin=True):
    n=max(i for i in range(4) if t>=CUTS[i]); u=t-CUTS[n]; i=int(round(u*24)); cut=n==2; so.visible_glossy=n!=3      # flat on the table the sheet would only mirror the sun
    for o in FRONT+LT+LF+(STR,bl,WT): o.hide_render=cut
    for o in ROLL.children: o.hide_render=cut
    for o in HALF.children: o.hide_render=not cut
    SHE.hide_render=n not in(0,3); BOX.matrix_basis=Matrix(); ROLL.location=(0,*AX); ROLL.rotation_euler=(0,0,0); HALF.location=(0,*AX); LIDE.rotation_euler=(0,0,0)
    for T in TABS: T.rotation_euler=(0,0,0)
    if n==0:
        y,z,_=hop(u); ROLL.location=(0,y,z); ROLL.rotation_euler=(13*(1-math.exp(-.95*u)),.13*math.sin(3+u*3)*math.exp(-1.6*u),.09*e(u,0,1.8)); LIDE.rotation_euler=(-math.radians(112+16*math.exp(-3*u)*math.sin(12*u)),0,0); b=math.exp(-4*u)*abs(math.cos(9*u)); BOX.matrix_basis=Matrix.Translation((0,W,0))@Matrix.Rotation(-.16*b,4,'X')@Matrix.Translation((0,-W,0))
        if skin: flying(i,u)
    if n==1: x=u-2.0; tap=27*(e(x,0,.2) if x<.3 else math.exp(-6*(x-.3))*math.cos(12.5*(x-.3)))*(1-e(x,.6,.85)); TABS[0].rotation_euler=(0,math.radians(-max(tap,-6)-88*e(u,2.9,3.55)),0)      # a small press that springs back, then the real push
    if n==2:
        TABS[0].rotation_euler=(0,math.radians(-88),0); TABS[1].rotation_euler=(0,math.radians(88)*e(u,3.6,4.3),0)
        lift=sum(.66*math.sin(min(1,max(0,(u-a)/.42))*math.pi) for a in(.55,1.25)); HALF.location=(0,AX[0],AX[1]+lift); 
    if n==3:
        LIDE.rotation_euler=(-math.radians(64),0,0); TABS[0].rotation_euler=(0,math.radians(-88),0); TABS[1].rotation_euler=(0,math.radians(88),0); d=9+25*e(u,.4,2.5); ROLL.rotation_euler=(d/RO,0,0); shut=e(u,2.4,3.0); LIDE.rotation_euler=(-math.radians(64*(1-shut)),0,0); cut_=6.8*e(u,3.08,3.95)+.6*e(u,3.7,6.3)
        if skin: pulled(d,shut,cut_)
    return n
CK={0:[(0,(46,-74,54.),(0,-11,10.),41,(0,-8,6),.35,-2),(1.6,(43,-76,58.),(0,-15,7.),41,(0,-20,3),.35,0),(2.65,(40,-76,60.),(0,-18,6.),41,(0,-28,3),.35,0)],
 1:[(2.65,(43,-20,17.),(13.4,0,3.9),66,(15,0,3),.35,0),(4.2,(41,-15,13.),(14.5,0,3.6),70,(15,0,3),.3,0),(6.55,(39,-13,11.),(14.8,0,3.3),76,(15,0,3),.3,0)],
 2:[(6.55,(8,-34,26.),(11.6,0,4.6),74,(13,0,2.6),.3,0),(8.8,(8,-33,25.),(11.8,0,4.5),76,(13,0,2.6),.3,0),(10.1,(-8.5,-33,25.),(-11.8,0,4.5),76,(-13,0,2.6),.3,0),(11.55,(-8,-32,24.5),(-11.8,0,4.5),77,(-13,0,2.6),.3,0)],
 3:[(11.55,(46,-66,46.),(1,-7,6.5),43,(0,-5,4),.35,0),(17.9,(40,-66,48.),(1,-9,6.5),43,(0,-7,3),.35,0)]}
KS={n:[spline([k[0] for k in K],[np.ravel(k[i]) for k in K]) for i in range(1,7)] for n,K in CK.items()}
def camera_(t,n): p,g,l,f,a,r=[k(t) for k in KS[n]]; view(p,g,float(l[0]),f,float(a[0]),float(r[0]))
def world():
    "windows for the foil to mirror; the camera sees a plain sage distance"
    w=S.world.node_tree; out=next(n for n in w.nodes if n.type=='OUTPUT_WORLD'); old=out.inputs[0].links[0].from_socket; g=w.nodes.new('ShaderNodeBackground'); tc=w.nodes.new('ShaderNodeTexCoord'); sx=w.nodes.new('ShaderNodeSeparateXYZ'); w.links.new(tc.outputs['Generated'],sx.inputs[0]); r=w.nodes.new('ShaderNodeValToRGB'); w.links.new(sx.outputs[2],r.inputs[0]); E=r.color_ramp.elements
    for q,(p,c) in zip([E[0],E[1],E.new(.3),E.new(.6)],[(0,(.06,.11,.17,1)),(1,(.55,.60,.64,1)),(.18,(.28,.35,.42,1)),(.55,(.10,.13,.17,1))]): q.position=p; q.color=c
    w.links.new(r.outputs[0],g.inputs[0]); g.inputs[1].default_value=1.1; b=w.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(.21,.37,.545,1); lp=w.nodes.new('ShaderNodeLightPath'); m1,m2=w.nodes.new('ShaderNodeMixShader'),w.nodes.new('ShaderNodeMixShader'); w.links.new(lp.outputs['Is Glossy Ray'],m1.inputs[0]); w.links.new(old,m1.inputs[1]); w.links.new(g.outputs[0],m1.inputs[2]); w.links.new(lp.outputs['Is Camera Ray'],m2.inputs[0]); w.links.new(m1.outputs[0],m2.inputs[1]); w.links.new(b.outputs[0],m2.inputs[2]); w.links.new(m2.outputs[0],out.inputs[0])
MOV=[BOX,LIDE,ROLL,HALF,CAM]+TABS
def frame(f,pct,spp,path_):
    for o in MOV+[cd]: o.animation_data_clear()
    S.frame_set(f); T=f/FPS_; n=max(i for i in range(4) if T>=CUTS[i]-1e-6)
    for d in(-1,1):
        t=max(CUTS[n],min(CUTS[n+1]-1e-3,T+d*.25/FPS_)); state(t,False); camera_(t,n); loc,q,_=BOX.matrix_basis.decompose()
        for o in MOV: key(o,f+d*.25,'location'); key(o,f+d*.25,'rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler')
    S.frame_set(f); state(min(T+1e-6,END-1e-3)); S.frame_set(f); S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=path_; q=time.time(); bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-q,1),flush=True)
if __name__=='__main__':
    light(); bpy.data.objects['key'].visible_glossy=False; area('window',(-30,-10,42),(0,-8,3),22,3000,(1,.97,.92),9); bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.35; bg.inputs[0].default_value=(.86,.92,.90,1); world()
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': fr=[round(float(x)*FPS_) for x in a[1].split(',')]; pct,spp,o=int(a[2]),int(a[3]),f'{base}/still'
    else: p,m=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); fr=range(int(a[1])+p,int(a[2]),m); pct,spp,o=int(os.environ.get('BL_PCT','100')),int(a[3]),f'{base}/fr_foil_box'
    os.makedirs(o,exist_ok=True)
    for f in fr:
        path_=f'{o}/f{f:04d}.png'
        if a[0]=='still' or not os.path.exists(path_): frame(f,pct,spp,path_)
