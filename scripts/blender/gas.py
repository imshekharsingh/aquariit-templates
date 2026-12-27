"""Moving fire and smoke, worked out with plain numpy (the smoke tool inside this Blender does not start), and the material that shows it.
Fire(): hot gas in a box, x and y across, z up. heat = the burning gas (1 fresh, 0 burnt out), soot = the smoke it leaves.
Flames(): one box in the scene; set() puts one moment of a Fire in it. Used by oil_fire.py"""
import numpy as np, bpy
from scipy.ndimage import map_coordinates, zoom, gaussian_filter
from scipy.fft import dctn, idctn
from concurrent.futures import ThreadPoolExecutor
EX=ThreadPoolExecutor(4)
class Fire:
    wild=420.; fine=9      # strength and size of the small random curls
    def __init__(s,n,w,burn=2.1,buoy=30.,vort=.45):
        s.n=n; s.h=w/n[0]; s.burn,s.buoy,s.vort=burn,buoy,vort; s.u=[np.zeros(n,'f') for _ in range(3)]; s.heat=np.zeros(n,'f'); s.soot=np.zeros(n,'f'); s.I=np.stack(np.meshgrid(*[np.arange(k,dtype='f') for k in n],indexing='ij')); s.t=0.; s.sets={}
        s.x=(s.I[0]-n[0]/2+.5)*s.h; s.y=(s.I[1]-n[1]/2+.5)*s.h; s.z=(s.I[2]+.5)*s.h; s.r=np.hypot(s.x,s.y); s.a=np.arctan2(s.y,s.x)
        k=[2-2*np.cos(np.pi*np.arange(m)/m) for m in n]; s.k=(k[0][:,None,None]+k[1][None,:,None]+k[2][None,None,:]).astype('f'); s.k[0,0,0]=1
    def noise(s,q):
        "three smooth random fields that drift from one set to the next"
        t=s.t*9; k=int(t); f=t-k; f=f*f*(3-2*f); m=[int(np.ceil(v/q))+1 for v in s.n]
        for i in(k,k+1):
            if i not in s.sets: s.sets[i]=list(EX.map(lambda j: zoom(np.random.default_rng(1000*j+i).standard_normal(m).astype('f'),[a/b for a,b in zip(s.n,m)],order=2),range(3)))
        s.sets.pop(k-1,None); return [a*(1-f)+b*f for a,b in zip(s.sets[k],s.sets[k+1])]
    def step(s,dt,src=None,after=None):
        h,n=s.h,s.n
        if src: src(s,dt)
        u=s.u; g=lambda f,a: np.gradient(f,axis=a); u[2]+=dt*(s.buoy*np.sqrt(np.clip(s.heat,0,1))-np.clip(s.soot,0,1))
        w=(g(u[2],1)-g(u[1],2),g(u[0],2)-g(u[2],0),g(u[1],0)-g(u[0],1)); G=np.stack(np.gradient(np.sqrt(sum(q*q for q in w)))); G/=np.sqrt((G*G).sum(0))+1e-4      # keeps the whirls alive
        for a,f in enumerate((G[1]*w[2]-G[2]*w[1],G[2]*w[0]-G[0]*w[2],G[0]*w[1]-G[1]*w[0])): u[a]+=dt*s.vort*f/h
        q=max(4,n[0]//s.fine); c=s.noise(q); k=np.sqrt(np.clip(s.heat,0,1))*dt*s.wild*q/8; u[0]+=k*(g(c[2],1)-g(c[1],2)); u[1]+=k*(g(c[0],2)-g(c[2],0)); u[2]+=k*(g(c[1],0)-g(c[0],1))
        if after: after(s)
        p=idctn(dctn(g(u[0],0)+g(u[1],1)+g(u[2],2),type=2,workers=4)/-s.k,type=2,workers=4)      # gas neither piles up nor thins out
        for a in range(3): u[a]-=g(p,a)
        u[2][:,:,0]=np.maximum(u[2][:,:,0],0)
        if after: after(s)
        C=[s.I[a]-dt/h*u[a] for a in range(3)]; D=[s.I[a]+dt/h*u[a] for a in range(3)]; adv=lambda f: map_coordinates(f,C,order=1,mode='constant',output='f')
        def sharp(f): a=adv(f); b=map_coordinates(a,D,order=1,mode='constant',output='f'); return np.clip(a+.5*map_coordinates(f-b,C,order=1,output='f'),0,1.3)
        r=list(EX.map(lambda j: j[0](j[1]),[(adv,u[0]),(adv,u[1]),(adv,u[2]),(sharp,s.heat),(sharp,s.soot)])); s.u=[q*(1-.12*dt) for q in r[:3]]
        new=np.maximum(0,r[3]-np.clip(s.burn*dt*(.55+.45*(1-r[3])),0,1)); s.soot=np.clip(r[4]*(1-.35*dt)+(r[3]-new)*.55*(r[3]<.45),0,1); s.heat=new; s.t+=dt
        return s.heat.astype('f2'),s.soot.astype('f2')
class Flames:
    COLS=16
    def __init__(s,name,n,box):
        "box = (width, depth, height) in the scene; the moment is laid out as slices side by side in one picture, read back as a solid"
        s.n=n; nx,ny,nz=n; s.rows=int(np.ceil(nz/s.COLS)); s.im=bpy.data.images.new(name,s.COLS*nx,s.rows*ny,float_buffer=True,is_data=True); s.A=np.zeros((s.rows*ny,s.COLS*nx,4),'f'); s.A[...,3]=1
        m=s.m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
        def k(ty,ins={},**kw):
            o=t.nodes.new(ty); [setattr(o,a,v) for a,v in kw.items()]
            for a,v in ins.items(): (t.links.new(v,o.inputs[a]) if hasattr(v,'node') else setattr(o.inputs[a],'default_value',v))
            return o
        M=lambda op,a,b=0.,c=0.: k('ShaderNodeMath',{0:a,1:b,2:c},operation=op).outputs[0]; V=lambda op,a,b,c=(0,0,0): k('ShaderNodeVectorMath',{0:a,1:b,2:c},operation=op).outputs[0]
        gen=k('ShaderNodeTexCoord').outputs['Generated']; s.drift=k('ShaderNodeVectorMath',{0:V('MULTIPLY',gen,(box[0],box[1],box[2]*.42)),1:(0,0,0)},operation='ADD')      # tongues finer than the grid: where it is looked up is pushed about, more up than across
        s.lick=k('ShaderNodeTexNoise',{'Vector':s.drift.outputs[0],'Scale':.42*72/box[0],'Detail':5.,'Roughness':.62},noise_dimensions='4D'); a=6.5/72
        g=k('ShaderNodeSeparateXYZ',{0:V('MINIMUM',V('MAXIMUM',V('ADD',gen,V('MULTIPLY',V('SUBTRACT',s.lick.outputs[1],(.5,.5,.5)),(a,a,a*2.6*box[0]/box[2]))),(.002,.002,.002)),(.998,.998,.998))}).outputs
        def look(z):
            r=M('FLOOR',M('DIVIDE',M('ADD',z,.001),s.COLS)); c=M('SUBTRACT',z,M('MULTIPLY',r,s.COLS)); return k('ShaderNodeTexImage',{0:k('ShaderNodeCombineXYZ',{0:M('DIVIDE',M('ADD',c,M('MULTIPLY_ADD',g[0],(nx-1.)/nx,.5/nx)),s.COLS),1:M('DIVIDE',M('ADD',r,M('MULTIPLY_ADD',g[1],(ny-1.)/ny,.5/ny)),s.rows)}).outputs[0]},image=s.im,interpolation='Cubic').outputs[0]
        z=M('MINIMUM',M('MULTIPLY',g[2],nz-1.01),nz-2.01); z0=M('FLOOR',z); e=k('ShaderNodeSeparateColor',{0:k('ShaderNodeMix',{0:M('SUBTRACT',z,z0),6:look(z0),7:look(M('ADD',z0,1.))},data_type='RGBA').outputs[2]}).outputs
        ramp=k('ShaderNodeValToRGB',{0:e[0]}); cr=ramp.color_ramp.elements; cr[0].position=.05; cr[0].color=(.10,.004,0,1); cr[1].position=1.; cr[1].color=(1,.62,.09,1)
        for p,c in((.35,(.50,.03,0,1)),(.6,(.95,.14,.006,1)),(.82,(1.,.38,.022,1))): q=cr.new(p); q.color=c
        up=lambda a,b,c,d: k('ShaderNodeMapRange',{0:g[2],1:a,2:b,3:c,4:d}).outputs[0]; hot=k('ShaderNodeMapRange',{0:e[0],1:.30,2:1.05,3:0.,4:1.},interpolation_type='SMOOTHSTEP').outputs[0]
        s.glow=k('ShaderNodeMath',{0:M('MULTIPLY',M('POWER',hot,1.5),up(.05,.62*62/box[2]*1.74,1.7,.6)),1:.45},operation='MULTIPLY')      # brightest near the pan, smoke darker higher up
        v=k('ShaderNodeVolumePrincipled',{'Color':(0,0,0,1),'Density':M('ADD',M('MULTIPLY',e[1],up(.15,.6,.10,.55)),M('MULTIPLY',M('POWER',e[0],1.6),.26*72/box[0])),'Emission Strength':s.glow.outputs[0],'Emission Color':ramp.outputs[0]}); t.links.new(v.outputs[0],k('ShaderNodeOutputMaterial').inputs['Volume'])
        bpy.ops.mesh.primitive_cube_add(size=1); s.o=bpy.context.object; s.o.name=name; s.o.scale=box; s.o.data.materials.append(m)
    def set(s,states,at,time,glow=.45,fade=1.,smoke=1.,top=9.):
        "one moment: at = place in the list of states (between two is fine), time in seconds for the finest tongues"
        i=int(min(max(at,0),len(states)-1.001)); w=min(1,max(0,at-i)); nx,ny,nz=s.n
        for c in(0,1):
            f=states[i][c].astype('f')*(1-w)+states[i+1][c].astype('f')*w; f*=fade*(smoke if c else 1.); f=gaussian_filter(f,.45 if c==0 else .8)
            if top<1: f*=np.clip((top-np.arange(nz)/nz)/.14,0,1)      # nothing drifts up behind the words
            for k in range(nz): r,q=divmod(k,s.COLS); s.A[r*ny:(r+1)*ny,q*nx:(q+1)*nx,c]=f[:,:,k].T
            if c==0: heat=float((f**2).sum())
        s.im.pixels.foreach_set(s.A.ravel()); s.im.update(); s.drift.inputs[1].default_value=(0,0,-time*9.); s.lick.inputs['W'].default_value=time*1.1; s.glow.inputs[1].default_value=glow; return heat
