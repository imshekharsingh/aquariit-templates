from cafe import *
END=5.7; NF=int(END*FPS)+2
# ---- motion.  z of every layer, lifted apart then stacked back one by one
def ease(t,a,b): return smooth(t,a,b)
def drop(t,a,d):   # falls, touches at a+d, tiny bounce
    if t<a: return 1.
    u=(t-a)/d
    if u<1: return 1-u*u
    w=t-a-d; return .035*math.exp(-w*13)*abs(math.sin(w*26))
WY=(744-674)*K        # the button starts this far too high, under the card
OUT,CL=1.95,3.42      # button leaves / button lands
DI,DH=2.98,3.72       # when the items card and the hero card fall
def state(t):
    up=ease(t,.45,1.55); fl=.25*math.sin(t*2.1)
    zi=.5+ up*(33+fl)*(drop(t,DI,.28) if t>=DI else 1); zh=.5+ up*(45-fl)*(drop(t,DH,.30) if t>=DH else 1)
    BG.location.z=-.02; IT.location.z=zi+1.85*(1-ease(t,2.0,2.6)); HE.location.z=zh
    # button: squeezed between the screen and the card, slides out, flies over, clicks into its slot
    a=ease(t,OUT,OUT+.62); b=1-drop(t,CL-.30,.30) if t>=CL-.30 else 0; zb=.5+up*13; peak=.5+30
    z=zb+(peak-zb)*ease(t,OUT+.18,OUT+.95); z=z if t<CL-.30 else .5+(peak-.5)*(1-b)
    y0=pos(0,777)[1]; press=1.15*math.exp(-((t-4.45)/.075)**2)
    PA.location=(0,y0+WY*(1-a)-9*math.sin(math.pi*a)*.5,z-press); PA.rotation_euler=(-.30*math.sin(math.pi*ease(t,OUT,CL-.1)),.10*math.sin(math.pi*ease(t,OUT+.1,CL)),0)
    q=ease(t,4.50,4.86); PA.location.z-=0; DN.location=(0,y0,.5+.06-press*0-2.2*(1-q)) ; 
    # paid: the button turns over like a tile
    if t>=4.46: PA.rotation_euler=(math.pi*ease(t,4.50,4.95),0,0); DN.rotation_euler=(math.pi*ease(t,4.50,4.95)-math.pi,0,0); h=7*math.sin(math.pi*ease(t,4.50,4.95)); c=math.pi*ease(t,4.50,4.95); m=.85; PA.location=(0,y0+m*math.sin(c),.5+h+m-m*math.cos(c)-press); DN.location=(0,y0+m*math.sin(c-math.pi),.5+h+m-m*math.cos(c-math.pi)-press)
    s=.03+.97*(ease(t,.55,1.5)); s2=.03+.97*ease(t,.65,1.6)
    for o,v in((CUP,s),(COO,s2),(JUI,s2)): o.scale=(.74,.74,.55*v) if o is JUI else (1,1,v)
KP=spline([0,.45,1.5,2.4,3.2,4.0,5.7],[(4,-88,258),(3,-96,248),(-112,-196,122),(-62,-214,112),(44,-204,136),(62,-184,172),(40,-164,204)])
KT=spline([0,.45,1.5,2.4,3.2,4.0,5.7],[(0,-4,0),(0,-5,0),(4,4,17),(3,-6,17),(0,-10,12),(3,-4,4),(3,-3,2)])
cam=camera(46); cd=cam.data; cd.dof.use_dof=True; cd.clip_start=1; cd.clip_end=6000
def cams(t):
    a,b=KP(t),KT(t); aim(cam,a,b,float(np.interp(t,[0,.45,1.5,3.2,4.2],[-5,-5,3,-2,-4]))); d=(Vector(b)-Vector(a)).length; cd.dof.focus_distance=d-12*smooth(t,.6,1.5)
    cd.dof.aperture_fstop=cd.lens/1000/float(np.interp(t,[0,.5,1.5,3.4,4.6],[4,4,6,6,4.5]))
PH.rotation_euler=(0,0,0)
for f in range(NF):
    t=f/FPS; state(t); cams(t)
    for o in(BG,HE,IT,PA,DN): key(o,f,'location','rotation_euler')
    for o in(CUP,COO,JUI): key(o,f,'scale')
    turned=ease(t,4.50,4.95)>.5; DN.children[0].hide_render=not turned; PA.children[0].hide_render=turned; DN.children[0].keyframe_insert('hide_render',frame=f); PA.children[0].keyframe_insert('hide_render',frame=f)
    GO.location=gc+gu*3*math.sin(t*1.1)+gv*2*math.sin(t*1.7); key(GO,f,'location'); key(cam,f,'location','rotation_quaternion'); cd.dof.keyframe_insert('focus_distance',frame=f); cd.dof.keyframe_insert('aperture_fstop',frame=f)
S.render.use_motion_blur=True; S.render.motion_blur_shutter=.5
if __name__=='__main__': main(None,'web')
