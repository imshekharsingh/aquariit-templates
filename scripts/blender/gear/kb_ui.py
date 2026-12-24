"Key legends (white = ink) for the keyboard reel."
from PIL import Image,ImageDraw,ImageFont
import os; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'kb'); os.makedirs(O,exist_ok=True)
F=lambda z: ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf',z)
for c in 'QWERTYUIOPASDFGHJKLZXCVBNM':
    im=Image.new('L',(512,512),0); ImageDraw.Draw(im).text((256,262),c,font=F(230),fill=255,anchor='mm'); im.save(f'{O}/k_{c}.png')
for n,a in(('red','Red'),('brown','Brown'),('blue','Blue')):
    im=Image.new('RGB',(1290,750),(240,238,232)); d=ImageDraw.Draw(im); d.text((645,375),a,font=F(400),fill=(20,24,29),anchor='mm'); im.save(f'{O}/sw_{n}.png')
