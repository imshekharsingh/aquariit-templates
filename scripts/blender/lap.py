"""Shut the laptop down every night, or just close the lid?  python3 lap.py still <t,..> <pct> [spp] | anim <a> <b> <spp> <part> <parts>"""
import sys,os,time,shutil; ARGV=sys.argv; sys.argv=[ARGV[0]]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'techlook'))
from pad_parts import *
from soft import woven,cushion,loop
FPS=24; DUR=29.25; N_=round(DUR*FPS); e=lambda t,a,b: float(smooth_np((t-a)/(b-a))); mix=lambda a,b,k: np.array(a,float)*(1-k)+np.array(b,float)*k
def names(): return set(s.collection.objects)
n0=names()
m_=nbump(mat('swd',TEAL,.42,coat=.25,coat_r=.3),60,.08,.005); th=np.linspace(0,math.pi/2,24); pf=[(-70.,0.)]+[(16+12*math.sin(q),12*(1-math.cos(q))) for q in th]+[(28.,80.)]; SW=mesh('sw_',[(x,y,z) for y,z in pf for x in(-90,90)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pf)-1)],[m_])
lamp((0,-3,1),k=.90); area('wallglow',(6,11,10),(3,26,9),5,420,(1,.62,.32))
def show(E,on): [setattr(o,'hide_render',not on) for o in E.children_recursive]
def group(name):
    "everything made between group(name) and .done() hangs on one empty"
    E=empty(name); q=names()
    def done(): [setattr(o,'parent',E) for o in names()-q-{E} if o.parent is None]; return E
    return done
def far(tgt,az,el,wide,foc=None,fs=.9,dist=55.):
    "a long lens from far away: near and far things keep their size; wide = how much of the desk fits across"
    a_,b_=math.radians(az),math.radians(el); T_=np.array(tgt,float); shoot(T_+dist*np.array((math.sin(a_)*math.cos(b_),-math.cos(a_)*math.cos(b_),math.sin(b_))),T_,20.25*dist/wide,foc or tuple(tgt),fs)
def hop(t,a,b,n,h=.22): u=min(max((t-a)/(b-a),0),1)*n; i=min(int(u),n-1); v=u-i; w=v*v*(3-2*v); return (i+w)/n, h*4*v*(1-v)
INK=mat('ink',(.03,.04,.05),.6); CRM=sm('crm',(.90,.84,.72),.42,.25); FT_=bpy.data.fonts.load(f'{HERE}/../../cover/InterDisplay-Bold.otf'); GAP=mat('gap',(.004,.004,.005),.9); BLK=mat('blk',(.012,.013,.016),.10,coat=1.,coat_r=.03)
def fine(m,lo,hi,sc=3.):
    "a blasted metal or moulded surface: a grain too small to count and a shine that is not the same everywhere"
    k=N(m); co=k.n('ShaderNodeTexCoord').outputs['Object']; k.l(k.ramp(k.n('ShaderNodeTexNoise',{'Vector':co,'Scale':sc,'Detail':5.}).outputs[0],[(.3,(lo,)*3),(.7,(hi,)*3)]),k.b.inputs['Roughness']); return nbump(m,260,.08,.0012)
ALU=fine(mat('alu',(.60,.61,.63),.36,1.),.345,.375,9.); KEYM=fine(mat('key',(.022,.024,.030),.5,coat=.10,coat_r=.4),.46,.58); LEG=mat('leg',(.80,.80,.78),.6); PAD_=fine(mat('pad',(.52,.53,.55),.26,1.),.25,.275,9.); CELL=fine(mat('cell',(.030,.033,.040),.42,coat=.25,coat_r=.3),.36,.50)
area('soft',(-4.5,9,10),(0,0,0),7,260,(1,.93,.84),sy=1.6)
def word(t,size,m,loc,rx=0,al='CENTER',ex=.0015):
    q=bpy.data.curves.new('wd','FONT'); q.body=t; q.font=FT_; q.size=size; q.align_x=al; q.align_y='CENTER'; q.extrude=ex; q.materials.append(m); o=link(bpy.data.objects.new('wd',q)); o.location=loc; o.rotation_euler=(rx,0,0); return o
def put(o,x,y,z,p=None):
    o.location=(x,y,z)
    if p: o.parent=p
    return o
def glow(n,c,st): m=emis(n,c,st); return m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
W_,D_,R_=7.,4.75,.30
# ---- the laptop: a tray, a top with the keys, a lid. BASE holds it all, TOP lifts off
BASE=empty('base'); TOP=empty('top'); TOP.parent=BASE; q0=names()
lib.rbox('bot',W_,D_,.045,R_,ALU,.02).location=(0,0,.05); plate('wall',rr(0,0,W_/2-.012,D_/2-.012,R_),[rr(0,0,W_/2-.10,D_/2-.10,R_-.08)[::-1]],.165,.09,.012,ALU)
for x in(-2.9,2.9):
    for y in(-1.95,1.95): put(lib.rbox('ft',.7,.10,.06,.05,GAP,.01),x,y,0)
for y,w in((1.35,.34),(.80,.34),(.30,.20)): o=put(lib.rbox('prt',.02,w,.075,.008,GAP,0),-W_/2-.003,y,.13); o=put(lib.rbox('prt',.02,w,.075,.008,GAP,0),W_/2+.003,y,.13)
[setattr(o,'parent',BASE) for o in names()-q0]; q0=names()
KX,KY0,KY1=3.02,.08,2.02
plate('deck',rr(0,0,W_/2-.012,D_/2-.012,R_),[rr(0,(KY0+KY1)/2,KX,(KY1-KY0)/2,.09)[::-1],rr(0,-1.13,1.22,.84,.10)[::-1]],.280,.010,.012,ALU)
put(lib.rbox('well',2*KX+.1,KY1-KY0+.1,.02,.05,GAP,0),0,(KY0+KY1)/2,.225); put(lib.rbox('tp',2.42,1.66,.03,.09,PAD_,.008),0,-1.13,.262)
o=lathe('hng',[(0,-2.2),(.075,-2.2),(.075,2.2),(0,2.2)],m=GAP,seg=48); o.rotation_euler=(0,math.pi/2,0); o.location=(0,2.24,.275)
g=[]                                                             # speaker holes, both sides of the pad
for sx in(-1,1):
    for i in range(12):
        for j in range(5): g.append((sx*(1.72+i*.12),-.42-j*.12-.3))
ROWS=[(['esc']+['']*11+['','PWR'],[1.]*14),(list('`1234567890-=')+['del'],[1.]*13+[1.]),(['tab']+list('QWERTYUIOP[]')+['\\'],[1.35]+[1.]*12+[.65]),(['caps']+list('ASDFGHJKL;\'')+['enter'],[1.6]+[1.]*11+[1.4]),(['shift']+list('ZXCVBNM,./')+['shift'],[2.05]+[1.]*10+[1.95]),(['fn','ctrl','','alt','','alt','ctrl','<','>'],[1.,1.,1.,1.,5.4,1.15,1.15,1.15,1.15])]
PWR=None; U_=(2*KX-.08)/14; y=KY1-.05
for r,(ks,ws) in enumerate(ROWS):
    h=.215 if r==0 else .325; x=-KX+.04
    for t,w in zip(ks,ws):
        w=w*U_; o=lib.rbox('k',w-.055,h-.045,.055,.045,KEYM,.012,seg=5); o.location=(x+w/2,y-h/2,.262)
        if t=='PWR':
            PWR=o; PWM,PWE=glow('pw',(1.,.16,.010),.3); a=[tube('pi',[(.045*math.sin(q),.045*math.cos(q),.058) for q in np.linspace(.6,2*math.pi-.6,30)],.0075,PWM,seg=6),tube('pi',[(0,.015,.058),(0,.06,.058)],.0075,PWM,seg=6)]; [setattr(b,'parent',o) for b in a]
        elif t:
            l=word(t,.125 if len(t)==1 else .086,LEG,(0,0,.0568),ex=.0016); l.data.resolution_u=24; l.parent=o
        x+=w
    y-=h
for x_,y_ in g: put(lathe('sp',[(0,.2935),(.021,.2935),(.021,.280),(0,.280)],m=GAP,seg=14),x_,y_,0)
[setattr(o,'parent',TOP) for o in names()-q0 if o.parent is None]
LID=empty('lid'); LID.parent=TOP; LID.location=(0,2.24,.305); q0=names(); H_=4.55
put(lib.rbox('ls',W_,H_,.085,R_,ALU,.022),0,-H_/2+.02,.012); put(lib.rbox('lg',W_-.05,H_-.05,.012,R_-.02,BLK,.004),0,-H_/2+.02,.002)
SW,SH=6.62,4.08; SC,SCE=None,None
m=bpy.data.materials.new('scr'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.004,.004,.005,1); b.inputs['Roughness'].default_value=.12
im=nt.nodes.new('ShaderNodeTexImage'); DESK=[bpy.data.images.load(f'{HERE}/lap_{q}.png') for q in('desk','plain')]; im.image=DESK[0]; SCI=im; nt.links.new(im.outputs[0],b.inputs['Emission Color']); SCE=b.inputs['Emission Strength']
y0,y1=-.27,-.27-SH; SC=mesh('sc',[(-SW/2,y0,-.0005),(SW/2,y0,-.0005),(SW/2,y1,-.0005),(-SW/2,y1,-.0005)],[(0,1,2,3)],[m],smooth=False); uv=SC.data.uv_layers.new(); 
for lp in SC.data.loops: c=SC.data.vertices[lp.vertex_index].co; uv.data[lp.index].uv=((c.x+SW/2)/SW,(y0-c.y)/SH)
put(lathe('cam',[(0,-.002),(.028,-.002),(.028,.004),(0,.004)],m=mat('lens',(.01,.02,.05),.05,coat=1.),seg=30),0,-H_+.11,0)
[setattr(o,'parent',LID) for o in names()-q0 if o.parent is None]
# ---- inside: a board with a chip and the memory, a fan, the battery
IN=empty('in'); IN.parent=BASE; q0=names()
PCBD=nbump(mat('pcbd',(.010,.028,.034),.38,coat=.4,coat_r=.25),60,.05,.002); plate('pcb',rr(-.75,1.20,2.45,.92,.12),[],.115,.012,.006,PCBD)
CG,CGE=glow('cg',(1.,.14,.008),3.); MG,MGE=glow('mg',(1.,.14,.008),3.); [setattr(m_.node_tree.nodes['Principled BSDF'].inputs['Base Color'],'default_value',(.030,.034,.036,1)) for m_ in(CG,MG)]; NICK=fine(mat('nick',(.66,.65,.62),.30,1.),.28,.36,2.)
put(lib.rbox('sub',1.02,1.02,.05,.05,sm('subm',(.02,.05,.055),.4),.008),-.15,1.20,.13); put(lib.rbox('ihs',.72,.72,.07,.07,NICK,.02),-.15,1.20,.18); word('chip',.27,INK,(-.15,1.20,.2515))
for j,y_ in enumerate((1.62,.80)):
    for i in range(2): put(lib.rbox('mem',.56,.62,.07,.03,CHIP,.012),-2.55+i*.68,y_,.13)
put(lib.rbox('mlb',1.24,.40,.012,.05,CRM,.003),-2.21,1.21,.200); word('memory',.27,INK,(-2.21,1.22,.2125)) 
def frame_(cx,cy,hw,hh,m,z=.137): P_=rr(cx,cy,hw,hh,.09); return tube('gl',[(x,y,z) for x,y in P_+[P_[0]]],.016,m,seg=8)
frame_(-.15,1.20,.62,.62,CG); frame_(-2.21,1.21,.78,.82,MG)
for i in range(7): tube('tr',[(-1.40,.96+i*.075,.130),(-.80,.96+i*.075,.130)],.008,BRASS,seg=6)
gR=np.random.default_rng(6)
for i in range(120):
    x,y=gR.uniform(-3.05,1.55),gR.uniform(.40,2.0)
    if abs(x+.15)<.74 and abs(y-1.2)<.74 or abs(x+2.21)<.90 and abs(y-1.21)<.90 or -1.45<x<-.75 and .85<y<1.55: continue
    big=i%9==0; o=lib.rbox('smd',.20 if big else .075,.14 if big else .04,.05 if big else .03,.01,(TINM,BRASS,CHIP)[i%3] if not big else CHIP,.005,seg=3); o.location=(x,y,.13); o.rotation_euler=(0,0,(i%2)*math.pi/2)
o=tube('hp',[(-.15+.0,1.62,.235),(.4,1.66,.235),(1.2,1.70,.235),(1.75,1.78,.235),(2.4,1.98,.235)],.055,COPR,seg=14); o.scale=(1,1,.8); o.location.z=.045
plate('fh',rr(2.38,1.02,.80,.80,.22),[[(2.38+.68*math.cos(a),1.02+.68*math.sin(a)) for a in np.linspace(0,2*math.pi,80)[:-1]][::-1]],.17,.06,.012,DARK); put(lathe('fbk',[(0,.095),(.70,.095),(.70,.10),(0,.10)],m=GAP,seg=80),2.38,1.02,0)
for i in range(26): put(lib.rbox('fn',.018,.10,.11,.004,COPR,0,seg=2),1.66+i*.058,2.03,.12)
[setattr(o,'parent',IN) for o in names()-q0 if o.parent is None]
FAN=empty('fan'); FAN.parent=IN; FAN.location=(2.38,1.02,.115); q0=names(); lathe('fc',[(0,.10),(.20,.10),(.235,.07),(.235,0),(0,0)],m=GRIP,seg=60)
lathe('fcd',[(0,.103),(.07,.103),(.07,.09),(0,.09)],m=OR,seg=40)
for i in range(21):
    a=2*math.pi*i/21; P_=[((.22+.42*u)*math.cos(a+.55*u),(.22+.42*u)*math.sin(a+.55*u)) for u in np.linspace(0,1,8)]; mesh('fb',[(x,y,z) for x,y in P_ for z in(.01,.095)],[(2*k,2*k+1,2*k+3,2*k+2) for k in range(7)],[GRIP]).modifiers.new('s','SOLIDIFY').thickness=.014
[setattr(o,'parent',FAN) for o in names()-q0 if o.parent is None]; q0=names()
for i,x in enumerate((-2.12,0,2.12)): put(lib.rbox('cell',2.02,1.92,.15,.12,CELL,.045),x,-1.20,.10)
word('battery',.30,CRM,(0,-1.62,.2515)); tube('cb',[(-1.1,-.22,.20),(-1.1,.05,.20),(-1.0,.30,.16)],.03,OR,seg=10); tube('cb',[(-1.0,-.22,.20),(-1.0,.05,.20),(-.9,.30,.16)],.03,GAP,seg=10)
put(lib.rbox('gs',1.56,.32,.02,.10,GAP,.006),0,-1.08,.246); BG=mat('bg',(1.,.17,.012),.6,emit=.18,ecol=(1.,.13,.006),spec=.2); BAR=lib.rbox('bar',1.44,.20,.012,.05,BG,.004); BAR.location=(0,-1.08,.264); me=BAR.data
for v in me.vertices: v.co.x+=.72
BAR.location.x=-.72
[setattr(o,'parent',IN) for o in names()-q0 if o.parent is None]
# ---- the lid setting, as pieces standing just off the screen (y runs down the screen)
SET=empty('set'); SET.parent=LID; q0=names(); CARD_=mat('cd',(.050,.085,.095),.8,spec=.15); 
def flat(o): o.rotation_euler=(math.pi,0,0); return o
TXT,_=glow('txt',(.95,.90,.80),.9); DIM,_=glow('dim',(.55,.62,.62),.35); DARKT=mat('dkt',(.02,.03,.03),.6); PIL=mat('pil',(1.,.17,.012),.6,emit=.16,ecol=(1.,.13,.006),spec=.2); YC=y0-SH/2
flat(put(lib.rbox('sb',5.3,2.9,.02,.22,CARD_,.008),0,YC,-.003)); flat(word('When I close the lid',.44,TXT,(0,YC-.92,-.028)))
flat(put(lib.rbox('sb2',4.5,.62,.012,.31,mat('cd2',(.020,.040,.046),.95,spec=0.),.004),0,YC-.13,-.022)); flat(put(lib.rbox('sb2',4.5,.62,.012,.31,bpy.data.materials['cd2'],.004),0,YC+.66,-.022))
PILL=flat(lib.rbox('pl',4.5,.62,.02,.31,PIL,.008)); PILL.location=(0,YC-.13,-.030); flat(word('Do nothing',.34,TXT,(0,YC-.13,-.054))); flat(word('Sleep',.34,TXT,(0,YC+.66,-.054)))
[setattr(o,'parent',SET) for o in names()-q0 if o.parent is None]
# ---- forty open tabs, still there
TABS=[]; TB_=empty('tabs'); TB_.parent=LID; q0=names(); TC=[mat(f'tc{i}',c,.6,emit=.12,ecol=c,spec=.2) for i,c in enumerate(((.85,.78,.66),(.05,.28,.28),(1.,.13,.006),(.30,.42,.42)))]
for r in range(8):
    for c in range(5): o=flat(lib.rbox('tb',1.12,.40,.03,.08,TC[int(gR.integers(4))],.012)); x,yy=-2.56+c*1.28,y1+.36+r*.48; o.location=(x,yy,-.004); d=lathe('td',[(0,.0),(.06,.0),(.06,.036),(0,.036)],m=DARKT,seg=24); flat(d); d.parent=o; d.rotation_euler=(0,0,0); d.location=(-.38,0,.0); l=lib.rbox('tl',.55,.05,.036,.02,DARKT,0,seg=3); l.parent=o; l.location=(.05,0,0); TABS.append((o,x,yy))
[setattr(o,'parent',TB_) for o in names()-q0 if o.parent is None]
LON=[(o,o.data.energy) for o in bpy.data.objects if o.type=='LIGHT']
SHOTS=(0,5.6,11.3,14.9,17.3,24.3,29.25)
def lid(a): LID.rotation_euler=(-math.radians(a),0,0)
def frame(t):
    i=min(sum(t>=x-1e-6 for x in SHOTS)-1,len(SHOTS)-2); tl=t-SHOTS[i]; L=SHOTS[i+1]-SHOTS[i]; q=e(tl,-.3,L); show(TOP,i!=2); show(SET,i==4); show(TB_,i==5); TOP.location=(0,0,0); lid(0); SCE.default_value=0; CGE.default_value=MGE.default_value=1.7; PWR.location.z=.262; BAR.scale.x=.9; show(IN,i in(1,2)); BASE.rotation_euler=(0,0,0)
    SCI.image=DESK[i==3]; PWE.default_value=.35
    if i==0:
        k=e(tl,3.65,4.95); a=78-40*e(tl,-.55,1.05)+74*e(tl,1.25,2.75); PWE.default_value=.3+2.2*e(tl,1.6,2.6)*(1-k); lid(a*(1-k)); SCE.default_value=1.0*(1-e(tl,4.35,4.8)); far(mix((0,.55,1.75),(0,.0,.55),e(tl,3.4,5.3)),mix(-20,-14,q),mix(15,24,e(tl,3.2,5.4)),mix(8.9,8.4,q),fs=1.4)
    elif i==1:
        k=e(tl,.15,1.75); TOP.location=(0,0,7.0*k+17*e(tl,.9,3.0)); off=e(tl,1.75,2.9); FAN.rotation_euler=(0,0,-(9*min(tl,1.7)+9*(max(0,min(tl,3.6)-1.7)-max(0,min(tl,3.6)-1.7)**2/3.8))); CGE.default_value=1.7*(1-off); MGE.default_value=1.9-.6*(.5+.5*math.cos(2*math.pi*tl/2.4))*off; far(mix((0,0,1.1),(0,.10,.15),k),mix(-14,-4,q),mix(30,60,k),mix(8.9,7.7,q),(0,.8,.2),1.4)
    elif i==2:
        CGE.default_value=0; MGE.default_value=1.6; BAR.scale.x=.9-.22*e(tl,.5,2.9); far(mix((-.62,.0,.2),(-.72,-.02,.2),q),mix(-7,-4,q),mix(54,57,q),mix(5.5,5.1,q),fs=1.2)
    elif i==3:
        lid(112); pr=e(tl,.32,.46)*(1-e(tl,.70,.90)); PWR.location.z=.262-.030*pr; SCE.default_value=1.0*(1-e(tl,.55,.95)); x,y=PWR.location.x,PWR.location.y; far(mix((x-.55,y-.18,.30),(x-.42,y-.12,.30),q),mix(-22,-17,q),mix(38,35,q),mix(2.3,2.05,q),(x,y,.31),1.6)
    elif i==4:
        lid(100); k=e(tl,1.15,1.65); SCE.default_value=1.-.78*k; SET.scale=(max(k,.01),)*3; SET.location=(0,YC*(1-k),0); PILL.location.y=YC-.13+.79*e(tl,5.15,5.75); far(mix(mix((0,2.0,2.15),(0,2.2,2.3),q),(0,2.6,2.55),e(tl,3.5,5.0)),mix(-12,-4,q),mix(13,10,q),mix(mix(9.0,8.4,q),6.5,e(tl,3.5,5.0)),(0,2.6,2.5),1.6)
    else:
        k=e(tl,.0,1.05); lid(8+100*k); SCE.default_value=.15*k
        for n,(o,x,yy) in enumerate(TABS): u=e(tl,.80+.04*n,1.1+.04*n); o.scale=(max(.01,u),)*3; o.location=(x,yy,-.004-.03*math.sin(math.pi*u))
        far(mix((0,.6,1.3),(0,1.2,1.95),e(tl,.2,1.6)),mix(9,4,q),mix(20,14,k),mix(9.0,8.3,q),fs=1.4)
if __name__=='__main__':
    a=ARGV; pct=int(os.environ.get('BL_PCT','100')); out=os.environ.get('BL_OUT','/tmp/bl')
    if a[1]=='still': D=out+'/zstill'; shutil.rmtree(D,ignore_errors=True); F=[float(x) for x in a[2].split(',')]; pct=int(a[3]); spp=int(a[4]) if len(a)>4 else 8; jobs=[(x,f'{D}/t{x:06.2f}.png') for x in F]
    else: D=out+'/fr_lap'; spp=int(a[4]); jobs=[(f/FPS,f'{D}/f{f:04d}.png') for f in range(int(a[2])+int(a[5]),min(int(a[3]),N_),int(a[6]))]
    os.makedirs(D,exist_ok=True); s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=pct; s.cycles.samples=spp
    for t,p in jobs:
        if os.path.exists(p): continue
        t0=time.time(); s.frame_set(round(t*FPS)); frame(t); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',p[-9:-4],round(time.time()-t0,2),flush=True)
