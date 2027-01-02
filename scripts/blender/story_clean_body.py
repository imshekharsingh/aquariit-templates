# ---- BODY: one-piece garments, arms with elbows, hands with fingers and a thumb (used by both films)
class Hand:                                                    # three hands in one place: 'rest' fingers together, 'open' fingers spread, 'fist' round a handle
    def __init__(s,par,r,m):
        s.r=r; s.g={}; s.par=par
        for how in ('rest','open','fist'):
            g=s.g[how]=empty('hand_'+how,par); g.rotation_mode='QUATERNION'; g.scale=(r/.53,)*3; fan=.34 if how=='open' else .07
            if how=='fist':
                ball('palm',.50,(0,0,0),(.98,.92,1.0),m,g,28)
                for i,z in enumerate((.33,.11,-.11,-.32)): R=.50-.035*abs(i-1.3); limb('fing',[(R*1.02*math.cos(a),R*1.06*math.sin(a),z-.03*math.sin(a)) for a in np.linspace(.15,math.pi-.25,12)],.125,m,g)
                limb('thumb',[(-.36,.22,.30),(-.20,.50,.42),(.06,.60,.40),(.24,.56,.33)],.135,m,g)
            else:
                ball('palm',.43,(0,0,.34),(1.0,.60,1.12),m,g,28)
                for i,x in enumerate((-.29,-.10,.10,.29)):
                    L=(.56,.68,.66,.52)[i]; a=(i-1.5)*fan*.62; b=.10 if how=='open' else .22; limb('fing',[(x+u*L*math.sin(a),b*u*u*.6,.60+u*L*math.cos(a)) for u in np.linspace(0,1,8)],.128,m,g); ball('fingt',.128,(x+L*math.sin(a),b*.6,.60+L*math.cos(a)),(1,1,1),m,g,14)
                t=1. if how=='open' else .45; T=[(.26,.03,.22),(.44+.06*t,.06,.38),(.50+.20*t,.09,.56+.06*(1-t)),(.52+.33*t,.10,.72)]; limb('thumb',T,.138,m,g); ball('thumbt',.138,T[-1],(1,1,1),m,g,14)
    def put(s,at_,d,how,thumb):
        for k,g in s.g.items():
            for o in g.children: o.hide_render=k!=how
        g=s.g[how]; g.location=at_; z=V(d).normalized()
        if how=='fist': g.rotation_quaternion=Quaternion((1,0,0,0)); return
        x=V(thumb); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); g.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion()
def arm_to(s,b,sag=(0,0,0),how='rest',thumb=(0,1,0),elbow=None,eu=0.):
    P=bow(s.sh,b,sag); N_=len(P)
    if elbow is not None and eu>0:
        A_,E_2,B_=V(s.sh),V(elbow),V(b); Q=[A_.lerp(E_2,i/(N_//2)) if i<=N_//2 else E_2.lerp(B_,(i-N_//2)/(N_-1-N_//2)) for i in range(N_)]
        for _ in range(3): Q=[Q[0]]+[(Q[i-1]+Q[i]*2+Q[i+1])/4 for i in range(1,N_-1)]+[Q[-1]]
        P=[p.lerp(q,eu) for p,q in zip(P,Q)]
    d=(V(b)-P[-3]).normalized(); s.c.location=V(b)-d*.06; s.c.rotation_quaternion=d.to_track_quat('Z','Y'); s.P=P; b2=eu if elbow is not None else 0.
    for i,(q,p) in enumerate(zip(s.o.data.splines[0].points,P)): q.co=(*p,1.); q.radius=1.+(.045+.04*b2)*math.sin(i*2.3)*(2<i<N_-1)+.10*max(0,1-i/3.)
    s.hand.put(V(b)+d*(.34 if how=='fist' else .02),d,how,thumb)
Arm.to=arm_to
def onepiece(p,mname,gm,ribs,rows):                            # jumper or coat: body, shoulders and sleeves grown together, with stitch coordinates on the skin
    p.gm=gm; p.body=next(o for o in p.E.children if o.name.startswith('coat')); p.hid=[p.body]+[a.o for a in (p.R,p.L)]+[o for o in p.E.children if o.name.split('.')[0]=='sh']
    for o in p.hid: o.hide_render=True
    for a in (p.R,p.L): a.h.hide_render=True; a.hand=Hand(p.E,a.r_,p.skin_); 
    me=bpy.data.meshes.new('raw'); p.raw=link(bpy.data.objects.new('raw',me)); p.raw.hide_render=True; q=p.raw.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=.085; q=p.raw.modifiers.new('s','SMOOTH'); q.factor=.5; q.iterations=7; p.out=None; p.ribs=ribs; p.rows=rows
def grow(p):
    dg=bpy.context.evaluated_depsgraph_get(); Vs=[];Fs=[]
    for o in p.hid:
        e=o.evaluated_get(dg); m=e.to_mesh(); n=len(m.vertices); c=np.empty(n*3,'f'); m.vertices.foreach_get('co',c); M=np.array(o.matrix_basis); c=c.reshape(-1,3)@M[:3,:3].T+M[:3,3]; k=sum(len(v) for v in Vs); Vs.append(c); Fs+=[tuple(k+i for i in f.vertices) for f in m.polygons]; e.to_mesh_clear()
    me=p.raw.data; me.clear_geometry(); me.from_pydata(np.concatenate(Vs).tolist(),[],Fs); me.update(); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); m=bpy.data.meshes.new_from_object(p.raw.evaluated_get(dg)); n=len(m.vertices); c=np.empty(n*3,'f'); m.vertices.foreach_get('co',c); c=c.reshape(-1,3)
    Mi=np.array(p.body.matrix_basis.inverted()); bc=c@Mi[:3,:3].T+Mi[:3,3]; U=np.arctan2(bc[:,0],bc[:,1])*p.ribs; W_=bc[:,2].copy()*p.rows; K_=np.ones(n,'f')
    for a in (p.R,p.L):
        P=np.array([tuple(q) for q in a.P],'f'); best=np.full(n,9e9,'f'); S_=np.zeros(n,'f'); A2=np.zeros(n,'f'); acc=0.; up=np.array((0,0,1.),'f')
        for i in range(len(P)-1):
            s_=P[i+1]-P[i]; L=float(np.linalg.norm(s_))+1e-6; z=s_/L; f=np.clip(((c-P[i])@z)/L,0,1); w=c-P[i]-f[:,None]*s_; d=np.linalg.norm(w,axis=1); k=d<best; x=np.cross(z,np.array((0,1.,0),'f')); x/=np.linalg.norm(x)+1e-6; y=np.cross(z,x); best[k]=d[k]; S_[k]=(acc+f*L)[k]; A2[k]=np.arctan2(w@x,w@y)[k]; acc+=L
        ed=np.abs(best-a.r_*1.32)/.42; ed=np.where(best<a.r_*1.32,np.minimum(ed*3,np.abs(S_-.95)/.5),ed); ed=np.where(S_>.45,ed,1.); K_=np.minimum(K_,np.clip(ed,0,1))
        k=(best<a.r_*1.32)&(S_>.95); U[k]=A2[k]*round(p.ribs*a.r_/1.9); W_[k]=-S_[k]*p.rows
    for nm,v in (('ku',U),('kv',W_),('ks',K_*K_*(3-2*K_))): at_=m.attributes.new(nm,'FLOAT','POINT'); at_.data.foreach_set('value',v.astype('f'))
    m.materials.clear(); m.materials.append(p.gm); m.shade_smooth(); old=p.out
    if old is None: p.out=link(bpy.data.objects.new('garment',m)); p.out.parent=p.E
    else: om=old.data; old.data=m; bpy.data.meshes.remove(om)
def knit2(m,st=.55,sheen=.35):                                 # stitches that follow body and sleeve
    k=N(m); a=k.n('ShaderNodeAttribute',attribute_name='ku').outputs['Fac']; z=k.math('MULTIPLY',k.n('ShaderNodeAttribute',attribute_name='kv').outputs['Fac'],2*math.pi); s=k.math('ABSOLUTE',k.math('SINE',a)); h=k.math('MULTIPLY',k.math('MULTIPLY',s,k.n('ShaderNodeAttribute',attribute_name='ks').outputs['Fac']),k.math('ADD',.62,k.math('MULTIPLY',k.math('SINE',k.math('ADD',z,k.math('MULTIPLY',s,2.2))),.38))); k.bump(k.math('ADD',h,k.math('MULTIPLY',nz(k,tc(k),9.,4.),.35)),st,.055); k.b.inputs['Sheen Weight'].default_value=sheen; k.b.inputs['Sheen Roughness'].default_value=.45
