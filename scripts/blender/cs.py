import sys,glob; from PIL import Image
p=sorted(glob.glob(sys.argv[1]+'/*.png'))[::int(sys.argv[2])]; n=13; r=-(-len(p)//n); c=Image.new('RGB',(n*152,r*268))
for i,q in enumerate(p): c.paste(Image.open(q).convert('RGB').resize((150,266)),(i%n*152,i//n*268))
c.save('s.jpg',quality=88)
