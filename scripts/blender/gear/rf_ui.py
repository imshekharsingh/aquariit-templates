"Flat artwork for the refurbished phone reel: battery labels, home screen, settings list, board print."
from PIL import Image,ImageDraw,ImageFont
import os,random,math; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'rf'); os.makedirs(O,exist_ok=True)
F=lambda n,z: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',z)
INK=(20,24,29); OR=(255,106,26); CR=(240,238,232)
def batt(n,big,small,bg,fg):
    K=260; W,H=int(3.6*K),int(8.6*K); im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im); d.text((W/2,H*.40),big,font=F('InterDisplay-Bold',268),fill=fg,anchor='mm'); d.text((W/2,H*.40+250),small,font=F('InterDisplay-SemiBold',112),fill=fg,anchor='mm')
    f=F('InterDisplay-Medium',52); [d.text((W*.09,H*.80+i*70),t,font=f,fill=fg) for i,t in enumerate(('Li-ion  3.87 V','Do not puncture','Recycle'))]; im.save(f'{O}/{n}.png')
def home(n,hue):
    W,H=1290,2796; im=Image.new('RGB',(W,H)); px=ImageDraw.Draw(im)
    for y in range(H): k=y/H; px.line((0,y,W,y),fill=tuple(int(a+(b-a)*k) for a,b in zip((250,150,70),(20,70,90))))
    d=ImageDraw.Draw(im); [d.ellipse((W*.5-r,H*.62-r,W*.5+r,H*.62+r),fill=c) for r,c in((620,(236,120,64)),(470,(244,150,88)),(320,(252,190,128)))]
    d.text((W/2,470),'9:41',font=F('InterDisplay-SemiBold',330),fill=(255,250,244),anchor='mm'); d.text((W/2,240),'Monday 28 December',font=F('InterDisplay-Medium',74),fill=(255,244,232),anchor='mm'); d.rounded_rectangle((W/2-210,H-60,W/2+210,H-44),8,fill=(255,250,244)); im.save(f'{O}/{n}.png')
def settings():
    W,H=1290,2796; im=Image.new('RGB',(W,H),(9,12,16)); d=ImageDraw.Draw(im); g=(170,176,184); INK=(242,240,234)
    d.text((W/2,300),'About',font=F('InterDisplay-SemiBold',84),fill=INK,anchor='mm'); d.text((110,560),'Parts and service history',font=F('InterDisplay-SemiBold',76),fill=(170,176,184),anchor='lm')
    y=640; rows=(('Battery','Genuine',g),('Display','Genuine',g),('Camera','Unknown',(255,122,48))); d.rounded_rectangle((70,y,W-70,y+3*250),64,fill=(32,37,44))
    for i,(a,b,c) in enumerate(rows): yy=y+125+i*250; d.text((140,yy),a,font=F('InterDisplay-SemiBold',98),fill=INK,anchor='lm'); d.text((W-140,yy),b,font=F('InterDisplay-SemiBold' if i==2 else 'InterDisplay-Medium',98),fill=c,anchor='rm'); i<2 and d.line((140,yy+125,W-70,yy+125),fill=(58,64,72),width=4)
    y=1540; d.rounded_rectangle((70,y,W-70,y+750),64,fill=(20,24,29))
    for i,(a,b) in enumerate((('Storage','256 GB'),('Colour','Silver'),('Songs','214'))): yy=y+125+i*250; d.text((140,yy),a,font=F('InterDisplay-Medium',90),fill=(96,102,110),anchor='lm'); d.text((W-140,yy),b,font=F('InterDisplay-Medium',90),fill=(76,82,90),anchor='rm'); i<2 and d.line((140,yy+125,W-70,yy+125),fill=(34,39,46),width=4)
    im.save(f'{O}/settings.png')
def health():
    W,H=1290,2796; im=Image.new('RGB',(W,H),(9,12,16)); d=ImageDraw.Draw(im); INK=(242,240,234); g=(170,176,184)
    d.text((W/2,300),'Battery Health',font=F('InterDisplay-SemiBold',92),fill=INK,anchor='mm'); d.rounded_rectangle((70,520,W-70,1640),64,fill=(26,31,37))
    d.text((140,690),'Maximum Capacity',font=F('InterDisplay-SemiBold',98),fill=g,anchor='lm'); d.text((130,1010),'87%',font=F('InterDisplay-Bold',430),fill=INK,anchor='lm'); d.rounded_rectangle((140,1370,W-140,1450),40,fill=(58,64,72))
    x=140+1010*.8; d.line((x,1335,x,1485),fill=INK,width=7); d.text((x,1550),'80%',font=F('InterDisplay-SemiBold',84),fill=g,anchor='mm'); im.save(f'{O}/health.png')
def board():
    g=random.Random(3); K=260; W,H=int(2.7*K),int(8.6*K); im=Image.new('RGB',(W,H),(12,20,26)); d=ImageDraw.Draw(im)
    for i in range(90):
        x,y=g.uniform(0,W),g.uniform(0,H); p=[(x,y)]; a=g.choice([0,45,90,135,180,225,270,315])
        for _ in range(3): l=g.uniform(40,140); x+=l*math.cos(math.radians(a)); y+=l*math.sin(math.radians(a)); p.append((x,y)); a+=g.choice([-45,45])
        d.line(p,fill=(34,58,66),width=7)
    for i in range(160): x,y=g.uniform(0,W),g.uniform(0,H); d.ellipse((x-7,y-7,x+7,y+7),fill=(190,150,84))
    im.save(f'{O}/board.png')
def tag(n,a,b=None):
    W,H=1400,700; im=Image.new('RGB',(W,H),CR); d=ImageDraw.Draw(im); z=270 if len(a)<8 else 200; d.text((W/2,H/2-(95 if b else 0)),a,font=F('InterDisplay-Bold',z),fill=INK,anchor='mm'); b and d.text((W/2,H/2+160),b,font=F('InterDisplay-Bold',185),fill=INK,anchor='mm'); im.save(f'{O}/{n}.png')
tag('t_new','new'); tag('t_ref','refurbished'); tag('t_year','1 year','warranty'); tag('t_q','?')
batt('b_new','100%','new',OR,(255,250,240)); batt('b_new_e','100%','new',INK,(255,250,240)); batt('b_old','80%','used',OR,(255,250,240)); batt('b_old_e','80%','used',(150,154,156),(255,250,240)); batt('b_in','','',INK,(170,176,180)); home('home',0); settings(); board()

health()
