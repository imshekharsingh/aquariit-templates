"Flat artwork for the prints and screens (our own, invented)."
from PIL import Image,ImageDraw,ImageFont
import os; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pb'); os.makedirs(O,exist_ok=True)
F=lambda n,z: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',z)
INK=(18,24,32); OR=(255,106,26); CR=(231,228,222); NIGHT=(9,22,30)
def lid():
    K=200; W,H=int(9.6*K),int(11.6*K); im=Image.new('RGB',(W,H),CR); d=ImageDraw.Draw(im)
    d.text((W/2,H*.52),'20,000',font=F('InterDisplay-Bold',500),fill=INK,anchor='mm'); d.text((W/2,H*.52+400),'mAh',font=F('InterDisplay-SemiBold',250),fill=INK,anchor='mm'); d.text((W/2,H*.52+640),'74 Wh   USB-C',font=F('InterDisplay-Medium',84),fill=(110,112,114),anchor='mm'); im.save(f'{O}/lid.png')
def lid10():
    K=200; W,H=int(5.2*K),int(11.6*K); im=Image.new('RGB',(W,H),CR); d=ImageDraw.Draw(im)
    d.text((W/2,H*.56),'10,000',font=F('InterDisplay-Bold',290),fill=INK,anchor='mm'); d.text((W/2,H*.56+250),'mAh',font=F('InterDisplay-SemiBold',160),fill=INK,anchor='mm'); d.text((W/2,H*.56+410),'37 Wh   USB-C',font=F('InterDisplay-Medium',62),fill=(110,112,114),anchor='mm'); im.save(f'{O}/lid10.png')
def back():
    "the small print on the back, large enough to read on a phone"
    K=200; W,H=int(8.6*K),int(7.0*K); im=Image.new('RGB',(W,H),CR); d=ImageDraw.Draw(im); G=(120,122,124); x=90
    d.text((x,150),'Battery capacity',font=F('InterDisplay-Medium',118),fill=G,anchor='lm'); d.text((x,300),'20,000 mAh   74 Wh',font=F('InterDisplay-SemiBold',150),fill=G,anchor='lm'); d.rectangle((x,430,W-x,436),fill=(200,198,192))
    d.text((x,590),'Rated capacity',font=F('InterDisplay-SemiBold',170),fill=INK,anchor='lm'); d.text((x,820),'13,000 mAh',font=F('InterDisplay-Bold',285),fill=INK,anchor='lm'); d.rectangle((x,1080,W-x,1086),fill=(200,198,192)); d.text((x,1200),'Output 5 V  3 A     USB-C',font=F('InterDisplay-Medium',104),fill=G,anchor='lm'); im.save(f'{O}/back.png')
def cell():
    W,H=1320,1400; im=Image.new('RGB',(H,W),OR); d=ImageDraw.Draw(im)   # H along the cell, W round it
    d.text((H/2,W/2-34),'5,000 mAh',font=F('InterDisplay-Bold',168),fill=(255,250,240),anchor='mm'); d.text((H/2,W/2+90),'lithium cell   3.7 V   +',font=F('InterDisplay-Medium',62),fill=(255,226,200),anchor='mm'); im.save(f'{O}/cell.png')
def scr(n):
    W,H=1080,2260
    for k,bg,fg in(('lo',(12,30,40),(92,120,130)),('hi',OR,(255,252,245))):
        im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im); d.text((W*.60,H*.42),str(n),font=F('InterDisplay-SemiBold',900),fill=fg,anchor='mm')
        x,y=W*.60-170,H*.68; d.rounded_rectangle((x,y,x+320,y+150),44,outline=fg,width=18); d.rounded_rectangle((x+334,y+48,x+356,y+102),10,fill=fg)
        d.rounded_rectangle((x+32,y+32,x+(288 if k=='hi' else 74),y+118),20,fill=fg if k=='hi' else (240,60,40)); d.text((W*.60,H*.805),'5,000 mAh',font=F('InterDisplay-SemiBold',118),fill=fg,anchor='mm'); im.save(f'{O}/s{n}_{k}.png')
def clock(i):
    W,H=1080,2260; h=8+i; im=Image.new('RGB',(W,H),(12,30,40)); d=ImageDraw.Draw(im); c=(255,250,240)
    d.text((W/2,H*.36),f'{h:02d}',font=F('InterDisplay-Bold',640),fill=c,anchor='mm'); d.text((W/2,H*.60),'00',font=F('InterDisplay-Bold',640),fill=OR,anchor='mm')
    x,y=W/2-170,H*.78; d.rounded_rectangle((x,y,x+320,y+150),44,outline=c,width=18); d.rounded_rectangle((x+334,y+48,x+356,y+102),10,fill=c); d.rounded_rectangle((x+32,y+32,x+288,y+118),20,fill=OR); im.save(f'{O}/c{i}.png')
def can():
    W,H=2070,1150; im=Image.new('RGB',(W,H),INK); d=ImageDraw.Draw(im); 
    for x in(0,W//2,W): d.text((x,H*.44),'soda',font=F('InterDisplay-Bold',330),fill=CR,anchor='mm'); d.text((x,H*.66),'355 ml',font=F('InterDisplay-Medium',110),fill=CR,anchor='mm'); im.save(f'{O}/can.png')
def ruler():
    W,H=2400,300; im=Image.new('RGB',(W,H),(206,209,212)); d=ImageDraw.Draw(im)
    for i in range(0,201): x=40+i*(W-80)/200; d.line((x,0,x,(130 if i%10==0 else 95 if i%5==0 else 62)),fill=INK,width=5)
    for i in range(1,20): d.text((40+i*(W-80)/20,190),str(i),font=F('InterDisplay-SemiBold',64),fill=INK,anchor='mm')
    im.save(f'{O}/ruler.png')
def pcb():
    import random,math; g=random.Random(7); K=300; w,h=8.8,3.3; W,H=int(w*K),int(h*K); im=Image.new('RGB',(W,H),(10,62,66)); d=ImageDraw.Draw(im); X=lambda x:int((x+w/2)*K); Y=lambda y:int((h/2-y)*K); tr=(22,92,94); gd=(214,170,92); wt=(224,232,230)
    d.rectangle((X(.9),Y(1.5),X(4.2),Y(-1.35)),fill=(16,78,80))
    for i in range(80):
        x,y=g.uniform(-4.2,.7),g.uniform(-1.5,1.5); p=[(X(x),Y(y))]; a=g.choice([0,45,90,135,180,225,270,315])
        for _ in range(3): l=g.uniform(.15,.6); x+=l*math.cos(math.radians(a)); y+=l*math.sin(math.radians(a)); p.append((X(x),Y(y))); a+=g.choice([-45,45])
        d.line(p,fill=tr,width=8,joint='curve'); q=p[-1]; d.ellipse((q[0]-13,q[1]-13,q[0]+13,q[1]+13),fill=gd); d.ellipse((q[0]-6,q[1]-6,q[0]+6,q[1]+6),fill=(8,30,32))
    for i in range(110): x,y=X(g.uniform(-4.3,4.3)),Y(g.uniform(-1.55,1.55)); d.ellipse((x-8,y-8,x+8,y+8),fill=(30,110,110)); d.ellipse((x-3,y-3,x+3,y+3),fill=(6,34,36))
    f=F('InterDisplay-Medium',48)
    for t,x,y in(('L1',1.05,1.2),('U3',-.95,1.18),('U4',-2.95,.72),('C7',-3.95,1.42),('C8',-3.35,1.42),('R12',-2.2,-.9),('R14',-.9,-.9),('B+',4.05,1.05),('B-',-1.95,1.42),('5 V OUT',-1.55,-1.42),('USB-C',.75,-1.45)): d.text((X(x),Y(y)),t,font=f,fill=wt,anchor='mm')
    d.ellipse((X(2.5)-375,Y(.05)-375,X(2.5)+375,Y(.05)+375),outline=wt,width=6); d.rectangle((X(-1.48),Y(1.0),X(-.02),Y(-.46)),outline=wt,width=5); im.save(f'{O}/pcb.png')
def chip():
    im=Image.new('RGB',(600,600),(26,29,33)); d=ImageDraw.Draw(im); c=(150,156,160); d.text((300,235),'BOOST',font=F('InterDisplay-Medium',112),fill=c,anchor='mm'); d.text((300,365),'3V7 - 5V',font=F('InterDisplay-Regular',84),fill=c,anchor='mm'); d.ellipse((60,500,110,550),outline=c,width=6); im.save(f'{O}/chip.png')
back(); pcb(); chip(); lid(); lid10(); cell(); can(); ruler(); [scr(n) for n in range(1,5)]; [clock(i) for i in range(15)]
