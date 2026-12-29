"""A living room at night, seen from the sofa: a TV over a low cabinet with a small globe lamp, and in front of us a table with popcorn and the remote,
and a blanket over our knees. One picture plus light-only pictures, for web reel 138 (TV menus).
    python3.13 scripts/blender/sofa.py <samples> <percent> <out folder> [all|base]
sofa.png (screen and lamp off), sofa-glow.png (only the screen's light), sofa-lamp.png (only the lamp's), sofa-key.png (only the remote's button):
white light, no contrast curve: tint each in the page and add it with mix-blend-mode: screen. sofa.json: corners of the screen, 540x960 css px, clockwise from top left."""
import sys,os
A=sys.argv[1:];sys.argv=[sys.argv[0],'sofa',A[0],A[1],A[2],'all']
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import objectset as O
from objectset import *
R=random.Random(4)
def flat(o,x,y,z,turn=0):      # lays something built standing up (z is up) on a surface: y is up in the room
    o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(turn),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X');return o
def blanket(m):                # two knees under a knitted blanket, close to us and soft
    def h(x,y):                # x across, y away from us
        k=0
        for cx,cy,a,w,l in((-1.02,.10,1.0,.62,1.25),(.92,.22,.92,.60,1.2)): k=max(k,a*math.exp(-((x-cx)/w)**2-((y-cy)/l)**2))+.16*min(k,a*math.exp(-((x-cx)/w)**2-((y-cy)/l)**2))
        f=.05*math.sin(5.2*x+2.1*y+1.3*math.sin(2.3*y))+.035*math.sin(9.*x-3.*y+2*math.sin(1.7*x))
        return k+f*(.5+.9*math.exp(-(x/.8)**2))
    o=grid('blanket',7,4.4,420,280,h,m);return o
def sofa():
    sky(NIGHT,.13);Y=.74;T=-1.62
    slab('wall',60,60,1,.1,plaster('ink',(.017,.020,.029),.30),0,z=-2.6)
    wd=wood('oak',(.016,.009,.006),(.085,.048,.028),.42,(.2,1.3,1.3));bk=mat('black',(.010,.010,.012),.35,coat=.3);al=brushed('alu',(.045,.048,.055),.42)
    slab('case',5.10,2.98,.16,.07,al,.03,0,Y,-.10);scr=slab('scr',5.03,2.91,.06,.05,glassm(),.01,0,Y,.0);face(scr,4.98,2.86,.031)
    slab('foot',1.9,.05,.9,.02,al,.015,0,T+.03,-.3);slab('neck',.34,.9,.10,.03,al,.02,0,T+.4,-.35)
    slab('top',11,.13,2.6,.03,wd,.02,0,T-.07,-.55);slab('box',10.6,1.7,2.1,.03,bk,.02,0,T-1.0,-.75)
    for i in range(77): slab('s%d'%i,.095,1.62,.12,.02,wd,.012,-5.3+i*.14,T-1.0,.32)
    fl=mat('floor',(.016,.014,.014),.4,coat=.2,coat_r=.3);table(fl,T-2.0,14,-3)
    # the lamp: a milk glass globe on a brass ring, small enough to stand under the TV
    G['globe']=gl=mat('globe',(.16,.145,.12),.35,coat=.4,coat_r=.1);br=brushed('brass',(.32,.20,.085),.28);X,Z=-1.98,.18
    turned('ring',[(0,0),(.17,0),(.19,.03),(.17,.10),(.13,.11),(0,.11)],br);flat(bpy.data.objects['ring'],X,T,Z)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=.335,location=(X,T+.40,Z));o=bpy.context.object;o.data.materials.append(gl);smooth_(o,60)
    for k,(w,h,c) in enumerate(((.95,.11,(.05,.012,.012)),(.86,.09,(.05,.043,.032)),(.76,.10,(.012,.022,.04)))): slab('bk%d'%k,w,h,.62,.02,mat('bk%d'%k,c,.6),.01,1.95+.03*k,T+(.055,.155,.25)[k],.10)
    # the table in front of us: popcorn and the remote
    C=-1.72;tb=lib.rbox('tb',7.6,2.5,.14,.45,wood('nut',(.020,.011,.007),(.075,.041,.024),.30,(.25,1.2,1.2)),.04);flat(tb,0,C-.14,4.15)
    clay=mat('clay',(.030,.034,.044),.45,coat=.3,coat_r=.25);grain(clay,60,.06,.006)
    flat(lathe('bowl',[(0,0),(.30,0),(.34,.05),(.62,.26),(.80,.52),(.835,.56),(.80,.575),(.76,.53),(.58,.28),(.3,.09),(0,.08)],seg=192,m=clay,sharp=40),1.02,C,3.95)
    pc=mat('corn',(.5,.4,.2),.62,sss=.2);n=N(pc);ns=n.n('ShaderNodeTexNoise',{'Vector':n.n('ShaderNodeTexCoord').outputs['Object'],'Scale':1.6,'Detail':3.});n.l(n.ramp(ns.outputs[0],[(.36,(.24,.115,.022)),(.50,(.30,.21,.085)),(.62,(.34,.27,.155))]),n.b.inputs['Base Color']);K=popped(R,pc)
    def corn(x,y,z,e): c=link(bpy.data.objects.new('c',K[R.randrange(5)]));c.location=(x,y,z);c.scale=(e,)*3;c.rotation_euler=[R.uniform(0,6.28) for _ in range(3)]
    for i in range(120):
        q=math.sqrt((i+.5)/120)*.68;a=i*2.39996
        for lay in range(2): corn(1.02+q*math.cos(a+lay),C+.55+(1-(q/.8)**2)*.26+R.uniform(-.03,.03)-lay*.06,3.95+q*math.sin(a+lay),.115*R.uniform(.82,1.15))
    for x,z in((-.02,4.35),(-.12,3.62),(-1.75,3.4)): corn(x,C+.08,z,.11)
    # a mug, half drunk: somebody sits here
    mg=mat('mug',(.10,.085,.065),.38,coat=.4,coat_r=.15);grain(mg,70,.05,.005);mx,mz=.02,3.02
    flat(lathe('mug',[(0,0),(.185,0),(.215,.03),(.225,.12),(.225,.46),(.215,.485),(.200,.47),(.196,.12),(0,.10)],seg=160,m=mg,sharp=50),mx,C,mz);flat(lathe('tea',[(0,.36),(.197,.36)],seg=96,m=mat('tea',(.05,.018,.006),.08,coat=1.)),mx,C,mz)
    tube('ear',[Vector((mx-.215-.15*math.sin(math.pi*i/14)**.8,C+.10+.29*i/14,mz+.03)) for i in range(15)],.030,mg,14)
    # the remote: a slim bar with one round pad, turned a little towards the bowl
    rm=soft('remote',(.030,.032,.038),.38);tn=14;x0,z0=-.90,3.72
    def on(o,x,y,h): a=math.radians(tn);return flat(o,x0+x*math.cos(a)-y*math.sin(a)*1.,C+h,z0-(x*math.sin(a)+y*math.cos(a)),tn)
    on(lib.rbox('rbar',.56,1.5,.13,.26,rm,.05,16),0,0,.0)
    pad=mat('pad',(.012,.012,.015),.3,coat=.5,coat_r=.1);on(lathe('ringpad',[(.115,0),(.215,0),(.212,.022),(.118,.022),(.115,0)],m=pad),0,.38,.13);on(turned('dot',[(0,0),(.105,0),(.10,.022),(0,.026)],rm),0,.38,.13)
    G['key']=ky=mat('key',(.30,.27,.22),.4)
    v=[(-.02,.062,0),(.040,0,0),(-.02,-.062,0)];tri=mesh('arrow',[(a,b,0) for a,b,_ in v],[(2,1,0),(0,1,2)],[ky],smooth=False);on(tri,.160,.38,.154)
    for i,(x,y) in enumerate(((-.12,.02),(.12,.02),(-.12,-.19),(.12,-.19))): on(turned('b%d'%i,[(0,0),(.07,0),(.066,.02),(0,.024)],pad),x,y,.13)
    # the blanket over our knees
    wl=mat('wool',(.03,.02,.02),.95,sheen=.25);n=N(wl);tc=n.n('ShaderNodeTexCoord').outputs['Object'];sp=n.n('ShaderNodeSeparateXYZ',{0:tc})
    def band(a,k,lo): return n.math('LESS_THAN',n.math('FRACT',n.math('ADD',n.math('MULTIPLY',a,k),20.3)),lo)      # a woven check: wide bands both ways, one thin line
    pl=n.math('ADD',n.math('MULTIPLY',n.math('ADD',band(sp.outputs[0],1.25,.5),band(sp.outputs[1],1.25,.5)),.3),n.math('MULTIPLY',n.math('MAXIMUM',band(n.math('ADD',sp.outputs[0],.2),1.25,.05),band(n.math('ADD',sp.outputs[1],.2),1.25,.05)),.4))
    n.l(n.ramp(pl,[(.0,(.004,.005,.009)),(.3,(.030,.012,.013)),(.6,(.105,.030,.022)),(.95,(.26,.18,.10))]),n.b.inputs['Base Color'])
    w1=n.n('ShaderNodeTexWave',{'Vector':tc,'Scale':16.,'Distortion':.6});w2=n.n('ShaderNodeTexWave',{'Vector':tc,'Scale':16.,'Distortion':.6});w2.bands_direction='Y';n.bump(n.math('MULTIPLY',w1.outputs[1],w2.outputs[1]),.5,.02)
    bl=blanket(wl);flat(bl,0,-1.36,7.55)
    L('moon',(-7,7,7),(0,-1,1),2.2,2.2,330,(.62,.76,1));L('rim',(6.5,4,1),(1,-1.4,3),1.2,6,260,(.50,.68,1));L('strip',(-3,8,10),(0,Y,0),3,.7,12,(.8,.9,1));L('low',(1,1.5,-1.4),(0,-1.7,4.5),5,1.,50,(.60,.74,1),False)
    cam(7,0,D=10.,blur=.035,focus=0)
def off(keep=()):
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.hide_render=True
    sky((0,0,0),0)
def lit(m,k): b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1,1,1,1);b.inputs['Emission Strength'].default_value=k
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True);O.s=s=reset(1080,1920,SPP);s.render.resolution_percentage=PCT;sofa();bpy.context.view_layer.update()
    json.dump([[round(v,2) for v in(lambda c:(c.x*540,(1-c.y)*960))(wcv(s,s.camera,p))] for p in G['quad']],open(OUT+'sofa.json','w'))
    O.shot('sofa.png')
    if A[3:]==['base']:sys.exit()
    off();s.view_settings.view_transform='Standard';s.view_settings.look='None';g=G['screen'].data.materials[0]
    lit(g,5.);w=L('wash',(0,.74,-1.0),(0,.74,-9),4.98,2.86,680,(1,1,1),False);b=L('bounce',(0,5.5,8.5),(0,-1.5,3.5),5,3,75,(1,1,1),False);G['screen'].visible_camera=False;O.shot('sofa-glow.png');G['screen'].visible_camera=True;lit(g,0);w.hide_render=b.hide_render=True
    lit(G['globe'],7.);O.shot('sofa-lamp.png');lit(G['globe'],0)
    lit(G['key'],40.);O.shot('sofa-key.png')
