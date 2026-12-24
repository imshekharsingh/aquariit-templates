"Flat artwork for the new-drive reel: the laptop's screens, the numbers that count seconds and the drive labels."
from PIL import Image,ImageDraw,ImageFont
import os; O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'nd'); os.makedirs(O,exist_ok=True)
F=lambda n,z: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{n}.otf',z)
CR=(242,240,234); OR=(255,106,26); W,H=2288,1440
def grad(a,b,w=W,h=H):
    im=Image.new('RGB',(w,h)); d=ImageDraw.Draw(im)
    for y in range(h): k=y/h; d.line((0,y,w,y),fill=tuple(int(p+(q-p)*k) for p,q in zip(a,b)))
    return im
def start(n,label=None):
    im=grad((10,30,36),(6,18,23)); d=ImageDraw.Draw(im)
    if label: d.text((W/2,175),label,font=F('InterDisplay-Bold',240),fill=CR,anchor='mm')
    im.save(f'{O}/{n}.png')
def desk(n,label=None):
    im=grad((250,158,78),(24,84,98)); d=ImageDraw.Draw(im)
    for r,c in(((900,(250,178,112)),(690,(240,128,62)),(480,(206,74,24))) if label else ((900,(243,134,66)),(690,(248,160,92)),(480,(253,196,136)))): d.ellipse((W/2-r,H*.86-r,W/2+r,H*.86+r),fill=c)
    d.rectangle((0,H-150,W,H),fill=(16,40,48))
    for i,c in enumerate(((242,240,234),(255,106,26),(74,170,176),(250,196,110),(120,140,150))): x=W/2+(i-2)*150; d.rounded_rectangle((x-50,H-125,x+50,H-25),26,fill=c)
    if label: d.text((W/2,175),label,font=F('InterDisplay-Bold',240),fill=(255,250,244),anchor='mm')
    im.save(f'{O}/{n}.png')
def count():
    "8 x 6 little pictures, 0 to 47, read row by row from the top left; white on black, used as a mask"
    cw,ch=640,400; im=Image.new('L',(cw*8,ch*6),0); d=ImageDraw.Draw(im); f=F('InterDisplay-Bold',330); g=F('InterDisplay-SemiBold',170)
    for n in range(48):
        x,y=(n%8)*cw,(n//8)*ch; a=d.textlength(str(n),font=f); b=d.textlength('s',font=g); x0=x+cw/2-(a+b+24)/2; d.text((x0,y+318),str(n),font=f,fill=255,anchor='ls'); d.text((x0+a+24,y+318),'s',font=g,fill=255,anchor='ls')
    im.convert('RGB').save(f'{O}/count.png')
def task(n,on):
    im=Image.new('RGB',(W,H),(11,20,25)); d=ImageDraw.Draw(im); d.text((110,140),'Performance',font=F('InterDisplay-Bold',112),fill=CR,anchor='lm'); y=250
    for a,b,big in(('CPU','12%',0),('Disk 0','HDD',1),('Disk 1','SSD',1),('Wi-Fi','On',0)):
        hot=big and on; h=300 if big else 190; d.rounded_rectangle((80,y,W-80,y+h),48,fill=(255,106,26) if hot else (25,38,45)); z=180 if big else 104; c=(16,20,24) if hot else (150,162,170); f=F('InterDisplay-Bold' if big else 'InterDisplay-Medium',z)
        d.text((170,y+h/2),a,font=f,fill=c,anchor='lm')
        if hot or not big: d.text((W-170,y+h/2),b,font=f,fill=c,anchor='rm')
        y+=h+30
    im.save(f'{O}/{n}.png')
def still_():
    "a dark desktop whose app does not open"
    im=grad((12,38,45),(7,21,27)); d=ImageDraw.Draw(im); d.rounded_rectangle((W/2-420,H-215,W/2+420,H-25),60,fill=(28,52,60))
    for i,c in enumerate(((190,188,182),(56,120,126),(255,106,26),(196,154,88),(110,128,138))): x=W/2+(i-2)*158; d.rounded_rectangle((x-62,H-182,x+62,H-58),32,fill=c)
    im.save(f'{O}/st_d.png')
def label(n,big,small,bg,fg):
    im=Image.new('RGB',(1300,1500),bg); d=ImageDraw.Draw(im); d.text((650,640),big,font=F('InterDisplay-Bold',430),fill=fg,anchor='mm'); d.text((650,1010),small,font=F('InterDisplay-SemiBold',150),fill=fg,anchor='mm'); im.save(f'{O}/{n}.png')
start('st_h','Hard drive'); start('st_s','SSD'); desk('dk'); desk('dk_h','Hard drive'); desk('dk_s','SSD'); count(); task('tm_g',0); task('tm_b',1); still_(); label('l_ssd','SSD','500 GB',(255,106,26),(16,20,24)); label('l_hdd','HDD','500 GB',(232,229,221),(20,24,29))
