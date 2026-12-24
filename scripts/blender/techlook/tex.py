"Materials and fibres that look touchable: hair strands, wool fuzz, knit stitches, fabric weave, skin."
from world import *
def principled(m): return m.node_tree.nodes['Principled BSDF']
def skin(name,col,deep,flush,scale=.10):
    m=mat(name,col,.45,sss=1.,coat=.10,coat_r=.38); k=N(m); b=k.b; b.inputs['Subsurface Scale'].default_value=scale; b.inputs['Subsurface Radius'].default_value=(1.,.34,.18)
    tc=k.n('ShaderNodeTexCoord').outputs['Object']; n1=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':2.6,'Detail':4.}).outputs[0]; n2=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':34.,'Detail':3.}).outputs[0]
    c=k.ramp(n1,[(.36,deep),(.52,col),(.68,flush)]); mx=k.n('ShaderNodeMix',data_type='RGBA'); k.l(k.ramp(n2,[(.58,(0,0,0)),(.75,(.35,)*3)]),mx.inputs[0]); k.l(c,mx.inputs[6]); mx.inputs[7].default_value=(*deep,1); k.l(mx.outputs[2],b.inputs['Base Color'])
    k.l(k.ramp(n2,[(.3,(.36,)*3),(.7,(.56,)*3)]),b.inputs['Roughness']); v=k.n('ShaderNodeTexVoronoi',{'Vector':tc,'Scale':30.}).outputs[0]; k.bump(k.math('ADD',k.math('MULTIPLY',v,.6),n2),.32,.012); return m
def fabric(name,col,col2,sc=26.,depth=.012,rough=.9,sheen=.5,low=.45):
    "woven cloth: over-under threads"
    m=mat(name,col,rough,sheen=sheen); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; sp=k.n('ShaderNodeSeparateXYZ',{0:tc}); a=k.math('MULTIPLY',k.math('ADD',sp.outputs[0],sp.outputs[1]),sc); z=k.math('MULTIPLY',sp.outputs[2],sc)
    s1=k.math('SINE',k.math('MULTIPLY',a,3.1416)); s2=k.math('SINE',k.math('MULTIPLY',z,3.1416)); w=k.math('MULTIPLY',s1,s2); g=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':1.3,'Detail':5.}).outputs[0]; f=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':95.,'Detail':2.}).outputs[0]
    k.l(k.ramp(k.math('ADD',k.math('MULTIPLY',w,.25),k.math('ADD',k.math('MULTIPLY',g,.55),k.math('MULTIPLY',f,.25))),[(.22,tuple(low*x for x in col)),(.42,col),(.66,col2)]),k.b.inputs['Base Color']); k.bump(k.math('ADD',w,f),.7,depth); return m
def hairmat(name,melanin,red=.5,rough=.35,tint=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; k=N(m); t=k.t; out=t.nodes['Material Output']; t.nodes.remove(t.nodes['Principled BSDF']); h=k.n('ShaderNodeBsdfHairPrincipled')
    if tint: h.parametrization='COLOR'; h.inputs['Color'].default_value=(*tint,1)
    else: h.parametrization='MELANIN'; h.inputs['Melanin'].default_value=melanin; h.inputs['Melanin Redness'].default_value=red
    
    for q,v in (('Roughness',rough),('Radial Roughness',.45),('Random Roughness',.2),('Random Color',.25)):
        if q in h.inputs: h.inputs[q].default_value=v
    k.l(h.outputs[0],out.inputs[0]); return m
def strands(name,P,r0,m,parent=None,tip=.25):
    "P (strands, points, 3); radius narrows to the tip"
    P=np.asarray(P,np.float32); n,q,_=P.shape; h=bpy.data.hair_curves.new(name); h.add_curves([q]*n); h.position_data.foreach_set('vector',P.reshape(-1)) if hasattr(h,'position_data') else h.attributes['position'].data.foreach_set('vector',P.reshape(-1))
    r=np.tile(r0*(1-(1-tip)*np.linspace(0,1,q)**2),n).astype(np.float32); a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); a.data.foreach_set('value',r); h.materials.append(m); o=link(bpy.data.objects.new(name,h)); o.parent=parent; return o
def frame_(d):
    d=d/np.linalg.norm(d,axis=-1,keepdims=True); a=np.where(np.abs(d[:,2:3])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); u=np.cross(d,a); u/=np.linalg.norm(u,axis=1,keepdims=True); return d,u,np.cross(d,u)
def project(f,p,n=10):
    for _ in range(n):
        e=.004; d=f(p); g=np.stack([f(p+np.eye(3)[i]*e)-f(p-np.eye(3)[i]*e) for i in range(3)],1); g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9; p=p-d[:,None]*g*.8
    return p,g
def curls(name,f,keep,m,parent,nc=300,per=70,L=(.42,.62),R=(.055,.085),turns=(2.2,3.4),seed=1,r=.0042,grav=.10,sp=.05):
    "corkscrew locks growing out of the scalp f where keep(p) holds"
    g=np.random.default_rng(seed); i=np.arange(nc*4)+.5; ph=np.arccos(1-2*i/len(i)); th=np.pi*(1+5**.5)*i; D=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],-1); c,nr=project(f,np.array([-.1,0,.14])+D*np.array([1.,.88,.98])); ok=keep(c); c,nr=c[ok],nr[ok]; n=len(c); q=26; u=np.linspace(0,1,q); out=[]
    d,a,b=frame_(nr+.35*g.standard_normal((n,3))); Ln=g.uniform(*L,n); Rd=g.uniform(*R,n); Tn=g.uniform(*turns,n)*g.choice([-1,1],n); p0=g.uniform(0,6.28,n)
    for j in range(n):
        k=per; o1=g.standard_normal((k,2))*sp; an=p0[j]+Tn[j]*6.283*u[None]+g.normal(0,.35,k)[:,None]; rr=Rd[j]*(1+.35*g.standard_normal(k))[:,None]*np.clip(u*4,0,1)[None]*(1-.25*u[None]); ln=Ln[j]*(1+.12*g.standard_normal(k))[:,None]*u[None]
        P=c[j]+o1[:,:1,None]*a[j]+o1[:,1:,None]*b[j]+ln[...,None]*d[j]+(rr*np.cos(an))[...,None]*a[j]+(rr*np.sin(an))[...,None]*b[j]; P=P-np.array([0,0,1.])*grav*(u**2)[None,:,None]; P[:,0]-=.04*nr[j]; out.append(P)
    return strands(name,np.concatenate(out),r,m,parent)
def fuzz(name,ob,m,n=30000,L=(.03,.09),r=.0014,seed=2,lay=.7,where=None,parent=None):
    "loose fibres standing off a mesh"
    g=np.random.default_rng(seed); me=ob.data; me.calc_loop_triangles(); nv=len(me.vertices); V=np.empty(nv*3,np.float32); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); T=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',T); T=T.reshape(-1,3); A,B,C=V[T[:,0]],V[T[:,1]],V[T[:,2]]; nr=np.cross(B-A,C-A); ar=np.linalg.norm(nr,axis=1); w=ar.copy()
    if where is not None: w*=where((A+B+C)/3)
    j=g.choice(len(T),n,p=w/w.sum()); x,y=g.random(n),g.random(n); s=x+y>1; x[s],y[s]=1-x[s],1-y[s]; p=A[j]+x[:,None]*(B-A)[j]+y[:,None]*(C-A)[j]; nn=nr[j]/(ar[j][:,None]+1e-12); d=nn+lay*g.standard_normal((n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); l=g.uniform(*L,n)[:,None]; bend=g.standard_normal((n,3))*.5; u=np.linspace(0,1,6)
    P=p[:,None]+l[...,None]*(u[None,:,None]*d[:,None]+(u**2)[None,:,None]*bend[:,None]); return strands(name,P,r,m,parent if parent else ob.parent,.5)
def stitch(u,v,w=.17,h=.135):
    "height of stocking stitch: columns of V shapes; u across, v up"
    c=u/w; q=c-np.floor(c); s=np.abs(q-.5)*2; vv=v/h+.75*s; row=np.abs(np.sin(np.pi*vv)); leg=np.sin(np.pi*np.clip(np.abs(q-.5)*2,0,1))**.6; return (row**.7)*leg
