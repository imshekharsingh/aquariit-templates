def run(out):
    a=_A; S.render.motion_blur_shutter=.6; S.render.motion_blur_position='START'; S.render.use_motion_blur=False
    if a[1]=='still': fr=[round(float(x)*30) for x in a[2].split(',')]; pct,spp=int(a[3]),int(a[4]); o_='still'
    else: fr=list(range(int(a[2]),int(a[3]))); fr=fr[int(a[5])::int(a[6])] if len(a)>6 else fr; pct=int(os.environ.get('PCT','100')); spp=int(a[4]); o_='fr'
    out=os.environ.get('BL_OUT',out)+'/'+o_; os.makedirs(out,exist_ok=True); S.render.resolution_percentage=pct; S.cycles.samples=spp
    for f in fr:
        p=f'{out}/f{f:04d}.png'
        if os.path.exists(p): continue
        t0=time.time(); S.frame_set(f); update(f/30); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('FR',f,round(time.time()-t0,1),flush=True)
