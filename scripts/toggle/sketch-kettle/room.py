"""The shared room of the sketch-to-product films: one curved sheet of paper, a wall, a desk, window light. 1 unit = 1 cm."""
from lib import *
INTER=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/fonts/'
V=Vector
def setup(page,desk,wall=(.12,.12,.122),px=0.,W=84.,TOP=84.,R=6.):
    S=reset(1080,1920); G=type('G',(),{})(); G.S=S
    p=mat('paper',page,.85); n=N(p); c=n.n('ShaderNodeTexCoord').outputs['Object']; n.bump(n.n('ShaderNodeTexNoise',{'Vector':c,'Scale':3.2,'Detail':3.}).outputs[0],.10,.05); G.paper=p
    w=mat('wall',wall,.9)
    d=mat('desk',desk[0],.42); n=N(d); c=n.n('ShaderNodeTexCoord').outputs['Object']
    g=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeMapping',{'Vector':c,'Scale':(.05,1.1,1.)}).outputs[0],'Scale':1.,'Detail':5.}).outputs[0]
    n.l(n.ramp(g,[(.3,desk[0]),(.7,desk[1])]),n.b.inputs['Base Color']); n.bump(g,.12,.05)
    pr=[(-42.,.06),(-33,.06)]+[(-R+R*math.sin(a),R-R*math.cos(a)+.06) for a in np.linspace(0,math.pi/2,20)]+[(0.,z) for z in np.linspace(R+2,TOP,12)]
    v=[];f=[]
    for i,(y,z) in enumerate(pr):
        v+=[(-W/2+px,y,z),(px,y,z),(W/2+px,y,z)]
        if i: a=3*(i-1); f+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    o=mesh('sheet',v,f,[p],sharp=80); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.06; q.offset=-1; G.sheet=o
    mesh('wallp',[(-200,.25,-10),(200,.25,-10),(200,.25,200),(-200,.25,200)],[(0,1,2,3)],[w])
    rbox('desk',260,90,4,1,d,.3,z0=-4.02).location=(0,-44.7,0)
    G.bg=S.world.node_tree.nodes['Background']; return G
def pencil(name='pencil line',a=.9,col=(.085,.085,.095)):
    m=mat(name,col,.6); n=N(m); f=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':26.,'Detail':2.}).outputs[0]
    v=m.node_tree.nodes.new('ShaderNodeValue'); v.name='a'; v.outputs[0].default_value=a
    n.l(n.math('MULTIPLY',n.ramp(f,[(.35,(.72,)*3),(.55,(1,)*3)]),v.outputs[0]),n.b.inputs['Alpha']); return m
def text(s,size,at,m,font='InterDisplay-Medium.otf',sp=.97):
    c=bpy.data.curves.new(s,'FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.font=bpy.data.fonts.load(INTER+font); c.space_character=sp; c.extrude=.012; c.materials.append(m)
    o=link(bpy.data.objects.new(s,c)); o.location=at; o.rotation_euler=(math.radians(90),0,0); return o
def sunlight(d,e,col,ang=1.6):
    l=bpy.data.lights.new('sun','SUN'); l.angle=math.radians(ang); l.energy=e; l.color=col; o=link(bpy.data.objects.new('sun',l)); o.rotation_mode='QUATERNION'; o.rotation_quaternion=V(d).normalized().to_track_quat('-Z','Y'); return o
def look(cam,g,h,az,el,ap,rl=0,near=.8):
    g=V(g); az,el=math.radians(az),math.radians(el); dist=h/2/math.tan(cam.data.angle_y/2)
    aim(cam,g+V((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*dist,g,rl); c=cam.data; c.dof.use_dof=True; c.dof.focus_distance=dist-near; c.dof.aperture_fstop=c.lens/1000/ap
def cat(P,n=90):
    "smooth curve through points, evenly spaced"
    from scipy.interpolate import CubicSpline
    P=np.array(P,float); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); q=CubicSpline(s,P,axis=0)(np.linspace(0,s[-1],n)); return q
def shot(S,name,out,spp=8):
    os.makedirs(out,exist_ok=True); S.cycles.samples=spp; S.render.filepath=f'{out}/{name}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('SHOT',name,round(time.time()-t,1),flush=True)
