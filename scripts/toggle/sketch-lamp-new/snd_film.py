"""Sound of the modern lamp film: real CC0 recordings only, one on each thing the picture shows. python3 snd_film.py out.wav"""
import sys,json,os; HERE=os.path.dirname(os.path.abspath(__file__))
from timing import new,DUR,OFF; import foley; foley.DIR=HERE+'/snd'
def now(t,c,l,db,s=0.,**k): return dict(clip=c,at=round(t,3),len=round(l,3),db=db,**{'from':s},**{'fin':.01,'fout':min(.25,l*.4),**k})
def at(t,c,l,db,s=0.,**k):      # t and l on the clock of the first cut; long sounds shorten with the picture
    a=new(max(.05,t)); return now(a,c,l if l<.45 else max(.4,new(min(18.3,t+l))-a),db,s,**k)
C=[dict(clip='birds2',bed=True,at=1.45,len=11.2,db=-53,lp=3400,fin=.12,fout=1.4,pan=-.5),dict(clip='night',bed=True,at=12.0,len=DUR-12.0,db=-53,lp=2600,fin=1.4,fout=.4),dict(clip='night',bed=True,at=0,len=1.6,db=-53,lp=2600,fin=.05,fout=.15)]
for q,g,v in((.12,0,1.),(OFF[0],-3,.93),(OFF[1],-3,.9)):                   # the switch: on, off, and off again at the very end
    C+=[now(q-.02,'clicks',.2,-5+g,1.92,rate=.85*v,lp=7000,fin=.001),now(q-.01,'clicks',.2,-9+g,3.55,rate=.6*v,lp=4500,fin=.002),now(q-.005,'tap2',.2,-8+g,rate=.62*v,lp=2600,fin=.002)]
C+=[at(0.,'pencil_line',.30,-24,.24,rate=.62,lp=5200,fin=.06),at(.28,'pencil_write',1.0,-20,7.5,rate=.62,lp=5200,fin=.1,fout=.3),at(1.15,'pencil_write',.85,-22,4.3,rate=.6,lp=4800,fin=.15,fout=.2)]
for i,(a,b) in enumerate(json.load(open(HERE+'/strokes_film.json'))):      # the short strokes after the one line
    C.append(at(a,'pencil_write',max(.09,min((b-a)*.62,.4)),-21-(2 if i>1 else 0),.3+1.17*i%8,lp=6200,rate=.9+.03*(i%4),fin=.015,fout=.05,pan=.1))
C+=[at(3.98,'tap2',.15,-18,rate=1.15,lp=4200,fin=.002),
 at(4.35,'paper_slide1',.4,-23,rate=.7,lp=5000,fin=.08),at(4.72,'paper_slide2',.5,-25,.02,rate=.62,lp=4000,fin=.1),at(5.28,'tap2',.15,-24,rate=.85,lp=2600,fin=.002),
 at(5.9,'r_metal_tap',.4,-19,rate=.7,lp=5000,fin=.002),at(6.0,'tin_roll',.75,-27,5.6,rate=1.3,lp=3600,fin=.1),at(6.48,'plate_down',.45,-17,2.13,rate=.8,lp=3600,fin=.004),
 at(6.75,'r_iron_ring',1.9,-29,.3,rate=.62,lp=3800,fin=.6,fout=.7),
 at(9.08,'clicks',.2,-14,1.92,lp=6500,fin=.002),
 at(9.2,'r_lid',.3,-24,rate=.9,lp=5200,fin=.02)]
C+=[at(9.35+.1*k,'r_metal_tap' if k%2 else 'cup_down',.16,-29+k%2,0. if k%2 else .42,rate=1.3+.1*k,lp=6500,fin=.004) for k in range(5)]
C+=[at(11.20+.16*k,('clicks','cup_down','r_lid','clicks','r_metal_tap')[k],.18,(-20,-22,-20,-19,-16)[k],(1.92,.42,0.,3.55,0.)[k],rate=1.15-.05*k,lp=6200,fin=.002) for k in range(5)]
C+=[at(12.35,'cloth_push1',.35,-29,rate=.5,lp=2400,fin=.12),at(12.95,'cloth_push2',.35,-31,rate=.5,lp=2200,fin=.12),
 at(14.93,'clicks',.2,-5,1.92,rate=.85,lp=7000,fin=.001),at(14.94,'clicks',.2,-9,3.55,rate=.6,lp=4500,fin=.002),at(14.945,'tap2',.2,-8,rate=.62,lp=2600,fin=.002),
 at(16.2,'hinge',1.3,-31,.05,rate=1.35,lp=2600,fin=.25,fout=.35),at(17.5,'clicks',.18,-23,1.92,rate=.85,lp=4200,fin=.002),
 at(16.5,'paper_slide1',.5,-26,rate=.6,lp=4200,fin=.12),at(17.56,'tap2',.15,-21,rate=1.05,lp=3600,fin=.002)]   # the sketch lifts off, the logo lands
if __name__=='__main__': foley.main({'dur':DUR,'foley':C},sys.argv[1]); foley.master(sys.argv[1],sys.argv[1],-18.5)
