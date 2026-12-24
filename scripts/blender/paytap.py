"""Web trial "Pay does nothing": a closed cookie banner at opacity 0 still lies over the button and takes every tap; visibility: hidden removes it.
The invisible banner is a real sheet of glass over the button. The tap is a small white touch disc, never a hand."""
from cafe import *
# ---- the story clock, in seconds (from the voice)
TAPS=(-.06,.55,1.12,2.0)                 # taps on the flat screen that do nothing
SHOW,LIFT,UP=2.72,3.2,4.3               # the banner shows where it lies, then rises straight up off the button
HITS=(7.75,8.4,9.02)                     # taps seen from the side, stopped by the banner
CODE,LINE=9.75,11.05                     # the rule slides in / its new line lands
WIPE,WEND=12.5,13.35                     # the banner goes
LAND=14.42; FLIP=LAND+.2                 # the tap reaches the button
END=16.9; NF=int(END*FPS)+2
GZ,TX=21.,3.                             # height of the banner when lifted; where the taps fall across the button
def ease(t,a,b): return smooth(t,a,b)
# ---- the glass banner: see-through, with its design printed on it, lit along its edge
W,H=361*K,208*K; GX,GY=pos(196.5,628+104)
def val(k,x): v=k.n('ShaderNodeValue'); v.outputs[0].default_value=x; return v
def glass(name,edge):
    m=bpy.data.materials.new(name); m.use_nodes=True; k=N(m); t=m.node_tree; t.nodes.remove(k.b); out=t.nodes['Material Output']
    vis=val(k,1.); vis.name='vis'; thr=val(k,99.); thr.name='thr'
    xyz=k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object']}).outputs
    fres=k.n('ShaderNodeLayerWeight',{'Blend':.18}).outputs['Fresnel']
    a=k.math('ADD',.045,k.math('MULTIPLY',fres,.5))
    if edge: a=k.math('ADD',a,.55)
    body=k.n('ShaderNodeBsdfPrincipled',{'Base Color':(.62,.93,.90,1) if edge else (.86,.97,1.,1),'Roughness':.06,'Emission Color':(.45,.95,.92,1),'Emission Strength':.35 if edge else .05})
    sh=body.outputs[0]
    if not edge:
        mp=k.n('ShaderNodeMapping',{'Vector':k.n('ShaderNodeTexCoord').outputs['Object'],'Location':(.5,.5,0),'Scale':(1/W,1/H,1)}).outputs[0]
        im=k.n('ShaderNodeTexImage',{'Vector':mp},extension='CLIP'); im.image=bpy.data.images.load(f'{UI}/pop.png')
        ink=k.n('ShaderNodeBsdfPrincipled',{'Base Color':im.outputs[0],'Emission Color':im.outputs[0],'Emission Strength':.35,'Roughness':.18}).outputs[0]; al=im.outputs['Alpha']
        up=k.math('GREATER_THAN',k.n('ShaderNodeSeparateXYZ',{'Vector':k.n('ShaderNodeNewGeometry').outputs['Normal']}).outputs[2],.5); al=k.math('MULTIPLY',al,up)
        sh=k.n('ShaderNodeMixShader',{0:al,1:sh,2:ink}).outputs[0]; a=k.math('MAXIMUM',a,al)
    # wipe: everything above thr is gone, with a warm glowing line where it goes
    d=k.math('SUBTRACT',thr.outputs[0],xyz[1]); keep=k.math('GREATER_THAN',d,0.); band=k.math('MULTIPLY',keep,k.math('LESS_THAN',d,1.5))
    glow=k.n('ShaderNodeEmission',{'Color':(1.,.42,.06,1),'Strength':3.}).outputs[0]
    sh=k.n('ShaderNodeMixShader',{0:band,1:sh,2:glow}).outputs[0]; a=k.math('MULTIPLY',k.math('MAXIMUM',a,band),k.math('MULTIPLY',keep,vis.outputs[0]))
    clear=k.n('ShaderNodeBsdfTransparent').outputs[0]; k.l(k.n('ShaderNodeMixShader',{0:a,1:clear,2:sh}).outputs[0],out.inputs['Surface']); return m,vis,thr
gf,v1,h1=glass('gf',False); ge,v2,h2=glass('ge',True)
GL=rbox('glass',W,H,1.3,30*K,ge,.18,seg=14); GL.data.materials.append(gf); GL.modifiers['b'].material=0
for p in GL.data.polygons:
    if abs(p.normal.z)>.9: p.material_index=1
GL.parent=PH
# ---- the rule, on its own plate, and the line that fixes it
dark=mat('plate',(.012,.016,.024),.3,coat=.6); amb=mat('amb',(1.,.46,.06),.3,coat=.6)
CD=slab('code',24,430,345,264,26,1.8,dark); LN=slab('line',32,430+130,329,56,14,1.2,amb); CD.parent=LN.parent=PH
for n in('code','line'):              # the words keep their own light, so they read in any shadow
    k=N(bpy.data.materials[n]); im=[x for x in k.t.nodes if x.type=='TEX_IMAGE'][0]; k.l(im.outputs[0],k.b.inputs['Emission Color']); k.b.inputs['Emission Strength'].default_value=.45 if n=='code' else .12; k.b.inputs['Coat Weight'].default_value=0; k.b.inputs['Roughness'].default_value=.75; k.b.inputs['Specular IOR Level'].default_value=.15
# ---- the tap: a white touch disc and the ring it sends out
def see(name,al,st,col=(1,1,1)):
    m=bpy.data.materials.new(name); m.use_nodes=True; k=N(m); out=m.node_tree.nodes['Material Output']; m.node_tree.nodes.remove(k.b); v=val(k,al); v.name='vis'
    k.l(k.n('ShaderNodeMixShader',{0:v.outputs[0],1:k.n('ShaderNodeBsdfTransparent').outputs[0],2:k.n('ShaderNodeEmission',{'Color':(*col,1),'Strength':st}).outputs[0]}).outputs[0],out.inputs['Surface']); return m,v
dm,dv=see('disc',.0,1.15); em,ev=see('rim',.0,1.,(.015,.05,.06)); rm,rv=see('ring',.0,1.5); jm,jv=see('no',.0,1.6,(1.,.10,.02))
DI=lathe('disc',[(0,0),(4.3,0),(4.6,.3),(4.3,.6),(0,.6)],m=dm,seg=64); RM=lathe('rim',[(4.4,0),(5.1,0),(5.1,.75),(4.4,.75)],m=em,seg=64); RM.parent=DI; RI=lathe('ring',[(4.6,0),(5.0,0),(5.0,.25),(4.6,.25)],m=rm,seg=96)
RJ=lathe('no',[(5.2,0),(6.0,0),(6.0,.25),(5.2,.25)],m=jm,seg=96)          # coral: this tap went nowhere
for o in(DI,RM,RI,RJ): o.visible_shadow=False
y0=pos(0,777)[1]
DOTS=[]                                  # the way the tap should have gone: a dashed line from the banner down to the button
cm,cv=see('way',.0,1.4,(1.,.10,.02))
for i in range(5): o=lathe('dot',[(0,-1.15),(1.,-1.15),(1.,1.15),(0,1.15)],m=cm,seg=16); o.location=(TX,y0,4.2+i*3.5); o.visible_shadow=False; o.parent=PH; DOTS.append(o)
DN.children[0].hide_render=True
def state(t):
    up=ease(t,LIFT,UP); dn=ease(t,LAND+.75,LAND+1.9); u=up*(1-dn); fl=.3*math.sin(t*1.9)
    co=ease(t,CODE,CODE+.75); # the rule sits on the coffee card, clear of the order and the button
    BG.location.z=-.02; IT.location.z=.5+u*(5+.4*fl); HE.location.z=.5+u*(9-fl)
    s=.03+.97*ease(t,LIFT+.1,UP); CUP.scale=(1,1,max(.03,s*(1-ease(t,CODE-.35,CODE+.3)))); COO.scale=(1,1,s); JUI.scale=(.74,.74,.55*s)
    # glass: truly invisible while the screen is flat
    GL.location=(GX,GY,2.2+up*(GZ-2.2+fl)); v=ease(t,SHOW,SHOW+.35); w=ease(t,WIPE,WEND)
    for x in(v1,v2): x.outputs[0].default_value=v
    for x in(h1,h2): x.outputs[0].default_value=H/2+2-(H+6)*w
    GL.hide_render=t<SHOW or t>WEND+.05
    # rule plate rises from below the items card, then the new line drops into its gap
    px,py=pos(24+345/2,132+118); CD.location=(px,py,-3.+co*(15.+fl*.5)); CD.children[0].hide_render=t<CODE
    l=ease(t,LINE-.42,LINE); lx,ly=pos(32+329/2,118+130+28); LN.location=(lx+(1-l)*70,ly,-3.+15.+fl*.5+.9+(1-l)*12); LN.children[0].hide_render=t<LINE-.42
    # taps
    press=0.; best=None
    for q in TAPS: best=(q,2.6,0) if t>q-.35 else best
    for q in HITS: best=(q,GZ+1.4,0) if t>q-.45 else best
    if t>LAND-.55: best=(LAND,3.6,1)
    q,z,ok=best; dt=t-q; far=22. if q>=HITS[0] else 7.
    fall=(max(0,-dt)/.35)**2*far*.8 if dt<0 else 0; back=far*.55*ease(dt,.10,.5)
    a=min(1,max(0,(dt+(.45 if q>=HITS[0] else .33))/.12)) if dt<0 else 1-ease(dt,.16,.46)
    if ok: press=1.2*math.exp(-((dt-.05)/.09)**2)
    DI.location=(TX,y0,z+fall+back-press+(fl if q in HITS else 0)); dv.outputs[0].default_value=.9*a; ev.outputs[0].default_value=.95*a
    r=1+2.1*(1-math.exp(-max(0,dt)/.22)); RI.scale=(r,r,1); RI.location=(TX,y0,z+.1-press+(fl if q in HITS else 0)); g=.95*(1-ease(dt,.05,.62)) if dt>=0 else 0; hit=q in HITS; rv.outputs[0].default_value=0 if hit else g; jv.outputs[0].default_value=g if hit else 0; RJ.location=RI.location; RJ.scale=(r,r,1)
    cv.outputs[0].default_value=.95*ease(t,HITS[0]-.05,HITS[0]+.12)*(1-ease(t,CODE-.35,CODE))
    # clear objects are left out altogether: many see-through layers on top of each other come out black
    for o,x in((DI,dv),(RM,ev),(RI,rv),(RJ,jv),*((q,cv) for q in DOTS)): o.hide_render=x.outputs[0].default_value<.01
    c=math.pi*ease(t,FLIP,FLIP+.5); m=.85; hh=7*math.sin(c); PA.rotation_euler=(c,0,0); DN.rotation_euler=(c-math.pi,0,0)
    PA.location=(0,y0+m*math.sin(c),.5+hh+m-m*math.cos(c)-press); DN.location=(0,y0-m*math.sin(c),.5+hh+m+m*math.cos(c)-press)
    DN.children[0].hide_render=c<math.pi/2; PA.children[0].hide_render=c>=math.pi/2
T_=[0,SHOW,UP,HITS[0]-.6,HITS[2]+.3,CODE+.7,WIPE,WEND+.3,LAND,LAND+1.2,END]
KP=spline(T_,[(2.3,-136.2,195),(0,-139,183.5),(-48,-202,128),(-67,-176,111),(-57,-187,121),(-19,-180,166),(-12,-180,178),(-5,-174,196),(2,-172,206),(5,-168,216),(4,-165,222)])
KT=spline(T_,[(0,-39.8,0),(0,-41,0),(6,-48.5,8),(7,-52,8),(7,-50.8,8),(2,-42.5,8),(2,-41,8),(1,-38,5),(0,-36,2),(0,-35,0),(0,-34.6,0)])
cam=camera(46); cd=cam.data; cd.dof.use_dof=True; cd.clip_start=1; cd.clip_end=6000
if __name__=='__main__':
    for f in range(NF):
        t=f/FPS; state(t); a,b=KP(t),KT(t); aim(cam,a,b,float(np.interp(t,[0,LIFT,UP,CODE,WIPE],[-4,-4,1,1,0]))); d=(Vector(b)-Vector(a)).length
        cd.dof.focus_distance=d-6; cd.dof.aperture_fstop=cd.lens/1000/float(np.interp(t,[0,LIFT,UP,7.4,CODE+.7],[2.2,2.2,2.6,2.6,1.3]))
        for o in(HE,IT,GL,CD,LN,PA,DN,DI,RI,RJ): key(o,f,'location')
        for o in(PA,DN): key(o,f,'rotation_euler')
        for o in(CUP,COO,JUI,RI,RJ): key(o,f,'scale')
        for o in(DI,RM,RI,RJ,*DOTS,GL,CD.children[0],LN.children[0],PA.children[0],DN.children[0]): o.keyframe_insert('hide_render',frame=f)
        for x in(v1,v2,h1,h2,dv,ev,rv,jv,cv): x.outputs[0].keyframe_insert('default_value',frame=f)
        GO.location=gc+gu*3*math.sin(t*1.1)+gv*2*math.sin(t*1.7); key(GO,f,'location'); key(cam,f,'location','rotation_quaternion'); cd.dof.keyframe_insert('focus_distance',frame=f); cd.dof.keyframe_insert('aperture_fstop',frame=f)
    S.cycles.transparent_max_bounces=24; S.render.use_motion_blur=True; S.render.motion_blur_shutter=.5
    main(None,'paytap')
