"""the kettle's film: 3D frames, then the still last scene with real steam that brings the name up. post_kettle.py <frames> <plates> <out.mp4> <wav>   or  ... <out.jpg> t1,t2"""
import sys,os,subprocess,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from multiprocessing import Pool
import steam
FR,PL,out,arg=sys.argv[1:5]; W,H=1080,1920; T0=404; N=612; ST0=408           # first frame of the still scene, frames in all, first frame of steam
npy=PL+'/steam.npy'
if not os.path.exists(npy): np.save(npy,steam.run(N-ST0+90,(195,285))[:,56:,60:276])
d=np.load(npy,mmap_mode='r'); wet=np.cumsum(np.asarray(d)/6.,0)
A,B=[Image.open(f'{PL}/{n}.png').convert('RGB') for n in('plate','brand')]; PW,PH=A.size; a_,b_=[np.asarray(q,'f4')/255 for q in(A,B)]
yy,xx=np.mgrid[0:PH,0:PW]; NAMEZ=(np.clip(1-abs(yy/PH-.375)/.085,0,1)*np.clip(1.6-abs(xx/PW-.55)/.21,0,1)).clip(0,1)[...,None].astype('f4'); NAMEZ=NAMEZ**.6     # the steam stays thin over the name once it stands
def up(m,size=(PW,PH)): return np.asarray(Image.fromarray(m.astype('f4')).resize(size,Image.BICUBIC))
def do(i):
    if i<T0: f=np.asarray(Image.open(f'{FR}/f{i:04d}.png').convert('RGB'),'f4')/255
    else:
        f=a_; j=i-ST0
        if j>=0:
            s=.55*gaussian_filter(d[j],1.)+.45*gaussian_filter(d[max(0,j-6)],3.5)*1.3; al=up(1-np.exp(-1.25*s))[...,None]*.88; al=al*(1-.6*NAMEZ*min(1,max(0,(j-105)/40)))
            r=np.clip((gaussian_filter(wet[j],3.)-.14)/.5,0,1); r=np.maximum(r,np.clip((j-105+0*r)/24,0,1)*np.clip((gaussian_filter(wet[j],12.)-.01)/.2,0,1)); r=np.maximum(r,np.clip((j-100)/28,0,1)); r=up(r)[...,None]; r=r*r*(3-2*r); f=f*(1-r)+b_*r; f=f*(1-al)+np.array([.985,.99,1.],'f4')*al
        u=(i-T0)/(N-T0); z=1+.045*(u*u*(1.6-.6*u)); w,h=PW/z,PH/z; cx,cy=PW*.5,PH*.40; x0=(cx-w*.5); y0=cy-h*.40
        f=np.stack([np.asarray(Image.fromarray(f[...,c]).resize((W,H),Image.LANCZOS,box=(x0,y0,x0+w,y0+h))) for c in range(3)],2)
    f=f+np.random.default_rng(i).normal(0,.0045,(H,W,1)).astype('f4'); return (np.clip(f,0,1)*255+.5).astype('uint8')
if __name__=='__main__':
    if out.endswith('.jpg'):
        q=[Image.fromarray(do(round(float(t)*30))) for t in arg.split(',')]; s=Image.new('RGB',(W*len(q),H)); [s.paste(p,(W*k,0)) for k,p in enumerate(q)]; s.save(out,quality=92); sys.exit()
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',arg,'-c:a','aac','-b:a','256k','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-maxrate','18M','-bufsize','18M','-preset','slow','-tune','film','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for f in p.imap(do,range(N),4): e.stdin.write(f.tobytes())
    e.stdin.close(); sys.exit(e.wait())
