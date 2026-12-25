"""Cover of a paper reel (paper.py): one moment of the scene, seen from a little further back so the headline has clear table above the page.
    python cover_paper.py <scene> <seconds> <out.jpg> "First line" "Second line"      the second line is in the accent colour
    HIDE=<name> leaves out an object and everything on it, when a prop would sit behind the headline
    SHARP=1 turns motion blur off, for a moment in mid-move; SHIFT=-1 moves the view one unit to the left
    The accent is a deeper red than the captions use: it has to read on a coloured table, not on the white page"""
import importlib, os, sys
os.environ.setdefault('BL_SPP','32')
name,t,out,*lines=sys.argv[1:]; sys.argv=sys.argv[:1]
m=importlib.import_module(name)
import bpy
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont
from finish import FONT, INK
DARK='\ndark(' in open(m.__file__).read()      # a scene on the dark desk: light headline
S,cam=m.S,m.cam; S.frame_set(round(float(t)*24)); cam.animation_data_clear(); back=cam.matrix_world.to_quaternion()@Vector((0,0,1))
cam.location=cam.location+back*5+Vector((float(os.environ.get('SHIFT',0)),3.6,0)); cam.data.animation_data_clear(); cam.data.dof.focus_distance+=5
for o in bpy.data.objects:
    if os.environ.get('HIDE') and (o.name==os.environ['HIDE'] or any(p.name==os.environ['HIDE'] for p in (o.parent,o.parent and o.parent.parent) if p)): o.animation_data_clear(); o.hide_render=True
S.render.use_motion_blur=S.render.use_motion_blur and not os.environ.get('SHARP')
S.cycles.samples=32; RAW=f'/tmp/cover-{name}.png'; S.render.filepath=RAW; bpy.ops.render.render(write_still=True)
im=Image.open(RAW).convert('RGB'); k=im.width/1080; d=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,round(124*k))
for i,s in enumerate(lines): d.text((540*k,(330+i*138)*k),s,font=f,fill=(('#ff7a52','#f4f2ee') if DARK else ('#981707',INK['']))[i<len(lines)-1],anchor='mm')
im.save(out,quality=92)
