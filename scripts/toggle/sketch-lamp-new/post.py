"""halo round the moving light + a soft bloom on what is bright, then the film. v/bin/python post.py <frames> <out.mp4> [wav]   or   post.py <frames> <out.jpg> f1,f2"""
import sys,json,glob,subprocess
import numpy as np
from timing import new
from PIL import Image,ImageFilter
D,out=sys.argv[1:3]; fs=sorted(glob.glob(D+'/f*.png')); G={int(p[-9:-5]):json.load(open(p)) for p in glob.glob(D+'/glow_*.json')}
for i in G:
    if i>=round(new(331/30)*30): G[i][3]=0      # inside the shade now
ids=[int(f[-8:-4]) for f in fs]; vis={i:np.mean([G[j][3] for j in range(i-2,i+3) if j in G]) for i in ids}
def do(i):
    im=Image.open(f'{D}/f{i:04d}.png').convert('RGB'); w,h=im.size; q=im.resize((w//4,h//4),Image.BOX); a=np.asarray(q,np.float32)/255
    lum=a.max(2,keepdims=True); hot=a*np.clip((lum-.86)/.14,0,1)*np.clip((a[...,:1]-a[...,2:]-.10)/.2,0,1)   # only warm light blooms, not the page
    b=np.asarray(Image.fromarray((hot*255).astype('uint8')).filter(ImageFilter.GaussianBlur(w/72)),np.float32)/255*.55
    x,y,s,_=G[i]; v=s*vis[i]
    if v>.01:
        yy,xx=np.mgrid[0:h//4,0:w//4]; r=np.hypot(xx-x*w/4,yy-y*h/4)/(w/4); k=np.clip(.62*np.exp(-(r/.035)**2)+.30*np.exp(-(r/.10)**1.3),0,1)*v
    else: k=None
    up=lambda m: np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype('uint8')).resize((w,h),Image.BICUBIC),np.float32)/255
    f=np.asarray(im,np.float32)/255; f=1-(1-f)*(1-up(b))
    if k is not None:
        k=up(k)[...,None]; core=np.clip(1-np.hypot(*(np.mgrid[0:h,0:w][::-1]-np.array([x*w,y*h])[:,None,None]))/(w*.009*max(s,.05)),0,1)[...,None]*min(1,v)
        f=f*(1-k)+np.array([1.,.47,.10],'f4')*k; f=f+(np.array([1.,.93,.78],'f4')-f)*np.clip(core*2.2,0,1)
    rng=np.random.default_rng(i); f+=rng.normal(0,.0045,(h,w,1)).astype('f4')
    return (np.clip(f,0,1)*255+.5).astype('uint8')
if out.endswith('.jpg'):
    p=[Image.fromarray(do(int(q))) for q in sys.argv[3].split(',')]; W=sum(q.width for q in p); s=Image.new('RGB',(W,p[0].height)); x=0
    for q in p: s.paste(q,(x,0)); x+=q.width
    s.save(out,quality=92)
else:
    from multiprocessing import Pool
    w,h=Image.open(fs[0]).size; au=['-i',sys.argv[3],'-c:a','aac','-b:a','192k'] if len(sys.argv)>3 else []
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-',*au,'-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-maxrate','18M','-bufsize','18M','-preset','slow','-tune','film','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    with Pool(4) as P:
        for f in P.imap(do,ids,4): e.stdin.write(f.tobytes())
    e.stdin.close(); sys.exit(e.wait())
