"""Joins the bike film's frames (frames 232 to 259 run three times as fast: the finished bike only hovers there) and its sound. post_bike.py <frames> <out.mp4> <wav>"""
import sys,subprocess
F,out,wav=sys.argv[1:4]
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-start_number','0','-i',F+'/f%04d.png','-i',wav,'-frames:v','510','-c:a','aac','-b:a','256k','-vf',"select='lt(n,232)+gte(n,260)+not(mod(n-232,3))',setpts=N/30/TB,"+'noise=alls=2:allf=t,scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-maxrate','18M','-bufsize','18M','-preset','slow','-tune','film','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],check=True)
