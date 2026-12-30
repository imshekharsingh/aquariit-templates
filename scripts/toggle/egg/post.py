"""one word at a time, then the film.  python egg_post.py <frames> <out.mp4> [wav]   or   <frames> <out dir>   (pictures f0000.png ...)"""
import sys,os,glob,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H_=os.path.dirname(os.path.abspath(__file__)); FT=H_+'/fonts/InterDisplay-Medium.otf'; DUR=13.2
WD=[(.12,1.0,'Careful'),(1.5,2.85,'Careful, careful'),(4.2,5.44,'Made it'),(7.55,8.45,'Phew'),(8.70,9.55,'Oh'),(10.35,12.05,'Hello')]
sm=lambda x,a,b: (lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def text(t,w):
    k=w/1080; L=Image.new('RGBA',(w,int(260*k)),(255,255,255,0) if t<5.5 else (40,22,14,0)); m=Image.new('L',L.size,0)
    for a,b,s in WD:
        v=float(sm(t,a,a+.16)*(1-sm(t,b-.16,b)))
        if v>0: ImageDraw.Draw(m).text((w/2,(130+16*(1-float(sm(t,a,a+.22))))*k),s,font=ImageFont.truetype(FT,int(104*k)),fill=int(255*v),anchor='mm')
    L.putalpha(m); return L
def do(p):
    i=int(p[-8:-4]); t=i/30; im=Image.open(p).convert('RGB'); w,h=im.size
    T=text(t,w); im.paste(T,(0,int(190*w/1080)),T); f=np.asarray(im,np.float32)+np.random.default_rng(i).normal(0,1.1,(h,w,1)); return np.clip(f+.5,0,255).astype('uint8')
if __name__=='__main__':
    fs=sorted(glob.glob(sys.argv[1]+'/f*.png')); out=sys.argv[2]
    if not out.endswith('.mp4'):
        os.makedirs(out,exist_ok=True); [Image.fromarray(do(p)).save(f'{out}/{os.path.basename(p)}') for p in fs]; sys.exit()
    from multiprocessing import Pool
    w,h=Image.open(fs[0]).size; w-=w%2; h-=h%2; au=['-i',sys.argv[3],'-c:a','aac','-b:a','256k'] if len(sys.argv)>3 else []
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-',*au,'-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','16','-preset','medium','-maxrate','18M','-bufsize','18M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    with Pool(4) as P:
        for f in P.imap(do,fs,4): e.stdin.write(f[:h,:w].tobytes())
    e.stdin.close(); sys.exit(e.wait())
