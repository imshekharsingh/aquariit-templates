"""Web reel: the page turns from day to night and its black logo is gone; with fill: currentColor the logo takes the colour of the words. Look: paper.py."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-nightlogo'); NF=int(os.environ.get('NL_FRAMES','391'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth; C=colours(); cream=mat('cream',(.93,.90,.82),.5)
# --- when things happen (s), from the word times of the voice take
B=dict(taps=[2.3,11.75],turn=[(-.3,1.1),(2.5,3.85),(11.95,13.25)],back=[(1.68,2.32),(10.35,11.05)],shine=(4.7,6.7),code=8.4,flip=13.35)      # turn: day peels off; back: it rolls out again
W,H=9.6,10.6; N=Vector((.93,.37)).normalized(); LY=7.5-4.3            # the turn runs along N, from the right and a little from the top; the logo's place on the page
KU=spline([-1,*sum([[a,b] for a,b in sorted(B['turn']+B['back'])],[]),40],[0,0,1,1,0,0,1,1,0,0,1,1])
def turned(t): return float(KU(t))
def day(X,Y,t):
    u=turned(t); p=ease(u,0,.86); s=X*N.x+Y*N.y; e=X*-N.y+Y*N.x; c=7.6-15.6*p; out=np.clip(s-c,0,None); R=.55+.75*p; a=out/R; r=R*(1-.028*np.minimum(a,20)); on=out>0
    s2=np.where(on,c+r*np.sin(a),s); z=np.where(on,R-r*np.cos(a),0)
    off=8.5*ease(u,.62,1.); return s2*N.x-e*N.y-off,s2*N.y+e*N.x+7.5-H/2-off*.3,z+.07
slab('page',W,H,.9,.36,pic('night'),C['slate'],(0,7.5-H/2,TABLE)); desk()
sun=sheet('day',W,H,.9,.05,pic('day',.6,.05),C['verm'],C['verm'],day,NF,120,150)
tile=empty('tile')
for n,flip in(('dim',0),('lit',math.pi)): o=slab(n,6.4,2.2,.3,.07,pic(n),C['slate'],b=.02); o.parent=tile; o.rotation_euler=(flip,0,0)
touch=finger(); cod=codecard(f'{UI}/code.png',9.6,2.4,B['code'],NF,C)
dark(); torch=area('torch',(-6,LY+2.6,2.6),(-6,LY,0),2.4,0,(1,.86,.66)); torch.visible_camera=torch.visible_glossy=False; cam=camera(60)
SHOT=[(-3,-1.4,1.0,28,37,17,8,.65),(3.2,-1.3,1.0,28.2,36,16,7.5,.6),(7.0,-.9,.8,28.6,34,14,6.5,.6),(9.2,-.6,.4,29.6,32,12,5,.55),(11.4,-.1,.1,34.5,26,8,3,.5),(18,-.05,.1,34.8,22,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); place(cod,f,y=5.15,z=2.9)
    q=min(B['taps'],key=lambda a:abs(t-a)); away=max(1-ease(t,q-.55,q-.1),ease(t,q+.12,q+.45)); touch.location=(1.95+4*away,7.5-9.45-2*away,.35+.12*(1-math.exp(-((t-q)/.08)**2))+1.5*away); touch.scale=(.8*(1-away)+.001,)*3; key(touch,f,'location','scale')
    q=ease(t,B['flip'],B['flip']+.8); k=max(0,t-B['flip']-.8); tile.location=(-4.8+.5+3.2,LY-.0,.03+1.5*math.sin(math.pi*q)); tile.rotation_euler=(math.pi*q+(.05*math.exp(-6*k)*math.sin(18*k) if k else 0),0,0); tile.scale=(1,)*3; key(tile,f,'location','rotation_euler')
    for o in tile.children: o.hide_render=t<B['flip']; key(o,f,'hide_render')
    sun.hide_render=turned(t)>.995; e=ease(t,B['shine'][0],B['shine'][0]+.5)*(1-ease(t,B['shine'][1]-.5,B['shine'][1])); w=ease(t,*B['shine']); g=ease(t,B['flip']+.4,B['flip']+1.1); torch.data.energy=260*e+210*g; torch.location=(-.7 if t>B['flip'] else -6.5+8.5*w,LY-1.2*(t>B['flip']),2.6); torch.data.keyframe_insert('energy',frame=f); key(torch,f,'location'); key(sun,f,'hide_render')
if __name__=='__main__': main(None,'nightlogo')
