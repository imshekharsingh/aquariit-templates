"Flat artwork for the 200 megapixel reel: phone back, photo viewer, cards."
from PIL import Image,ImageDraw,ImageFont
import os,math; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mp'); os.makedirs(O,exist_ok=True)
F=lambda n,z: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',z)
INK=(20,24,29); OR=(255,106,26); CR=(240,238,232); W,H=1290,2796
def back():
    im=Image.new('RGB',(W,H),(226,222,214)); d=ImageDraw.Draw(im); d.text((W/2,H*.60),'200',font=F('InterDisplay-Bold',520),fill=INK,anchor='mm'); d.text((W/2,H*.60+400),'megapixels',font=F('InterDisplay-SemiBold',170),fill=INK,anchor='mm'); im.save(f'{O}/back.png')
def photo():
    "a real-looking picture: our own keyboard still, cropped 3:4 like the 4000 x 3000 file it stands for"
    im=Image.new('RGB',(W,H),(10,13,17)); p=os.path.join(O,'shot.jpg'); im.paste(Image.open(p).convert('RGB'),(0,330)); d=ImageDraw.Draw(im)
    d.text((W/2,2250),'12 MP',font=F('InterDisplay-Bold',290),fill=(255,122,48),anchor='mm'); d.text((W/2,2470),'4000 × 3000',font=F('InterDisplay-Medium',110),fill=(170,176,184),anchor='mm'); d.rounded_rectangle((W/2-210,H-60,W/2+210,H-44),8,fill=(255,250,244)); im.save(f'{O}/photo.png')
def tag(n,a,b=None):
    w,h=1400,700; im=Image.new('RGB',(w,h),CR); d=ImageDraw.Draw(im); d.text((w/2,h/2-(70 if b else 0)),a,font=F('InterDisplay-Bold',225),fill=INK,anchor='mm'); b and d.text((w/2,h/2+170),b,font=F('InterDisplay-SemiBold',120),fill=INK,anchor='mm'); im.save(f'{O}/{n}.png')
back(); photo();

tag('t_12mp','12 MP'); tag('t_200mp','200 MP')
q=os.path.join(O,'shot_big.png')      # the same still at 2160 x 3840, whole screen (kept outside the repo for its size; snap.png is made from it)
if os.path.exists(q): im=Image.open(q).convert('RGB'); w,h=im.size; k=w/1080; x0=int(30*k); im.crop((x0,0,x0+int(886*k),h)).resize((1774,3840),3).save(f'{O}/snap.png')
