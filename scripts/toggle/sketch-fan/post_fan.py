"""the fan's film: 3D frames, a little grain, the sound. python post_fan.py <frames> <out.mp4> <wav>"""
import sys,subprocess,numpy as np
from PIL import Image
from multiprocessing import Pool
FR,out,wav=sys.argv[1:4]; W,H,N=1080,1920,558
def do(i): f=np.asarray(Image.open(f'{FR}/f{i:04d}.png').convert('RGB'),'f4')/255; f=f+np.random.default_rng(i).normal(0,.0045,(H,W,1)).astype('f4'); return (np.clip(f,0,1)*255+.5).astype('uint8')
if __name__=='__main__':
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',wav,'-c:a','aac','-b:a','256k','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-maxrate','18M','-bufsize','18M','-preset','slow','-tune','film','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for f in p.imap(do,range(N),4): e.stdin.write(f.tobytes())
    e.stdin.close(); sys.exit(e.wait())
