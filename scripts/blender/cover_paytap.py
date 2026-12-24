"""Cover for paytap.py: the tap stopped by the banner, framed lower to leave room for the headline.
    python cover_paytap.py <out.jpg>"""
import sys
from paytap import *
from PIL import Image, ImageDraw, ImageFont
from finish import FONT, INK
t=HITS[0]+.04; state(t); aim(cam,(-52,-196,138),(8,-15,8),2); d=(Vector((8,-52,20))-cam.location).length
cd.dof.focus_distance=d; cd.dof.aperture_fstop=cd.lens/1000/1.6
for o in('mug','mugc'): bpy.data.objects[o].hide_render=True      # it would sit behind the headline
S.cycles.samples=24; S.cycles.transparent_max_bounces=24; S.render.filepath='/tmp/cover.png'; bpy.ops.render.render(write_still=True)
im=Image.open('/tmp/cover.png').convert('RGB'); dr=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,128)
for i,(s,c) in enumerate((('Pay button',''),('ignores you?','o'))): dr.text((540,312+i*140),s,font=f,fill=INK[c],anchor='mm')
im.save(sys.argv[1],quality=92)
