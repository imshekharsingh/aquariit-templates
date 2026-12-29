"""Joins the film's frames and its sound. post.py <frames> <out.mp4> <wav>"""
import sys,subprocess
F,out,wav=sys.argv[1:4]
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-start_number','0','-i',F+'/f%04d.png','-i',wav,'-frames:v','528','-c:a','aac','-b:a','256k','-vf','noise=alls=2:allf=t,scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-maxrate','18M','-bufsize','18M','-preset','slow','-tune','film','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],check=True)
