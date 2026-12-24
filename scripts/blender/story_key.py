"""The spare key (wordless story film, 744 frames at 24 fps). Blender from code: everything is a function of the time.
python scripts/blender/story_key.py anim 0 744 <samples> <part> <parts>   |   still <t1,t2,..> <pct> <samples>
env: BL_W, BL_H, BL_OUT, TH (threads, default all), VOX (finest detail in cm, .016), TX (texture folder, made once)"""
import os,sys
HERE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'story_key'); sys.path.insert(0,HERE)
os.environ.setdefault('TX',os.path.join(os.environ.get('BL_OUT','/tmp/w'),'tx_story_key'))
import subprocess
if not os.path.exists(os.path.join(os.environ['TX'],'done')):
    subprocess.run([sys.executable,os.path.join(HERE,'tex.py')],check=True); open(os.path.join(os.environ['TX'],'done'),'w').close()
G=dict(__file__=os.path.join(HERE,'scene.py'),__name__='story_key_scene'); exec(compile(open(G['__file__']).read(),G['__file__'],'exec'),G)
def render(frames,out,pct,spp):
    import time; bpy=G['bpy']; s=G['S']; s.render.resolution_percentage=pct; s.cycles.samples=spp
    if os.environ.get('CROP'): s.render.use_border=s.render.use_crop_to_border=True; s.render.border_min_x,s.render.border_max_x,b,c=map(float,os.environ['CROP'].split(',')); s.render.border_min_y,s.render.border_max_y=1-c,1-b
    os.makedirs(out,exist_ok=True)
    for f in frames:
        p=f'{out}/f{f:04d}.png'
        if os.path.exists(p): continue
        t=time.time(); G['state'](f); s.frame_set(f); s.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    a=sys.argv[1:]; base=os.environ.get('BL_OUT','/tmp/w')
    if a[0]=='still': render([round(float(x)*24) for x in a[1].split(',')],f'{base}/still_k',int(a[2]),int(a[3]))
    elif a[0]=='events':
        for t,w,q in sorted(G['EV']): print(f'{t:6.2f}  {w}  ({q})')
    elif a[0]=='frames': render([int(x) for x in a[1].split(',')],f'{base}/fr_k',int(a[2]),int(a[3]))
    else:
        p,n=(int(a[4]),int(a[5])) if len(a)>5 else (0,1); st=int(os.environ.get('STEP','1')); render(list(range(int(a[1]),int(a[2]),st))[p::n],f'{base}/fr_k',int(os.environ.get('PCT','100')),int(a[3]))
