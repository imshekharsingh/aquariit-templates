"""A pencil sketch becomes a lamp, and the lamp becomes a brand. 1 unit = 1 cm.
v/bin/python lamp.py still 0,5,9 50 8 | anim 0 468 8 [part parts].   Everything is set by update(t); there are no keyframes."""
from lib import *
import lib
DUR=16.6; NAME='hovlen'; LINE='Drawn to light.'
INTER=os.path.dirname(os.path.abspath(__file__))+'/fonts/'
S=reset(720,1280)
V=Vector
Y0=-22.; UP=5.                      # the lamp stands Y0 in front of the paper; the sketch sits UP higher on it
BASE=V((-7,0,0)); H=V((8.5,0,33)); RB=7.5; ST0=V((-7,0,.9))
D0=V((0,0,-1.)); D1=V((0,.70,.57)).normalized()
def LINEP(n=60):                     # the one line: up, round the bend, out to the head
    c=V((ST0.x+RB,0,H.z-RB)); return [tuple(ST0.lerp(V((ST0.x,0,c.z)),i/20)) for i in range(20)]+[(c.x-RB*math.cos(a),0,c.z+RB*math.sin(a)) for a in np.linspace(0,math.pi/2,40)]+[tuple(V((c.x,0,H.z)).lerp(H,i/16)) for i in range(1,17)]
AMB=(1.,.46,.12)
PALS={ # finish, bare metal, page, wall, dusk light, dusk sky
 'graphite':dict(en=(.040,.041,.045),me=(.80,.80,.81),pg=(.84,.835,.825),wl=(.12,.12,.122),dk=(.66,.71,.82),sk=(.18,.20,.24)),
 'white':dict(en=(.80,.795,.78),me=(.80,.80,.81),pg=(.80,.795,.785),wl=(.12,.12,.122),dk=(.66,.71,.82),sk=(.18,.20,.24))}
C=PALS[os.environ.get('PAL','white')]
rng=np.random.default_rng(4)

# ---------- materials
def val(m,name,v=0.):
    n=m.node_tree.nodes.new('ShaderNodeValue'); n.name=name; n.outputs[0].default_value=v; return n
paperM=mat('paper',C['pg'],.85); n=N(paperM); c=n.n('ShaderNodeTexCoord').outputs['Object']
n.bump(n.n('ShaderNodeTexNoise',{'Vector':c,'Scale':3.2,'Detail':3.}).outputs[0],.10,.05)
wallM=mat('wall',C['wl'],.9); n=N(wallM); n.bump(n.n('ShaderNodeTexNoise',{'Scale':.6,'Detail':4.}).outputs[0],.25,.2)
deskM=mat('desk',(.06,.05,.045),.42); n=N(deskM); c=n.n('ShaderNodeTexCoord').outputs['Object']
g=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeMapping',{'Vector':c,'Scale':(.05,1.1,1.)}).outputs[0],'Scale':1.,'Detail':5.}).outputs[0]
n.l(n.ramp(g,[(.3,(.030,.026,.026)),(.7,(.085,.068,.060))]),n.b.inputs['Base Color']); n.bump(g,.12,.05)
def graphite(name):
    m=mat(name,(.085,.085,.095),.6); n=N(m)
    f=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':26.,'Detail':2.}).outputs[0]
    a=val(m,'a',1.); n.l(n.math('MULTIPLY',n.ramp(f,[(.35,(.72,)*3),(.55,(1,)*3)]),a.outputs[0]),n.b.inputs['Alpha']); return m
penM,ghostM=graphite('pencil line'),graphite('ghost line'); wireM=mat('wire',(.045,.045,.055),.4)
def coated(name):
    "bare turned aluminium; the finish passes over it from the top (above the world height 'z' it is done)"
    m=mat(name,C['me'],.24,1.); n=N(m); z=val(m,'z',99.)
    p=n.n('ShaderNodeSeparateXYZ',{0:n.n('ShaderNodeNewGeometry').outputs['Position']})
    f=n.n('ShaderNodeMapRange',{'Value':n.math('SUBTRACT',p.outputs[2],z.outputs[0]),'From Min':0.,'From Max':.5}).outputs[0]
    n.l(n.n('ShaderNodeMix',{0:f,6:(*C['me'],1),7:(*C['en'],1)},data_type='RGBA').outputs[2],n.b.inputs['Base Color'])
    n.l(n.math('ADD',.24,n.math('MULTIPLY',f,.13)),n.b.inputs['Roughness']); dark=C['en'][0]<.3
    n.l(n.math('SUBTRACT',1.,n.math('MULTIPLY',f,.35 if dark else 1.)),n.b.inputs['Metallic'])
    return m
coatM=coated('enamel'); steelM=mat('steel',C['me'],.24,1.); darkM=mat('dark',(.05,.05,.055),.4,.6)
boardM=mat('board',(.86,.86,.84),.4); ledM=mat('led',(.95,.62,.16),.3,emit=0.,ecol=(1.,.60,.22)); cordM=mat('cord',(.05,.05,.052),.8)
dotM=mat('dot',(0,0,0),.5,emit=2.4,ecol=(1.,.27,.03)); bulbM=mat('bulb',(.92,.90,.86),.25,emit=0.,ecol=(1.,.80,.56)); inkM=mat('ink',(.03,.03,.04),.6)
def setv(m,k,v): m.node_tree.nodes['Principled BSDF'].inputs[k].default_value=v
def node(m,k,v): m.node_tree.nodes[k].outputs[0].default_value=v

# ---------- the room: a desk, a wall, one big sheet that hangs on the wall and runs out over the desk
R=5.; W=74.; PX=5.5; NX=8.5; TOP=82.
pr=[(-42.,.06),(-33,.06)]+[(-R+R*math.sin(a),R-R*math.cos(a)+.06) for a in np.linspace(0,math.pi/2,20)]+[(0.,z) for z in np.linspace(R+2,TOP,12)]
v=[];f=[]
for i,(y,z) in enumerate(pr):
    lift=.5*smooth(-y,34,42)**2
    v+=[(-W/2,y,z+lift*1.2),(0,y,z+lift*.4),(W/2,y,z+lift)]
    if i: a=3*(i-1); f+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
sheet=mesh('sheet',[(x+PX,y,z) for x,y,z in v],f,[paperM],sharp=80); so=sheet.modifiers.new('s','SOLIDIFY'); so.thickness=.06; so.offset=-1
mesh('wall',[(-200,.25,-10),(200,.25,-10),(200,.25,200),(-200,.25,200)],[(0,1,2,3)],[wallM])
rbox('desk',260,90,4,1,deskM,.3,z0=-4.02).location=(0,-44.7,0)
tapeM=mat('tape',(.74,.70,.60),.6,alpha=.8)
for x,r in((-W/2+2,38),(W/2-2,-36)):
    o=rbox('tape',7,2.2,.03,.05,tapeM,0); o.rotation_euler=(math.radians(90),math.radians(r),0); o.location=(x+PX,-.10,TOP-1.5)

# ---------- the drawing
def wob(p,k=.0):
    p=np.array(p,float); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); n=max(12,int(s[-1]/.35)); q=np.linspace(0,s[-1],n)
    p=np.stack([np.interp(q,s,p[:,i]) for i in range(3)],1)
    for i in(0,2):
        for w in(7.,3.1): p[:,i]+=k*(w/7)*np.sin(q*2*math.pi/w+rng.uniform(0,6.28))*rng.uniform(.5,1)
    return p
def seg(a,b,over=0.):
    a,b=V(a),V(b); d=(b-a).normalized(); return [tuple(a-d*over),tuple(b+d*over)]
def circ(c,r,a0=0,a1=360): return [(c[0]+r*math.cos(math.radians(a)),0,c[2]+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,48)]
TH=(-1.0,-2.6)                       # the head: a thin disc between these two depths below the pivot
def headout(rr=6.2): 
    a,b=TH; c=.62; q=[(-rr+c+.0,a)]+[(rr-c+c*math.sin(u),a-c+c*math.cos(u)) for u in np.linspace(0,math.pi/2,10)]+[(rr,b),(-rr,b)]+[(-rr+c-c*math.cos(u),a-c+c*math.sin(u)) for u in np.linspace(0,math.pi/2,10)]
    return [(H.x+x,0,H.z+z) for x,z in q]
def rrect(x0,x1,z0,z1,c): return [(x0,0,z0),(x0,0,z1-c)]+[(x0+c-c*math.cos(u),0,z1-c+c*math.sin(u)) for u in np.linspace(0,math.pi/2,8)]+[(x1-c+c*math.sin(u),0,z1-c+c*math.cos(u)) for u in np.linspace(0,math.pi/2,8)]+[(x1,0,z0),(x0,0,z0)]
BULB=H+V((0,0,-2.3)); c_=V((ST0.x+RB,0,H.z-RB))
ST=[('base',rrect(-14.5,.5,.05,.9,.3),1,'base'),('g1',seg((-7,0,-2),(-7,0,36.6)),.42,None),('g2',seg((-10.5,0,33),(16.8,0,33)),.42,None),('gc',circ(c_,RB,180,540),.42,None),('line',LINEP(),1.35,'line'),('piv',[(H.x-1.12,0,H.z-.92),(H.x-1.12,0,H.z+.92),(H.x+1.12,0,H.z+.92),(H.x+1.12,0,H.z-.92),(H.x-1.12,0,H.z-.92)],.9,'piv'),('head',headout(),1,'head'),
    ('g3',seg((H.x,0,36.4),(H.x,0,17.5)),.42,None),('c1',seg((H.x-6.2,0,30.4),(H.x-11.6,0,17.6)),.42,None),('c2',seg((H.x+6.2,0,30.4),(H.x+9.2,0,17.6)),.42,None),('dim',seg((-17,0,.05),(-17,0,33)),.42,None),('d1',seg((-17.7,0,.05),(-16.3,0,.05)),.42,None),('d2',seg((-17.7,0,33),(-16.3,0,33)),.42,None)]
T1=3.55                             # the page and its guide lines are ready; the film opens on the one line that becomes the lamp
strokes=[]
for nm,pt,w,part in ST:
    p=wob(pt); strokes.append(dict(n=nm,p=p,w=w,part=part,L=float(np.linalg.norm(np.diff(p,axis=0),axis=1).sum())))
late=[s for s in strokes if s['n'] in('piv','head','g3','c1','c2','dim','d1','d2')]; tot=sum(s['L']**.6+1.6 for s in late); t=2.0
for s in strokes: s['a'],s['b']=(-2.,-1.) if s['n']!='line' else (-.25,1.95)
for s in late: d=(s['L']**.6+1.6)/tot*(T1-2.0); s['a'],s['b']=t+d*.3,t+d; t+=d
for s in strokes:
    s['ink']=tube('ink_'+s['n'],s['p'],.052*s['w'],ghostM if s['part'] else penM,12); s['ink'].location=(0,-.05,UP)
    s['wire']=tube('wire_'+s['n'],s['p'],.062*s['w'],wireM,12) if s['part'] else None
def grow(o,a,b):
    o.hide_render=b-a<1e-3; o.data.bevel_factor_mapping_start=o.data.bevel_factor_mapping_end='SPLINE'; o.data.bevel_factor_start,o.data.bevel_factor_end=max(0,a),min(1,b)
def ease(x): return x*x*(3-2*x)
def pencil_at(t):
    "tip position on the page and how far it is lifted"
    prev=strokes[0]
    for s in strokes:
        if t<s['a']:
            if s is prev: return V(s['p'][0]),0.
            u=smooth(t,prev['b'],s['a']); return V(prev['p'][-1]).lerp(V(s['p'][0]),u),math.sin(math.pi*u)*1.1
        if t<=s['b']:
            q=ease((t-s['a'])/(s['b']-s['a']))*(len(s['p'])-1); i=int(q); j=min(i+1,len(s['p'])-1); return V(s['p'][i]).lerp(V(s['p'][j]),q-i),0.
        prev=s
    u=smooth(t,T1,T1+.42); return V(prev['p'][-1]).lerp(BULB,u),math.sin(math.pi*u)*1.6
# the pencil: tip at 0, body along +z
body=lathe('pencil',[(0,3.1),(.40,3.1),(.40,17.2),(0,17.2)],seg=6,m=mat('lacquer',(.03,.029,.03),.28,coat=.5),sharp=20)
cone=lathe('wood',[(0,.45),(.075,.45),(.40,3.1),(0,3.1)],seg=48,m=mat('wood',(.62,.42,.25),.6)); lead=lathe('lead',[(0,0),(.075,.45),(0,.46)],seg=24,m=mat('lead',(.04,.04,.045),.35))
end=lathe('end',[(0,17.2),(.40,17.2),(.40,18.0),(.3,18.2),(0,18.2)],seg=48,m=mat('cap',C['me'],.3,1.))
PEN=empty('PEN'); PEN.rotation_mode='QUATERNION'
for o in(body,cone,lead,end): o.parent=PEN

# ---------- the lamp
L=empty('LAMP'); L.location=(0,Y0,0)
def par(o,p=L): o.parent=p; return o
def turned(name,p,m,seg=192,ang=30): return lathe(name,p,seg=seg,m=m,sharp=ang)
def soft_edge(r,z,c,n=8): return [(r-c+c*math.sin(u),z-c+c*math.cos(u)) for u in np.linspace(0,math.pi/2,n)]
base=par(turned('base',[(0,.08),(7.2,.08),(7.42,.22),(7.42,.42)]+soft_edge(7.42,.9,.16)[::-1]+[(2.02,.9),(1.96,.84),(1.90,.9),(0,.9)],coatM)); base.location=BASE
trim=par(turned('trim',[(7.36,.26),(7.50,.29),(7.50,.37),(7.36,.40)],steelM)); trim.location=BASE
collar=par(turned('collar',[(0,.88),(.92,.88)]+soft_edge(.92,1.25,.10)[::-1]+[(0,1.25)],steelM)); collar.location=BASE
btn=par(turned('dial',[(0,.88),(1.18,.88),(1.18,.96),(1.10,1.0),(.98,.965),(0,.93)],mat('dial',(.60,.60,.61),.42,.35))); btn.location=BASE+V((4.7,0,0))
tubeo=par(tube('tube',LINEP(),.46,coatM,40)); cord=par(tube('cord',[tuple(V((-14.3,2.2,.32))+V((-3.4*i/6,2.4*math.sin(i/9),-.06*min(1,i/8)))) for i in range(60)],.17,cordM,16))
PIV=par(empty('PIV')); PIV.location=H; PIV.rotation_euler=(0,math.radians(90),0)   # a sleeve round the end of the arm
def end(sg):
    o=turned('pend',[(0,0),(.92,0),(.92,.86)]+soft_edge(.92,1.12,.09)[::-1][:-1]+[(.62,1.12),(.60,1.08),(.54,1.08),(.52,1.12),(0,1.12)],coatM); q=turned('pring',[(.875,.42),(.935,.42),(.935,.54),(.875,.54)],steelM); q.parent=o
    o.parent=PIV; o.rotation_euler=(0 if sg>0 else math.pi,0,0); return o
PE=[(end(1),1),(end(-1),-1)]
HEAD=par(empty('HEAD')); HEAD.location=H; HEAD.rotation_mode='QUATERNION'
R_=6.2; a_,b_=TH
def lay(name,p,m,rest): o=turned(name,p,m); o.parent=HEAD; o['rest']=rest; return o
neck=lay('neck',[(0,-.3),(.42,-.3),(.42,-1.05),(0,-1.05)],steelM,0.)
shell=lay('shell',[(0,a_)]+soft_edge(R_,a_,.62,14)+[(R_,b_+.06),(R_-.06,b_),(R_-.20,b_),(R_-.22,b_+.10),(R_-.22,a_-.75),(R_-.7,a_-.22),(0,a_-.22)],coatM,0.)
sink=lay('sink',[(0,-1.30),(5.3,-1.30),(5.3,-1.42),(0,-1.42)],steelM,2.2)
FINS=[]
for i in range(36):
    q=2*math.pi*i/36; o=rbox('fin',2.0,.10,.06,.03,steelM,0,z0=-1.30); o.parent=sink; o.location=(3.9*math.cos(q),3.9*math.sin(q),0); o.rotation_euler=(0,0,q); FINS.append(o)
board=lay('board',[(1.0,-1.46),(5.35,-1.46),(5.35,-1.56),(1.0,-1.56)],boardM,4.6)
for rr,nn in((4.7,36),(3.4,26),(2.1,16)):
    for i in range(nn): q=2*math.pi*i/nn; o=rbox('led',.34,.34,.09,.07,ledM,.015,z0=-1.65); o.parent=board; o.location=(rr*math.cos(q),rr*math.sin(q),0); o.rotation_euler=(0,0,q)
guide=lay('guide',[(5.42,-1.55),(5.62,-1.55),(5.62,-2.2),(5.1,-2.2),(5.42,-1.62)],steelM,7.0)
globe=lay('lens',[(0,-2.26),(5.7,-2.26),(5.76,-2.32),(5.76,-2.46),(5.7,-2.52),(0,-2.52)],bulbM,9.2); globe.visible_shadow=False
bezel=lay('bezel',[(5.74,-2.53),(5.96,-2.53),(5.96,-2.60),(5.90,-2.66),(5.78,-2.66),(5.74,-2.60)],steelM,11.2)
STACK=[sink,board,guide,globe,bezel]
# the light that leads the eye
dot=mesh('dot',*(lambda k:([(k*math.cos(b)*math.cos(a),k*math.cos(b)*math.sin(a),k*math.sin(b)) for b in np.linspace(-1.5,1.5,16) for a in np.linspace(0,6.2832,24,endpoint=False)],[(i*24+j,i*24+(j+1)%24,(i+1)*24+(j+1)%24,(i+1)*24+j) for i in range(15) for j in range(24)]))(.42),mats=[dotM]); dot.visible_shadow=False
def plight(name,r,col):
    l=bpy.data.lights.new(name,'POINT'); l.shadow_soft_size=r; l.color=col; return link(bpy.data.objects.new(name,l))
DL=plight('dotlight',.5,AMB); sp=bpy.data.lights.new('beam','SPOT'); sp.spot_size=math.radians(50); sp.spot_blend=.16; sp.shadow_soft_size=1.; sp.color=(1.,.79,.56); BL=link(bpy.data.objects.new('beam',sp)); BL.parent=HEAD; BL.location=(0,0,-2.9)
# the name, printed on the sheet
def text(s,size,font,at,m=inkM,sp=1.):
    c=bpy.data.curves.new(s,'FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.font=bpy.data.fonts.load(INTER+font); c.space_character=sp; c.extrude=.012; c.materials.append(m)
    o=link(bpy.data.objects.new(s,c)); o.location=at; o.rotation_euler=(math.radians(90),0,0); return o
MK=empty('MK')
def old_mark(cx,cz,k):
    "the whole lamp in one stroke, never lifted: foot, arms, head"
    def arc(c,r,a,b,n=14): return [(c[0]+r*math.cos(math.radians(q)),c[1]+r*math.sin(math.radians(q))) for q in np.linspace(a,b,n)]
    q=[(-5.6,0),(1.2,0),(-2.2,0),(-4.4,6.2),(1.5,10.6)]; p=[q[0],q[1]]+[(-2.2+.01,0.)]
    p=[(-3.,0),(-4.9,6.2),(1.6,12.2)]; foot=[(-6.8,0),(.8,0)]
    e=V((.42,0,-.91)).normalized(); u=V((.91,0,.42)).normalized(); h=V((1.6,0,12.2))
    dome=[h+u*(3.0*math.sin(a))+e*(5.8*(1-math.cos(a))) for a in np.linspace(0,math.pi/2,18)]; other=[h-u*(3.0*math.sin(a))+e*(5.8*(1-math.cos(a))) for a in np.linspace(math.pi/2,0,18)]
    p+=[(a.x,a.z) for a in dome+other]
    tube('mark foot',[(cx+(x+.4)*k,-.07,cz+z*k) for x,z in foot],(.30*k),inkM,10).parent=MK
    return tube('mark',[(cx+(x+.4)*k,-.07,cz+z*k) for x,z in p],(.30*k),inkM,10)
def pencil_line_mark(cx,cz,k):
    "the logo is the one line of the drawing, and the disc it carries"
    q=[(-4.6+0.,0)]+[(-4.6,z) for z in(2.,4.,6.4)]+[(-1.6-3.*math.cos(a),6.4+3.*math.sin(a)) for a in np.linspace(.05,math.pi/2,20)]+[(3.4,9.4)]
    for nm,p in(('foot',[(-7.4,0),(-1.8,0)]),('disc',[(.6,7.6),(6.2,7.6)])): tube('mark '+nm,[(cx+(x+.6)*k,-.07,cz+z*k) for x,z in p],.30*k,inkM,16).parent=MK
    return tube('mark',[(cx+(x+.6)*k,-.07,cz+z*k) for x,z in q],.30*k,inkM,16)
TXT=[pencil_line_mark(NX,61.,.72),text(NAME,8.3,'InterDisplay-Medium.otf',(NX,-.05,52.0),sp=.97), text(LINE,2.3,'InterDisplay-Medium.otf',(NX,-.05,47.6))]

# the sketch leaves the page: its three outlines fold into the three strokes of the logo
def even(p,n=160):
    p=np.array(p,float); q=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); return np.stack([np.interp(np.linspace(0,q[-1],n),q,p[:,i]) for i in range(3)],1)
def points(o): return [tuple(q.co)[:3] for q in o.data.splines[0].points] or [tuple(q.co) for q in o.data.splines[0].bezier_points]
logoM=mat('logo',(.03,.03,.04),.6); MO=[]
for nm,to,lag in(('line',TXT[0],0.),('head',[o for o in MK.children if 'disc' in o.name][0],.03),('base',[o for o in MK.children if 'foot' in o.name][0],.05)):
    s=[s for s in strokes if s['n']==nm][0]; A_=even(s['p'])+np.array([0,-.05,UP]); B_=even(points(to))
    if nm!='line': x=A_[:,0]; k=((x-x.min())/(x.max()-x.min()))[:,None]; B_=B_[0]*(1-k)+B_[-1]*k      # an outline folds flat into one stroke
    MO.append((tube('morph_'+nm,A_,.05,logoM,16),A_,B_,.052*s['w'],to.data.bevel_depth,lag,s))
MARKS=[TXT.pop(0),*MK.children]

# ---------- light and camera
bg=S.world.node_tree.nodes['Background']
sl=bpy.data.lights.new('sun','SUN'); sun=link(bpy.data.objects.new('sun',sl)); sl.angle=math.radians(1.6); sun.rotation_mode='QUATERNION'; SD=V((.62,.66,-.50)).normalized(); sun.rotation_quaternion=SD.to_track_quat('-Z','Y')
gob=mat('gobo',(.1,.1,.1),1)       # a window with bars, far to the left, only there for its shadow
def bar(x0,x1,z0,z1):
    c=V((3,0,26))-SD*95; u=V((SD.y,-SD.x,0)).normalized(); w=u.cross(SD).normalized(); w=w if w.z>0 else -w
    o=mesh('bar',[c+u*x+w*z for x,z in((x0,z0),(x1,z0),(x1,z1),(x0,z1))],[(0,1,2,3)],[gob]); o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False
for a in((-300,-21,-200,200),(19,300,-200,200),(-21,19,34,200),(-21,19,-200,-34),(-1.6,.6,-34,34),(-21,19,8,10),(-21,19,-15,-13)): bar(*a)
soft=area('soft',(-70,-80,75),(0,-8,24),70,1); rim=area('rim',(75,-30,60),(0,-15,20),30,1,(.75,.86,1.))
hero=area('hero',(-38,-62,58),(-1,-15,24),26,1,(1.,.90,.80))   # at night it lights the lamp only, never the page
kick=area('kick',(40,-40,40),(0,-15,24),9,1,(1.,.80,.62),sy=40)
LC=bpy.data.collections.new('lamp only'); 
for o in L.children_recursive: LC.objects.link(o)
for q in(hero,kick): q.light_linking.receiver_collection=LC
cam=camera(70)
CK=[(0,-3.6,0,13.5,29,-7,3),(.45,-3.2,0,18,29,-6.5,3),(.95,-1.6,0,27.5,30,-6,3),(1.4,1.2,0,31.5,31,-5,3),(2.1,4.6,0,30.5,35,-4,3),(3.1,3.2,0,26,50,-1,3),(4.2,1.4,0,23,57,0,3),(5.2,1.0,-14,20.5,58,3,4),(6.05,-5.2,Y0,6.5,30,10,15),(6.65,-5.6,Y0,9,26,13,13),
 (7.5,-4.6,Y0,22.5,25,15,8),(8.15,-1.6,Y0,29.,24,16,5),(8.8,6.6,Y0,31,24,17,1),(9.7,9.,Y0,26.6,28.5,19,-8),(10.9,9.,Y0,26.4,27.5,22,-8.5),(12.1,8.,Y0,28.2,26,20,-3),(13.1,1.8,Y0,19.2,58,15,4),(13.7,.6,Y0,16.5,54,15,7),(14.6,-3.4,Y0-2,3.7,23,14,21),(15.15,-3.4,Y0-2,3.7,22,14,21),
 (16.2,1.8,Y0,19.5,61,12,4),(17.5,5.2,-10,32.4,90,5,4),(20.2,5.2,-10,33.4,85,3.5,4)]
CAM=spline([q[0] for q in CK],[(q[1],q[2],q[3],math.log(q[4]),q[5],q[6]) for q in CK])
def pop(t,a,d=.32):                 # arrives, goes a touch too far, settles
    x=min(1,max(0,(t-a)/d)); return 1+2.2*(x-1)**3+1.2*(x-1)**2 if x>0 else 0.
eng=text(NAME,.95,'InterDisplay-Medium.otf',(0,0,0),m=mat('engraved',(.12,.12,.125),.5) if C['en'][0]>.3 else steelM); eng.rotation_euler=(0,0,0); eng.parent=L; eng.location=BASE+V((4.7,-3.1,.895))
A=dict(lift=4.3,land=5.3,drop=5.5,base=5.9,low=6.6,head=8.7,open=8.95,close=10.9,coat=12.25,dusk=13.45,click=15.0,turn=16.15)
DAY=1.
LP=[V(p) for p in LINEP()]; LS=np.concatenate([[0],np.cumsum([(b-a).length for a,b in zip(LP,LP[1:])])]); LL=LS[-1]
def online(u): x=u*LL; k=min(int(np.searchsorted(LS,x,side='right'))-1,len(LP)-2); return LP[k].lerp(LP[k+1],(x-LS[k])/(LS[k+1]-LS[k]))
def update(t):
    a=A; o=V((0,Y0,0))
    kl=smooth(t,a['low'],a['head'])
    for s in strokes:
        k=1. if t>s['b'] else ease(max(0,(t-s['a'])/(s['b']-s['a']))); grow(s['ink'],0,k)
        if s['wire']:
            u=smooth(t,a['lift'],a['land']); w=s['wire']; on=t>=a['lift']; w.location=(0,-.05+(Y0+.05)*u,UP*(1-u)+1.6*math.sin(math.pi*u)*(1-u))
            g={'base':smooth(t,a['base'],a['base']+.45),'line':kl,'piv':smooth(t,a['head'],a['head']+.2),'head':smooth(t,a['open'],a['open']+.5)}[s['part']]; grow(w,g,1 if on else 0)
    node(ghostM,'a',.95-.62*smooth(t,a['lift']-.02,a['lift']+.45)); node(penM,'a',.60-.30*smooth(t,a['lift'],a['land']))
    tip,up=pencil_at(t); w=smooth(t,T1+.62,T1+1.4)
    if t<7.: PEN.location=V((tip.x,-.10-up,tip.z+UP))+V((30,-26,16))*w; PEN.rotation_quaternion=V((.50+.03*math.sin(t*3.1),-.66,.40+.04*math.sin(t*4.3+1))).to_track_quat('Z','X')
    else: PEN.location=(4.,-53.,.45); PEN.rotation_quaternion=V((.96,.27,-.003)).to_track_quat('Z','X')
    # the light: page, base, along the line, into the head
    P1=BULB+o; wake=smooth(t,T1+.5,T1+.95); u=smooth(t,a['lift'],a['land']); q=V((BULB.x,-.25,BULB.z+UP)).lerp(P1,u)+V((0,0,1.6*math.sin(math.pi*u)*(1-u))); bc=ST0+o+V((0,0,.3))
    if t>a['drop']: x=min(1,(t-a['drop'])/(a['base']-a['drop'])); q=V((P1.x+(bc.x-P1.x)*smooth(x),Y0,P1.z+(bc.z-P1.z)*x*x))
    if t>a['low']: q=online(kl)+o
    if t>a['head']: q=(H+o).lerp(H+o+V((0,0,-1.7)),smooth(t,a['head']+.1,a['head']+.5))
    dot.location=q; hid=smooth(t,a['close'],a['close']+.5); s=wake*(1-hid); dot.scale=(max(s*.85,1e-4),)*3; dot.hide_render=s<.01 or t>=a['close']+.12   # the rising panel covers it from here
    DL.location=q+V((0,-1.0,0)); DL.data.energy=1300*s*(1-smooth(t,a['close'],a['close']+.15))*(1+.5*smooth(t,a['drop'],a['base']))
    b=pop(t,a['base'],.6); hb=smooth(t,a['base']+.1,a['base']+.6)
    for x in(base,trim): x.scale=(max(b,.001),max(b,.001),max(.12*min(1,b*3)+.88*hb,.001)); x.location=BASE+V((0,0,.085*(1-x.scale.z))); x.hide_render=b<=0
    pz=smooth(t,a['base']+.4,a['base']+.65); collar.scale=(max(pz,.001),)*3; collar.hide_render=pz<=0
    pb=smooth(t,a['coat']+.85,a['coat']+1.15); btn.hide_render=pb<=0; press=smooth(t,a['click']-.16,a['click'])*(1-.8*smooth(t,a['click']+.05,a['click']+.25)); btn.location=BASE+V((4.7,0,-.12*(1-pb)-.05*press)); eng.hide_render=pb<=0
    grow(tubeo,0,kl); grow(cord,0,smooth(t,a['base']+.5,a['base']+1.6))
    x=smooth(t,a['head']+.02,a['head']+.45)
    for ob,sg in PE: ob.hide_render=x<=0; ob.location=(0,0,sg*5.*(1-x)); ob.children[0].hide_render=x<=0
    # the head arrives as thin layers, held apart for a moment, then closes from the top down
    x=smooth(t,a['open'],a['open']+.55); HEAD.location=H; spread=x
    for i,ob in enumerate([neck,shell]+STACK):
        k=max(0,i-1); arrive=smooth(t,a['open']+.10*k,a['open']+.55+.10*k); shut=smooth(t,a['close']+.16*(k-1),a['close']+.42+.16*(k-1)) if k else 1.
        ob.location=(0,0,-ob['rest']*(1-shut)-3.*(1-arrive)); hr=arrive<=.02
        for z_ in(ob,*ob.children): z_.hide_render=hr
        ob.scale=(max(.02,arrive),)*3
    k=smooth(t,a['turn'],a['turn']+1.4); HEAD.rotation_quaternion=D0.to_track_quat('-Z','Y').slerp(D1.to_track_quat('-Z','Y'),k)
    node(coatM,'z',38-39.5*smooth(t,a['coat'],a['coat']+1.1)); setv(ledM,'Emission Strength',1.6*smooth(t,a['open']+.6,a['open']+1.)*(1-smooth(t,a['close']+.5,a['close']+.9)))
    # day, dusk, lamp
    n=smooth(t,a['dusk'],a['dusk']+1.25); on=smooth(t,a['click'],a['click']+.14)
    sl.energy=3.0*(1-n); sl.color=(1,.90-.10*n,.76-.12*n); soft.data.energy=26000*(1-n)+1900*n; soft.data.color=tuple((1-n)*a_+n*b_ for a_,b_ in zip((1.,.965,.92),C['dk'])); rim.data.energy=6000*(1-n)+8500*n; rim.data.color=tuple((1-n)*a_+n*b_ for a_,b_ in zip((.95,.95,1.),C['dk']))
    hero.data.energy=52000*n; kick.data.energy=22000*n
    bg.inputs[0].default_value=(*((1-n)*a_+n*b_ for a_,b_ in zip((.74,.76,.80),C['sk'])),1); bg.inputs[1].default_value=.34*(1-n)+.05*n
    setv(bulbM,'Emission Strength',7*on); BL.data.energy=78000*on
    k=smooth(t,a['turn']+1.38,a['turn']+1.85); setv(inkM,'Alpha',k)
    for x in TXT: x.hide_render=k<=0
    for x in MARKS: x.hide_render=True
    go=t>=a['turn']; g0=1-smooth(t,a['turn'],a['turn']+.7); setv(logoM,'Alpha',.33+.67*smooth(t,a['turn']+.35,a['turn']+1.2))
    for ob,A_,B_,r0,r1,lag,s in MO:
        u=smooth(t,a['turn']+.30+lag,a['turn']+1.38+lag); ob.hide_render=not go
        if go:
            s['ink'].hide_render=True; p=A_*(1-u)+B_*u; p[:,1]-=1.4*math.sin(math.pi*u); ob.data.splines[0].points.foreach_set('co',np.c_[p,np.ones(len(p))].ravel()); ob.data.bevel_depth=r0+(r1-r0)*u; ob.data.update_tag()
    if go:
        node(penM,'a',.30*g0); node(ghostM,'a',.33*g0)
        if g0<=0:
            for s in strokes: s['ink'].hide_render=True
    # camera
    x,y,z,h,az,el=(float(q_) for q_ in CAM(t)); h=math.exp(h)
    if INTRO is not None: k=smooth(INTRO,0,1.5); x,y,z,h,az,el=1.6+.3*k,Y0,20.6-.6*k,67-7*k,16-3*k,4.
    az,el=math.radians(az),math.radians(el); dist=h/2/math.tan(cam.data.angle_y/2)
    aim(cam,(x+dist*math.sin(az)*math.cos(el),y-dist*math.cos(az)*math.cos(el),z+dist*math.sin(el)),(x,y,z))
    c=cam.data; c.dof.use_dof=True; c.dof.focus_distance=dist-(.6 if t>5.6 else 0); c.dof.aperture_fstop=c.lens/1000/(.55*smooth(h,75,26)+.12)
    if SHOT:
        g,h,az,el,ap,rl=SHOT; g=V(g); az,el=math.radians(az),math.radians(el); dist=h/2/math.tan(c.angle_y/2)
        aim(cam,g+V((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*dist,g,rl); c.dof.use_dof=True; c.dof.focus_distance=dist-.8; c.dof.aperture_fstop=c.lens/1000/ap
SHOT=None
# ---------- the order of the film: first the finished lamp comes on in the evening, then how it got there
INTRO=None
from timing import CUT,DUR,OFF,old
def show(T):
    global INTRO
    INTRO=T if T<CUT else None; update(old(T)); INTRO=None
    if T<CUT and T>=OFF[0] or T>=OFF[1]:                      # a press: the light goes out (and the loop starts again in the dark)
        k=1-smooth(T,OFF[0] if T<CUT else OFF[1],(OFF[0] if T<CUT else OFF[1])+.10); setv(bulbM,'Emission Strength',7*k); BL.data.energy=78000*k
def glowlog(f,outdir):
    "where the light is in the picture and whether something hides it; post.py draws its halo there"
    import json; from bpy_extras.object_utils import world_to_camera_view as wc
    S.frame_set(f); update(SHOTS[[k for k in SHOTS if int(k[0])==f][0]][0] if SHOT else 0) if SHOT else show(f/FPS); bpy.context.view_layer.update(); q=dot.location.copy(); s=dot.scale.x if not dot.hide_render else 0.; c=wc(S,cam,q); v=0
    if s>.01:
        d=(cam.location-q); n=d.normalized(); hit=S.ray_cast(bpy.context.evaluated_depsgraph_get(),q+n*1.6,n,distance=d.length-4); v=0 if hit[0] and not hit[4].hide_render and hit[4].name!='bar' else 1
    open(f'{outdir}/glow_{f:04d}.json','w').write(json.dumps([c.x,1-c.y,s,v]))
def render(frames,outdir,pct=100,spp=None):
    S.render.resolution_percentage=pct
    if spp: S.cycles.samples=spp
    os.makedirs(outdir,exist_ok=True)
    for f in frames:
        p=f'{outdir}/f{f:04d}.png'; glowlog(f,outdir)
        if os.path.exists(p): continue
        t=time.time(); S.frame_set(f); show(f/FPS); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,1),flush=True)
lib.render=render
TB=float(next(t for t in np.arange(0,4,.01) if (lambda q:q[0].x>-3.2 and q[0].z>31 and q[1]==0)(pencil_at(t)) and any(s['n']=='line' and s['a']<t<s['b'] for s in strokes)))
SHOTS={ # the new stills: time, where the camera looks, picture height, turn, tilt, lens opening (cm), roll
 '1-line':(TB,(-.5,0,31.),30,-6,4,.5,0),'2-tube':(7.95,(-3.0,Y0,28.5),21,16,6,.8,0),'3-layers':(10.6,(9.0,Y0,25.6),27,20,-9,.6,0),
 '4-detail':(14.9,(-3.6,Y0-2,3.4),21,14,22,.8,0),'5-light':(14.9,(1.5,Y0,18.5),60,14,1.5,.5,0),'6-brand':(18.4,(5.2,-10,33.),92,4,4,.2,0)}
TURN={'7-a':(15.55,(5.2,Y0,29),44,10,3,.3,0),'8-b':(15.9,(5.2,Y0,29),44,10,3,.3,0),'9-c':(16.9,(5.2,Y0,29),44,10,3,.3,0)}; SHOTS.update(TURN)
def clash():
    "does any solid part pass through another one while it moves? (parts that are joined on purpose are left out)"
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get; bad={}
    def tree(ob):
        e=ob.evaluated_get(dg()); m=e.to_mesh(); M=ob.matrix_world; q=BVHTree.FromPolygons([M@v.co for v in m.vertices],[tuple(p.vertices) for p in m.polygons]); e.to_mesh_clear(); return q
    G=dict(shell=shell,sink=sink,board=board,guide=guide,lens=globe,bezel=bezel,arm=tubeo,base=base,sleeveL=PE[1][0],sleeveR=PE[0][0],fin0=FINS[0],cord=cord,pencil=body,page=sheet,neck=neck)
    ok={('board','fin0'),('sink','fin0'),('shell','neck'),('arm','sleeveL'),('arm','sleeveR'),('neck','sleeveL'),('neck','sleeveR'),('arm','base'),('arm','neck'),('sleeveL','sleeveR'),('base','cord'),('sink','neck')}
    for t in [*np.arange(5.4,12.3,.1),*np.arange(16.1,17.7,.1)]:
        update(float(t)); bpy.context.view_layer.update(); T={k:tree(o) for k,o in G.items() if not o.hide_render}; ks=list(T)
        for i,p in enumerate(ks):
            for q in ks[i+1:]:
                if (p,q) not in ok and (q,p) not in ok and T[p].overlap(T[q]): bad.setdefault((p,q),[]).append(round(float(t),1))
    return bad
def gap():
    "nearest distance between the arm's surface and the head through the turn, in cm"
    out=[]; vs=[ob for ob in [shell]+STACK]
    for t in np.arange(A['turn'],A['turn']+1.5,.05):
        update(float(t)); bpy.context.view_layer.update(); m=9
        inv=[(ob.matrix_world.inverted(),ob) for ob in vs]
        for p in LP[::1]:
            w=p+V((0,Y0,0))
            for i,ob in inv: ok,c,_,_=ob.closest_point_on_mesh(i@w); m=min(m,(c-i@w).length-.46)
        out.append(round(m,2))
    return out
if __name__=='__main__':
    if sys.argv[1]=='at': lib.render([round(float(x)*FPS) for x in sys.argv[2].split(',')],sys.argv[5],int(sys.argv[3]),int(sys.argv[4])); sys.exit()
    if sys.argv[1]=='gap': print('GAP',min(gap()),'CLASH',clash()); sys.exit()
    if sys.argv[1]=='shots':
        o=sys.argv[4]; os.makedirs(o,exist_ok=True); S.render.resolution_percentage=int(sys.argv[3]); S.cycles.samples=int(sys.argv[5])
        for k in SHOTS:
            if sys.argv[2]!='all' and k[0] not in sys.argv[2]: continue
            t,*q=SHOTS[k]; SHOT=q; f=round(t*FPS); glowlog(int(k[0]),o); t0=time.time(); S.frame_set(f); update(t); S.render.filepath=f'{o}/f{int(k[0]):04d}.png'; bpy.ops.render.render(write_still=True); print('FR',k,round(time.time()-t0,1),flush=True)
    else: main(DUR,'lamp')
