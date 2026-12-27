import subprocess,sys
S=1080*1920*3
a=subprocess.Popen("ffmpeg -v error -i silent.mp4 -f rawvideo -pix_fmt rgb24 -".split(),stdout=-1)
b=subprocess.Popen(["./filmp","-2"],stdout=-1)
o=subprocess.Popen("ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709 -c:v libx264 -crf 15 -preset slow -aq-mode 3 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 silent2.mp4".split(),stdin=-1)
for i in range(300):
    f=a.stdout.read(S)
    if i%150>=88:f=b.stdout.read(S)
    assert len(f)==S;o.stdin.write(f);print(i,flush=True)
o.stdin.close();assert o.wait()==0;open('fin2','w')
