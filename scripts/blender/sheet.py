import sys; from PIL import Image
o=sys.argv[1]; ims=[Image.open(p).convert('RGB') for p in sys.argv[3:]]; h=int(sys.argv[2]); ims=[i.resize((round(i.width*h/i.height),h)) for i in ims]
c=Image.new('RGB',(sum(i.width+8 for i in ims),h)); x=0
for i in ims: c.paste(i,(x,0)); x+=i.width+8
c.save(o,quality=88)
