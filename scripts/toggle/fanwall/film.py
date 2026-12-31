"""A fan blows one wall after another away: five colours, then the sheet it was first drawn on. It slows down, looks at its own picture, and blows that away too. 12.5 s, 375 pictures, the last runs into the first.
python fan2.py still <times> <pct> <spp> | anim <first> <end> <spp> [part parts]"""
import sys,os; _A=sys.argv[:]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fan_parts.py')).read())
import bigpaper as BP
S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'; S.view_settings.exposure=0.
NK=6; PER=1.75; REL=[-.30,1.30,2.90,4.50,6.10,10.10]; CLK=[-.48,1.12,2.72,4.32,5.92,9.42]; DUR=12.5; B_=np.load(HERE+'/big.npy')-np.array([0,0,.95],'f4'); BY,BX=B_.shape[1:3]
for o in [SHEET,PEN,G.sheet,*TO,*NM,*[g for g,_ in GO],*PEN.children,*[s['wire'] for s in STK]]: o.hide_render=True
for o in bpy.data.objects:
    if o.name.startswith('bar'): o.hide_render=False
setn(CO,'x',60)
for i,E_ in enumerate(BL): E_.rotation_euler=(0,-2*math.pi*i/5,0)
COL=[(.36,.52,.60),(.88,.60,.16),(.10,.27,.23),(.90,.62,.56),(.075,.115,.24),(.90,.885,.85)]
WM=[mat('w%d'%i,c,.85) for i,c in enumerate(COL)]
for m in WM: n=N(m); c=n.n('ShaderNodeTexCoord').outputs['Object']; n.bump(n.n('ShaderNodeTexNoise',{'Vector':c,'Scale':1.6,'Detail':3.}).outputs[0],.06,.05)
FL_=np.stack(np.meshgrid(np.linspace(BP.X0,BP.X1,BX),np.linspace(BP.Z0,BP.Z1,BY)),-1)
fc=[(j*BX+i,j*BX+i+1,(j+1)*BX+i+1,(j+1)*BX+i) for j in range(BY-1) for i in range(BX-1)]
SH=[]
for k in range(NK):
    o=mesh('sh%d'%k,B_[0].reshape(-1,3),fc,[WM[k]],sharp=180); q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=1; SH.append(o)
WALL_=mesh('back',[(-90,.05,0),(90,.05,0),(90,.05,130),(-90,.05,130)],[(0,1,2,3)],[WM[0].copy()])
TBL=mat('table',(.83,.78,.70),.55); 
for o in bpy.data.objects:
    if o.name.startswith('desk'): o.data.materials.clear(); o.data.materials.append(TBL)
def on2(P,x,z,off):
    u=np.clip((np.asarray(x)-BP.X0)/(BP.X1-BP.X0)*(BX-1),0,BX-1.001); v=np.clip((np.asarray(z)-BP.Z0)/(BP.Z1-BP.Z0)*(BY-1),0,BY-1.001); i,j=u.astype(int),v.astype(int); a,b=(u-i)[:,None],(v-j)[:,None]
    p=(P[j,i]*(1-a)+P[j,i+1]*a)*(1-b)+(P[j+1,i]*(1-a)+P[j+1,i+1]*a)*b; n=np.cross(P[j,i+1]-P[j,i],P[j+1,i]-P[j,i]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; return p+n*off
DS=1.0; DX,DZ=5.2,18.
INK=[(s['ink'],s['p']) for s in STK]+[(g,p) for g,p in GO]
for o,_ in INK: grow(o,0,1)
WORDS=['Too cold','Too loud','Too serious','Too sweet','Too dark',"Oh, that's me"]; TX=[]
from PIL import Image,ImageDraw,ImageFont
def printed(k,w):
    "the word is printed into the paper itself, so it bends with it"
    U=48; W_,H_=int((BP.X1-BP.X0)*U),int((BP.Z1-BP.Z0)*U); im=Image.new('L',(W_,H_),0); f=ImageFont.truetype(HERE+'/fonts/InterDisplay-Medium.otf',int(8.2*U*.70)); d=ImageDraw.Draw(im); z=WZ if k<NK-1 else WZ+3
    ws=[d.textlength(c,font=f) for c in w]; sp=-.006*8.2*U; x=(WX-(2. if k==NK-1 else 0)-BP.X0)*U-(d.textlength(w,font=f)+sp*(len(w)-1))/2
    for i,c in enumerate(w): d.text((x+d.textlength(w[:i+1],font=f)-d.textlength(c,font=f)+sp*i,(BP.Z1-z)*U),c,font=f,fill=255,anchor='ls')
    a_=np.asarray(im,'f4')[::-1]/255; g=bpy.data.images.new('w%d'%k,W_,H_,float_buffer=True,is_data=True); q=np.repeat(a_[...,None],4,2); q[...,3]=1; g.pixels.foreach_set(q.ravel()); g.update()
    me=SH[k].data; uv=me.uv_layers.new(name='u'); vi=np.empty(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',vi); fl=FL_.reshape(-1,2)[vi]; uv.data.foreach_set('uv',np.c_[(fl[:,0]-BP.X0)/(BP.X1-BP.X0),(fl[:,1]-BP.Z0)/(BP.Z1-BP.Z0)].astype('f4').ravel())
    n=N(WM[k]); t_=n.n('ShaderNodeTexImage',{'Vector':n.n('ShaderNodeTexCoord').outputs['UV']}); t_.image=g; t_.extension='CLIP'; fa=n.math('MULTIPLY',t_.outputs[0],n.n('ShaderNodeMapRange',{'Value':n.n('ShaderNodeNewGeometry').outputs['Backfacing'],'To Min':FRONT[0],'To Max':FRONT[1]}).outputs[0])
    m=n.n('ShaderNodeMix',{'Factor':fa},data_type='RGBA'); m.inputs[6].default_value=(*COL[k],1); m.inputs[7].default_value=(*((.07,.09,.13) if k in(0,1,3,5) else (.95,.92,.86)),1); n.l(m.outputs[2],n.b.inputs['Base Color'])
WX,WZ=-.6,50.5
FRONT=(1.,.12)
for k,w in enumerate(WORDS): printed(k,w)
def limit(P):
    "where the smoothed sheet really runs, so that the drawing lies on it"
    q=np.pad(P,((1,1),(1,1),(0,0)),mode='reflect',reflect_type='odd'); c=q[1:-1]*4+q[:-2]+q[2:]; return (c[:,1:-1]*4+c[:,:-2]+c[:,2:])/36
# the blades: full speed, slowing down in front of its own picture, one quiet second, and off again
def s3(x,a,b): u=min(1,max(0,(x-a)/(b-a))); return u*u*(3-2*u)
def speed(t):
    "blades passing per picture"
    t=t%DUR; return .78+(.012-.78)*s3(t,6.75,8.15) if t<9.42 else .012+(.78-.012)*s3(t,9.42,10.15)
def turn(t): t=t%DUR; return s3(t,7.45,8.35)*(1-s3(t,9.5,10.12))
NF=int(DUR*30); pit=2*math.pi/5; AN=np.concatenate([[0],np.cumsum([speed((f+.5)/30) for f in range(NF)])]); AN*=round(AN[-1])/AN[-1]
def ang(f): return (AN[f%NF]+AN[-1]*(f//NF))*pit
for f in range(-2,NF+3): ROT.rotation_euler[1]=ang(f); ROT.keyframe_insert('rotation_euler',index=1,frame=f)
for act in bpy.data.actions:
    for fc_ in (act.fcurves if hasattr(act,'fcurves') else [c for l in act.layers for st in l.strips for bag in st.channelbags for c in bag.fcurves]):
        for kp in fc_.keyframe_points: kp.interpolation='LINEAR'
# at speed the five blades are one soft disc
bm_=cream.copy()
for E_ in BL:
    for c_ in E_.children_recursive: c_.data.materials.clear(); c_.data.materials.append(bm_)
dm=mat('disc',(.84,.80,.73),.5); n=N(dm); xy=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeTexCoord').outputs['Object']}).outputs; PH=dm.node_tree.nodes.new('ShaderNodeValue'); AL=dm.node_tree.nodes.new('ShaderNodeValue')
rr_=n.math('SQRT',n.math('ADD',n.math('MULTIPLY',xy[0],xy[0]),n.math('MULTIPLY',xy[1],xy[1]))); th=n.math('ARCTAN2',xy[1],xy[0])
wav=n.math('MULTIPLY',n.math('SINE',n.math('ADD',n.math('MULTIPLY',th,5.),PH.outputs[0])),.09); rad=n.ramp(n.math('DIVIDE',rr_,9.4),[(.17,(.62,)*3),(.55,(.80,)*3),(.93,(.70,)*3),(.985,(0,)*3)])
n.l(n.math('MULTIPLY',n.math('ADD',rad,n.math('MULTIPLY',wav,rad)),AL.outputs[0]),n.b.inputs['Alpha'])
DISC=mesh('disc',[(r_*math.cos(a_),r_*math.sin(a_),.0) for r_ in(1.5,9.4) for a_ in np.linspace(0,2*math.pi,97)[:-1]],[(i,(i+1)%96,96+(i+1)%96,96+i) for i in range(96)],[dm]); ax(DISC); DISC.parent=HD
def sim(k,t): return (t-REL[k])%DUR            # seconds since sheet k was let go
def cloth2(k,t):
    a=sim(k,t); f=a*30
    if a>DUR-1e-6 or a<0: return B_[0],False
    if f>=len(B_)-1: return None,True
    i=int(f); return B_[i]+(B_[i+1]-B_[i])*(f-i),True
def update(t):
    t=t%DUR; cur=min(range(NK),key=lambda k:sim(k,t))         # the sheet let go last
    for k in range(NK):
        P,fly=cloth2(k,t); o=SH[k]; a=sim(k,t); d=(k-cur)%NK
        # flying: cur (and the one before while it is still in the picture); on the wall: cur+1
        if d==0 or (d==NK-1 and a<len(B_)/30): Q_=P
        elif d==1: Q_=B_[0]+np.array([0,.10,0])
        else: Q_=None
        o.hide_render=Q_ is None
        if Q_ is not None: o.data.vertices.foreach_set('co',Q_.astype('f4').ravel()); o.data.update()
        if k==NK-1:
            for q,p in INK:
                q.hide_render=Q_ is None or bool(q.get('off'))
                if Q_ is not None: w=on2(limit(Q_),p[:,0]*DS+DX,p[:,1]*DS+DZ,.02 if d==1 else .06); q.data.splines[0].points.foreach_set('co',np.c_[w,np.ones(len(w))].ravel()); q.data.update_tag()
    b=WALL_.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Base Color']; b.default_value=(*COL[(cur+2)%NK],1)
    tu=0.
    for k in range(NK): a=(t-CLK[k])%DUR; tu+=ez(min(1,a/.18))-(1 if CLK[k]%DUR>t else 0)
    DIAL.rotation_euler=(0,0,-math.pi/3*tu)
    q=turn(t); HD.rotation_euler=(-.25*q,0,math.radians((133-7*math.cos(2*math.pi*(t-1.0)/DUR*8))*(1-q)+161*q)); HD.location=V((0,0,20-R))+HD.rotation_euler.to_matrix()@V((0,0,R))
    w=s3(speed(t),.10,.42); DISC.hide_render=w<=0; AL.outputs[0].default_value=w; PH.outputs[0].default_value=2*math.pi*t/DUR*28; bm_.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=1-w
    for E_ in BL:
        for c_ in E_.children_recursive: c_.hide_render=w>=1
    look(cam,(-1.4-1.1*q+.8*math.sin(2*math.pi*t/DUR),-10,25.8),68+1.5*math.cos(2*math.pi*t/DUR),4+3*math.sin(2*math.pi*t/DUR),5,.7)
def run(out):
    a=_A; S.render.motion_blur_shutter=.6; S.render.motion_blur_position='START'; S.render.use_motion_blur=True
    if a[1]=='still': fr=[round(float(x)*30) for x in a[2].split(',')]; pct,spp=int(a[3]),int(a[4]); o_='still'
    else: fr=list(range(int(a[2]),int(a[3]))); fr=fr[int(a[5])::int(a[6])] if len(a)>6 else fr; pct=int(os.environ.get('PCT','100')); spp=int(a[4]); o_='fr'
    out=os.environ.get('BL_OUT',out)+'/'+o_; os.makedirs(out,exist_ok=True); S.render.resolution_percentage=pct; S.cycles.samples=spp
    for f in fr:
        p=f'{out}/f{f:04d}.png'
        if os.path.exists(p): continue
        t0=time.time(); S.frame_set(f); update(f/30); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t0,1),flush=True)
if __name__=='__main__': run('/tmp/fan2/out')
