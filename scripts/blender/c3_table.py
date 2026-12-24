"soft daylight table: the menu sample's light, colours and materials for real objects. 1 unit = 1 cm"
import os, sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
import random
S=reset(1080,1920); S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.look='None'; rnd=random.Random(2)
MIST=mat('table',(.40,.55,.62),.75,sheen=.2); VERM=mat('verm',(1.,.075,.02),.38,coat=.35); BUTTER=mat('butter',(1.,.60,.14),.42,coat=.25); INK=mat('ink',(.012,.028,.045),.4,coat=.3); WHITE=mat('white',(.86,.88,.90),.5); PEARL=mat('pearl',(.90,.90,.86),.25,coat=1.,coat_r=.06)
STEEL=mat('steel',(.78,.80,.83),.24,1.); k=N(STEEL); tc=k.n('ShaderNodeTexCoord').outputs['Object']; n_=k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeMapping',{'Vector':tc,'Scale':(1.2,38.,38.)}).outputs[0],'Scale':1.,'Detail':3.}).outputs[0]; k.l(k.ramp(n_,[(.3,(.18,)*3),(.7,(.36,)*3)]),k.b.inputs['Roughness']); k.bump(n_,.025,.01)
def woodm(name='pine',a=(.80,.53,.30),b=(.62,.36,.17),axis=0,sc=.55):
    m=mat(name,a,.55,coat=.08); k=N(m); tc=k.n('ShaderNodeTexCoord').outputs['Object']; s=[2.4*sc]*3; s[axis]=.12*sc
    mp=k.n('ShaderNodeMapping',{'Vector':tc,'Scale':s}).outputs[0]; n=k.n('ShaderNodeTexNoise',{'Vector':mp,'Scale':1.,'Detail':2.,'Distortion':.6}).outputs[0]
    w=k.math('FRACT',k.math('MULTIPLY',n,9.)); fi=k.n('ShaderNodeTexNoise',{'Vector':k.n('ShaderNodeMapping',{'Vector':tc,'Scale':[x*14 for x in s]}).outputs[0],'Scale':1.,'Detail':3.}).outputs[0]
    k.l(k.ramp(k.math('ADD',k.math('MULTIPLY',w,.75),k.math('MULTIPLY',fi,.3)),[(.1,a),(.8,tuple((x*.45+y*.55) for x,y in zip(a,b))),(1.,b)]),k.b.inputs['Base Color']); k.bump(fi,.12,.02)
    # the cut end: faint year rings, no map
    g=k.n('ShaderNodeSeparateXYZ',{'Vector':tc}); u,v=[c for i,c in enumerate(g.outputs) if i!=axis]; nr=k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeTexCoord').outputs['Normal']}).outputs[axis]
    r=k.math('SQRT',k.math('ADD',k.math('POWER',k.math('ADD',u,3.),2.),k.math('POWER',k.math('ADD',v,5.),2.))); ring=k.math('FRACT',k.math('MULTIPLY',r,2.1)); sp=k.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':16.,'Detail':2.}).outputs[0]
    end=k.ramp(k.math('ADD',k.math('MULTIPLY',ring,.6),k.math('MULTIPLY',sp,.4)),[(.1,tuple(x*.88 for x in a)),(.7,tuple(x*.78 for x in a)),(1.,tuple(x*.66 for x in a))]); old=k.b.inputs['Base Color'].links[0].from_socket
    mx=k.n('ShaderNodeMix',data_type='RGBA'); k.l(k.math('GREATER_THAN',k.math('ABSOLUTE',nr),.8),mx.inputs[0]); k.l(old,mx.inputs[6]); k.l(end,mx.inputs[7]); k.l(mx.outputs[2],k.b.inputs['Base Color']); return m
PINE=woodm()
def plane(name,x0,x1,y0,y1,z,m): return mesh(name,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],[m],smooth=False)
plane('table',-900,900,-900,900,0,MIST)
def plate(name,loops,depth,m,bevel=.02):
    "flat plate in xy from outline + holes (lists of points), thickness depth, z 0..depth"
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=max(1e-4,depth/2-bevel); c.bevel_depth=bevel; c.bevel_resolution=3; c.offset=-bevel
    for L in loops:
        s=c.splines.new('POLY'); s.points.add(len(L)-1); s.use_cyclic_u=True
        for p,(x,y) in zip(s.points,L): p.co=(x,y,0,1)
    c.materials.append(m); o=link(bpy.data.objects.new(name,c)); o.location.z=depth/2; return o
def rrect(x0,x1,y0,y1,r,seg=10):
    P=[]
    for cx,cy,a0 in((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)):
        P+=[(cx+r*math.cos(math.radians(a0+90*i/seg)),cy+r*math.sin(math.radians(a0+90*i/seg))) for i in range(seg+1)]
    return P
sun=bpy.data.lights.new('sun','SUN'); sun.energy=2.7; sun.angle=.10; sun.color=(1,.93,.84); so=link(bpy.data.objects.new('sun',sun)); so.rotation_mode='QUATERNION'
def light(d=(.62,-.55,-.72),k=1.):
    so.rotation_quaternion=Vector(d).to_track_quat('-Z','Y')
    area('key',(-14*k,14*k,17*k),(0,0,0),12*k,2300*k*k,(1,.96,.92)); area('kick',(16*k,-8*k,6*k),(0,0,0),7*k,500*k*k,(1,.78,.64))
bg=S.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.78,.88,1,1); bg.inputs[1].default_value=.6
CAM=camera(60); cd=CAM.data; cd.dof.use_dof=True
def view(p,t,lens,foc,ap,roll=0):
    "ap = lens opening in cm: bigger is softer"
    aim(CAM,Vector(p),Vector(t),roll); cd.lens=lens; cd.dof.focus_distance=(Vector(foc)-Vector(p)).length; cd.dof.aperture_fstop=lens/1000/(ap/1.)
def shoot(out,pct=50,spp=12): S.render.resolution_percentage=pct; S.cycles.samples=spp; S.render.filepath=out; bpy.ops.render.render(write_still=True)

def clear(m):
    "light passes through this glass, so what is behind it is lit instead of black"
    t=m.node_tree; b=t.nodes['Principled BSDF']; o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); lp=t.nodes.new('ShaderNodeLightPath'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader'); tr.inputs[0].default_value=(.93,.97,.97,1)
    mm=t.nodes.new('ShaderNodeMath'); mm.operation='MAXIMUM'; t.links.new(lp.outputs['Is Shadow Ray'],mm.inputs[0]); t.links.new(lp.outputs['Is Diffuse Ray'],mm.inputs[1]); t.links.new(mm.outputs[0],mx.inputs[0]); t.links.new(b.outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0]); return m

# Turns Out's own table: sage green with cream and forest
SAGE=mat('sage',(.27,.40,.27),.78,sheen=.2); bpy.data.objects['table'].data.materials[0]=SAGE; CREAM=mat('cream',(.88,.80,.64),.36,coat=.4); FOREST=mat('forest',(.012,.060,.040),.42,coat=.3)
