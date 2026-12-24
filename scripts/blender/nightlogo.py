"""Web reel: the page turns from day to night and its black logo is gone; with fill: currentColor the logo takes the colour of the words. Look: paper.py."""
from paper import *
S=start(); UI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ui-nightlogo'); NF=int(os.environ.get('NL_FRAMES','400'))
pic=lambda n,*a: tex(f'{UI}/{n}.png',*a); ease=smooth; C=colours(); cream=mat('cream',(.93,.90,.82),.5)
# --- when things happen (s), from the word times of the voice take
B=dict(tap=1.35,turn=1.45,turned=2.9,code=9.4,flip=11.2)
W,H=9.6,15.6; N=Vector((.93,.37)).normalized(); LY=7.5-4.3            # the turn runs along N, from the right and a little from the top; the logo's place on the page
def turn(t): return ease(t,B['turn'],B['turned'])
def day(X,Y,t):
    p=turn(t); s=X*N.x+Y*N.y; e=X*-N.y+Y*N.x; c=7.6-15.6*p; out=np.clip(s-c,0,None); R=.55+.75*p; a=out/R; r=R*(1-.028*np.minimum(a,20)); on=out>0
    s2=np.where(on,c+r*np.sin(a),s); z=np.where(on,R-r*np.cos(a),0)-4.5*ease(t,B['turned']-.2,B['turned']+.5)*0
    off=7.5*ease(t,B['turned']-.45,B['turned']+.35); return s2*N.x-e*N.y-off,s2*N.y+e*N.x-.3-off*.3,z+.07
slab('page',W,H,.9,.36,pic('night'),C['slate'],(0,-.3,TABLE)); desk()
sun=sheet('day',W,H,.9,.05,pic('day',.6,.05),C['butter'],C['butter'],day,NF,120,150)
tile=empty('tile')
for n,flip in(('dim',0),('lit',math.pi)): o=slab(n,6.4,2.2,.3,.07,pic(n),C['slate'],b=.02); o.parent=tile; o.rotation_euler=(flip,0,0)
touch=finger(); cod=codecard(f'{UI}/code.png',9.6,2.4,B['code'],NF,C)
dark(); cam=camera(60)
SHOT=[(-3,-1.4,1.0,28,37,17,8,.65),(3.2,-1.3,1.0,28.2,36,16,7.5,.6),(7.0,-.9,.8,28.6,34,14,6.5,.6),(9.2,-.6,.4,29.6,32,12,5,.55),(11.4,-.1,.1,34.5,26,8,3,.5),(18,-.05,.1,34.8,22,6,2,.45)]
for f in range(NF):
    t=f/FPS; shot(cam,f,SHOT); place(cod,f,y=6.3,z=.5)
    away=max(1-ease(t,.5,1.1),ease(t,B['tap']+.2,B['tap']+.7)); touch.location=(1.95+4*away,7.5-9.45-2*away,.35+.12*(1-math.exp(-((t-B['tap'])/.08)**2))+1.5*away); touch.scale=(.8*(1-away)+.001,)*3; key(touch,f,'location','scale')
    q=ease(t,B['flip'],B['flip']+.8); k=max(0,t-B['flip']-.8); tile.location=(-4.8+.5+3.2,LY-.0,.03+1.5*math.sin(math.pi*q)); tile.rotation_euler=(math.pi*q+(.05*math.exp(-6*k)*math.sin(18*k) if k else 0),0,0); tile.scale=(1,)*3; key(tile,f,'location','rotation_euler')
    for o in tile.children: o.hide_render=t<B['flip']; key(o,f,'hide_render')
    sun.hide_render=t>B['turned']+.4; key(sun,f,'hide_render')
if __name__=='__main__': main(None,'nightlogo')
