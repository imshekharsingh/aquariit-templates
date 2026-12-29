"""The kettle film's sound: recordings only, no music, each cue on something the picture does. python snd_kettle.py out.wav"""
import sys,json,os; HERE=os.path.dirname(os.path.abspath(__file__))
import foley; foley.DIR=HERE+'/snd'
DUR=20.4
def at(t,c,l,db,s=0.,**k): return dict(clip=c,at=round(t,3),len=l,db=db,**{'from':s},**{'fin':.01,'fout':min(.25,l*.4),**k})
C=[]; o=[4.1,5.5,.3,2.3,1.4,3.4]
for i,(n,a,b) in enumerate(json.load(open(HERE+'/strokes_kettle.json'))): C.append(at(max(0,a),'m_pencil',b-max(0,a)+.03,-26,o[i],rate=.85+.05*(i%3),lp=6000,fin=.03,fout=.08,pan=(0,0,.2,-.2,0,0)[i]))
C+=[at(3.38,'m_rustle',1.5,-25,.3,rate=.7,lp=4500,fin=.2,fout=.7),                                # the drawing leaves the page
 at(4.82,'m_thump',.6,-20,.12,rate=1.25,lp=2600,hp=110,fin=.003),                                # the base
 at(5.0,'m_slide',1.75,-25,2.9,rate=.8,lp=3600,hp=200,fin=.35,fout=.3),at(6.62,'m_clang',.4,-24,.05,rate=.8,lp=4500,fin=.003),   # the body turns shut
 at(6.76,'m_arm',.8,-20,rate=.72,lp=4500,fin=.03,pan=.25),                                       # the lip is drawn out
 at(7.56,'m_slide',1.6,-26,5.1,rate=1.05,lp=4000,hp=260,fin=.2,fout=.6,pan=-.25),                          # the handle bends round
 at(9.18,'m_lid',.9,-15,4.47,rate=.85,lp=4800,fin=.004,fout=.4),                                 # the lid lands flush
 at(9.44,'m_clang',.3,-23,.06,rate=1.25,lp=4500,fin=.003),                                            # the button
 at(10.15,'m_airbrush',1.7,-24,1.,rate=.8,lp=4800,fin=.2,fout=.45),                               # the colour rises
 at(11.74,'m_switch',.26,-15,.27,rate=.85,lp=5200,fin=.002),                                        # the switch
 dict(clip='m_boil',bed=True,at=11.95,len=DUR-11.95,db=-47,lp=3800,hp=170,fin=1.8,fout=1.6),      # it heats up
 at(13.4,'m_steam',6.9,-34,2.5,rate=.9,lp=6500,hp=300,fin=.9,fout=2.2,pan=.1)]                    # and steams
if __name__=='__main__': foley.main({'dur':DUR,'foley':C},sys.argv[1]); foley.master(sys.argv[1],sys.argv[1],-18.5)
