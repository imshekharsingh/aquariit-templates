# leaf shadows: two branches of simple leaves, blurred as the sun would blur them
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
rs=np.random.RandomState(11);W,H=1500,2100
def layer(branches,blur,sz):
    im=Image.new('L',(W,H),255);d=ImageDraw.Draw(im)
    for x0,y0,a0,n,step in branches:
        x,y,a=x0,y0,a0
        for i in range(n):
            nx,ny=x+step*np.cos(a),y+step*np.sin(a);d.line([x,y,nx,ny],fill=0,width=int(9-6*i/n));x,y=nx,ny;a+=rs.uniform(-.09,.10)+.012
            for sd in(-1,1):
                if rs.rand()<.10:continue
                b=a+sd*rs.uniform(.55,1.0);l=sz*rs.uniform(.75,1.2)*(1-.35*i/n);w=l*rs.uniform(.15,.21);u=np.linspace(0,1,24);pr=w*np.sin(np.pi*u**.8)
                px=np.r_[u*l,(u*l)[::-1]];py=np.r_[pr,-pr[::-1]]+.10*l*sd*np.sin(np.pi*px/l)
                d.polygon([(x+p*np.cos(b)-q*np.sin(b),y+p*np.sin(b)+q*np.cos(b)) for p,q in zip(px,py)],fill=0)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(blur)))
a=layer([(1500,250,2.75,17,66),(1480,-60,2.35,16,66),(1500,760,2.95,10,62)],11,225)
b=layer([(-20,1500,-.55,14,74),(1500,1500,-2.6,9,80)],26,270)
np.stack([a,b]).tofile('leaf.raw');Image.fromarray(np.minimum(a,b)).resize((375,525)).save('leaf.png')
