"Flat artwork for the router reel: how strong the Wi-Fi is on every spot of the floor (worked out from distance and walls), phone screens with a dial."
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,os; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rt'); os.makedirs(O,exist_ok=True)
F=lambda n,z: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',z)
HW,HD=26.,32.
WALLS=[((-13,1.),(-3.6,1.)),((3.6,1.),(13,1.)),((1.,4.6),(1.,16)),((1.,-16),(1.,-3.2))]      # inside walls, middle left open
SPOT=dict(corner=(-10.6,-13.6),middle=(0.,1.))
def reach(p,n=520):
    X,Y=np.meshgrid(np.linspace(-HW/2,HW/2,int(n*HW/HD)),np.linspace(HD/2,-HD/2,n)); d=np.hypot(X-p[0],Y-p[1]); c=np.zeros_like(X)
    for (ax,ay),(bx,by) in WALLS:
        rx,ry=X-p[0],Y-p[1]; sx,sy=bx-ax,by-ay; q=rx*sy-ry*sx+1e-9; t=((ax-p[0])*sy-(ay-p[1])*sx)/q; u=((ax-p[0])*ry-(ay-p[1])*rx)/q; c+=((t>0)&(t<1)&(u>=0)&(u<=1))
    return d,np.clip(1.12*np.exp(-d/24.)*.27**c,0,1)
if __name__=='__main__':
    for k,p in SPOT.items():
        d,s=reach(p); g=Image.fromarray((s*255).astype('uint8')).filter(ImageFilter.GaussianBlur(5)); dd=Image.fromarray((np.clip(d/40,0,1)*255).astype('uint8')); Image.merge('RGB',(g,dd,g)).save(f'{O}/w_{k}.png')
    w,h=430,932; S=Image.new('RGB',(w*12,h*8),(9,22,27)); f=[F('InterDisplay-SemiBold',44),F('InterDisplay-Bold',148),F('InterDisplay-SemiBold',44)]
    for n in range(96):
        q=Image.new('RGB',(w*2,h*2),(9,22,27)); d=ImageDraw.Draw(q); b=(110,600,w*2-110,600+w*2-220); d.arc(b,135,405,fill=(36,56,64),width=64)
        if n: d.arc(b,135,135+2.7*n,fill=(255,106,26),width=64)
        q=q.resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(q); c=300+(w*2-220)/4; d.text((w/2,187),'Speed test',font=f[0],fill=(200,208,212),anchor='mm'); d.text((w/2,c-8),str(n),font=f[1],fill=(242,240,234),anchor='mm'); d.text((w/2,c+104),'Mbps',font=f[2],fill=(200,208,212),anchor='mm'); S.paste(q,((n%12)*w,(n//12)*h))
    S.save(f'{O}/dials.png')
    def tvp(n,a,b,on):
        w,h=1820,1000; im=Image.new('RGB',(w,h)); d=ImageDraw.Draw(im)
        for y in range(h): k=y/h; d.line((0,y,w,y),fill=tuple(int(p+(q-p)*k) for p,q in zip(a,b)))
        if on:
            for r,c in((560,(243,134,66)),(420,(248,160,92)),(280,(253,196,136))): d.ellipse((w/2-r,h*.8-r,w/2+r,h*.8+r),fill=c)
            d.rectangle((0,h*.8,w,h),fill=(16,60,72))
        im.save(f'{O}/{n}.png')
    tvp('tv_w',(10,30,36),(6,18,23),0); tvp('tv_p',(250,176,98),(236,120,70),1)
