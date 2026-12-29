"""Shared by the films from January: helpers and the phone that stands in front of the camera. Used by scenes4.py and later."""
W3=lambda t,c,size,m,cat,al='CENTER': reg(word(t,c,size,m,(math.pi/2,0,0),al,.02),cat,'bw')
def setg(g,M_):
    for o in dict.fromkeys(g): o.matrix_world=M_@BASEM[o.pass_index]
SC_=lambda k: mathutils.Matrix.Scale(k,4)
def key(m,cat):
    return [tor('kr',.36,.095,(0,0,0),(math.radians(90),0,0),m,cat),B('ks',(0,0,-.93),(.15,.15,1.16),m,cat,.02),B('kt',(.2,0,-1.38),(.3,.13,.14),m,cat,.01),B('kt',(.17,0,-1.10),(.24,.13,.14),m,cat,.01)]
def lockcopy():
    g=[]
    for o in LOCK: c=o.copy(); c.data=o.data; bpy.context.collection.objects.link(c); g.append(reg(c,CAT[o.pass_index],NAME[o.pass_index]))
    return g
glow=mat('blank',(1,1,1),.9,emit=1.2,ecol=(1,1,1)); PW,PH=1.22,1.62
PHO=[B('phf',(sx*(PW/2+.03),0,0),(.06,.05,PH+.12),glow,'navy',.015) for sx in(-1,1)]+[B('phf',(0,0,sz*(PH/2+.03)),(PW,.05,.06),glow,'navy',.015) for sz in(-1,1)]
PHO+=[B('phb',(0,0,PH/2-.13),(PW,.03,.26),glow,b=0),W3('https://',(-.42,-.03,PH/2-.135),.18,dark,'navy','LEFT'),B('ink',(.42,-.025,PH/2-.14),(.16,.01,.035),dark,b=0)]
MSK=[box('msk',c,d,glow,0) for c,d in(((-3.05-PW/2,.01,0),(6,.02,12)),((3.05+PW/2,.01,0),(6,.02,12)),((0,.01,3.05+PH/2),(PW+.3,.02,6)),((0,.01,-3.05-PH/2),(PW+.3,.02,6)))]
for o in MSK: o.pass_index=sheet.pass_index; o.hide_render=True
bpy.context.view_layer.update(); MB={o.name:o.matrix_world.copy() for o in MSK}
def phone(scale,up=.06):                                       # where the phone stands, in front of the camera as it is now
    M_=TR(*cam.location)@cam.rotation_euler.to_matrix().to_4x4()@TR(0,up,-4)@RX(-90)@SC_(scale)
    for o in PHO: o.matrix_world=M_@BASEM[pi_(o)]
    for o in MSK: o.matrix_world=M_@MB[o.name]
    return M_

def armof():
    MA=DAY[2][0].data.materials[0] or DAY[2][0].material_slots[0].material
    return [cyl('arm',.085,1,(0,0,0),(0,0,0),MA,'fake'),B('hand',(0,0,0),(.22,.20,.22),MA,'fake',.09)]
def reach(g,a,b):                                              # an arm from shoulder a to hand b
    a,b=Vector(a),Vector(b); v=b-a; g[0].matrix_world=TR(*((a+b)/2))@v.to_track_quat('Z','Y').to_matrix().to_4x4()@mathutils.Matrix.Diagonal((1,1,v.length,1)); g[1].matrix_world=TR(*b)
    for o in g: o.hide_render=False
