"""one word at a time, then the film.  python shoes_post.py <frames> <out.mp4> [wav]   or   <frames> <out dir>   (pictures f0000.png ...)"""
import sys,os,glob,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H_=os.path.dirname(os.path.abspath(__file__)); FT=H_+'/fonts/InterDisplay-Medium.otf'; import walk
T0=float(np.interp(0,walk._p,walk._g))-.10; DUR=walk.DUR; walk_out=T0-walk.HOLD-.5-1e-6; MO=['January','March','May','July','September','November','December']
sm=lambda x,a,b: (lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def label(t):
    t=(t%DUR)+T0; r=t%DUR      # home: arrives at the end of a round, rests, leaves
    if r<walk.HOLD+.5+walk_out or r>DUR-.02: return ("You're welcome" if r>.45 and r<DUR-.02 else 'Done'),0
    P=walk.body(t)+.25; return MO[int(np.floor(P/walk.TL))%7],0
def pill(s,w):
    k=w/1080; f=ImageFont.truetype(FT,int(92*k)); b=ImageDraw.Draw(Image.new('L',(8,8))).textlength(s,font=f); return b+int(120*k),f
def text(t,w):
    k=w/1080; s,_=label(t); ws=[pill(label(t+d)[0],w)[0] for d in np.linspace(-.16,0,9)]; W_=max(float(np.mean(ws)),pill(s,w)[0]); h=int(168*k)
    S4=3; L=Image.new('L',(w*S4,h*S4),0); ImageDraw.Draw(L).rounded_rectangle(((w-W_)/2*S4,0,(w+W_)/2*S4,h*S4-1),radius=h*S4/2,fill=255); L=L.resize((w,h),Image.LANCZOS)
    o=Image.new('RGBA',(w,h),(16,24,52,255)); d=ImageDraw.Draw(o); d.text((w/2,h/2-3*k),s,font=pill(s,w)[1],fill=(255,250,240,255),anchor='mm'); o.putalpha(L); return o
def do(p):
    i=int(p[-8:-4]); t=i/30; im=Image.open(p).convert('RGB'); w,h=im.size; T=text(t,w); im.paste(T,(0,int(1345*w/1080)),T)
    f=np.asarray(im,np.float32)+np.random.default_rng(i).normal(0,.9,(h,w,1)); return np.clip(f+.5,0,255).astype('uint8')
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
