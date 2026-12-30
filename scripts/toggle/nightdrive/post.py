"""one word at a time, then the film.  python drive_post.py <frames> <out.mp4> [wav]   or   <frames> <out dir>   (pictures f0000.png ...)"""
import sys,os,glob,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H_=os.path.dirname(os.path.abspath(__file__)); FT=H_+'/fonts/InterDisplay-Medium.otf'; DUR=14.0
KM=[(0,18.),(.5,18.),(1.1,17.3),(2.2,15.6),(4.2,12.2),(5.9,9.2),(6.75,8.2),(8.15,8.2),(9.2,7.),(10.9,3.4),(12.0,1.5),(12.75,.3),(13.1,0),(14.0,0)]
WD=[(.10,1.75,'The long way home'),(3.95,5.65,'Through the lights'),(7.15,8.55,'After you'),(8.95,10.7,'Of course it rains'),(11.2,12.75,'Nearly there')]
sm=lambda x,a,b: (lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def text(t,w):
    k=w/1080; L=Image.new('RGBA',(w,int(320*k)),(255,255,255,0)); m=Image.new('L',L.size,0); d=ImageDraw.Draw(m); x=float(np.interp(t,*zip(*KM))); q='Home' if t>12.95 or t<.08 else (f'{x:.1f} km' if x<9.95 else f'{x:.0f} km'); d.text((w/2,100*k),q,font=ImageFont.truetype(FT,int(120*k)),fill=255,anchor='mm')
    for a,b,s in WD:
        v=float(sm(t,a,a+.2)*(1-sm(t,b-.2,b)))
        if v>0: n=Image.new('L',L.size,0); ImageDraw.Draw(n).text((w/2,(212+14*(1-float(sm(t,a,a+.3))))*k),s,font=ImageFont.truetype(FT,int(56*k)),fill=int(255*v),anchor='mm'); m=Image.fromarray(np.maximum(np.asarray(m),np.asarray(n)))
    L.putalpha(m); return L
def do(p):
    i=int(p[-8:-4]); t=i/30; im=Image.open(p).convert('RGB'); w,h=im.size
    y=np.linspace(0,1,h)[:,None,None]; im=Image.fromarray((np.asarray(im)*(1-.50*sm(y,.60,.80))).astype('uint8')); T=text(t,w); y0=int(1318*w/1080)
    m=Image.new('L',(w,h),0); m.paste(T.getchannel('A'),(0,y0)); k=w/1080      # a soft dark patch behind the words, so the bright road edge never runs through a letter
    c=np.asarray(im.resize((8,8),Image.BOX),np.float32).mean((0,1)); a=.12+.76*float(np.clip((c[2]-c[0]+30)/60,0,1))      # weak on the orange ground at home, strong at night
    q=max(2,w//135); m=m.resize((w//q,h//q),Image.BOX).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(34*k/q)).resize((w,h),Image.BICUBIC)
    m=np.clip(np.asarray(m,np.float32)/255*1.5,0,1)[:,:,None]; m=m*m*(3-2*m); im=Image.fromarray((np.asarray(im)*(1-a*m)).astype('uint8')); im.paste(T,(0,y0),T); f=np.asarray(im,np.float32)+np.random.default_rng(i).normal(0,1.1,(h,w,1)); return np.clip(f+.5,0,255).astype('uint8')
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
