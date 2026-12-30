"""clock and words, then the film.  python post.py <frames> <out.mp4> [wav]   or   <frames> <out dir>   (pictures f0000.png ...)"""
import sys,os,glob,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H_=os.path.dirname(os.path.abspath(__file__)); FT=H_+'/fonts/InterDisplay-Medium.otf'; DUR=13.
CK=[(0,5+36/60),(.5,6+10/60),(2.2,8.),(4.2,10.75),(5.3,12.5),(6.4,14.),(7.9,16.),(9.4,18+50/60),(10.4,21.),(11.3,24.),(12.1,26.5),(13,29.6)]
WD=[(-.35,1.62,'Good morning'),(1.80,4.35,'Breakfast guest'),(4.65,6.15,'Looking up'),(6.45,7.85,'A little drink'),(8.15,9.95,'One last look'),(10.25,12.35,'Turning back')]
sm=lambda x,a,b: (lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def clock(t): return float(np.interp(t%DUR,*zip(*CK)))
def ink(t): t%=DUR; k=float(sm(t,.22,.23)*(1-sm(t,6.37,6.38))); return tuple(int(255*(1-k)+c*k) for c in (22,28,44))
def text(t,w):
    k=w/1080; t%=DUR; L=Image.new('RGBA',(w,int(320*k)),(*ink(t),0)); m=Image.new('L',L.size,0); d=ImageDraw.Draw(m); f=ImageFont.truetype(FT,int(132*k)); c=clock(t)%24; q=f'{int(c):02d}:{int(c*60)%60:02d}'
    dw=max(d.textlength(x,font=f) for x in '0123456789'); cw=d.textlength(':',font=f)*1.02; x=w/2-(4*dw+cw)/2
    for ch in q: a=cw if ch==':' else dw; d.text((x+a/2,100*k-(7*k if ch==':' else 0)),ch,font=f,fill=255,anchor='mm'); x+=a
    for a,b,s in WD:
        for o in(0,DUR):
            v=float(sm(t-o,a,a+.28)*(1-sm(t-o,b-.22,b)))
            if v>0: n=Image.new('L',L.size,0); ImageDraw.Draw(n).text((w/2,(212+14*(1-float(sm(t-o,a,a+.34))))*k),s,font=ImageFont.truetype(FT,int(56*k)),fill=int(255*v),anchor='mm'); m=Image.fromarray(np.maximum(np.asarray(m),np.asarray(n)))
    L.putalpha(m); return L
def do(p):
    i=int(p[-8:-4]); t=i/30; im=Image.open(p).convert('RGB'); w,h=im.size
    T=text(t,w); im.paste(T,(0,int(1318*w/1080)),T); f=np.asarray(im,np.float32)+np.random.default_rng(i).normal(0,1.1,(h,w,1)); return np.clip(f+.5,0,255).astype('uint8')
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
