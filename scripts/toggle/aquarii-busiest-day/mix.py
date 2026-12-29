"""Sound of the pen film: the voice and real CC0 recordings (scripts/sound/foley). No music, no synth."""
import sys,json,os; ROOT=os.path.abspath('../../..'); sys.path.insert(0,ROOT+'/scripts/blender/voiced'); import mixlib as M, numpy as np
V='voice'; R=os.environ['BL_OUT']+'/rec'; os.makedirs(R,exist_ok=True)
for q in ('/scripts/blender/voiced/rec','/scripts/sound/foley'):
    for f in os.listdir(ROOT+q):
        if f.endswith('.flac') and not os.path.exists(f'{R}/{f}'): os.symlink(f'{ROOT}{q}/{f}',f'{R}/{f}')
M.REC=R; d=json.load(open('times.json')); T=[x['at'] for x in d['TM']]; m=M.Mix(d['end'])
def W(i,w,n=0): return T[i]+[q for q in d['TM'][i]['w'] if q[0].startswith(w)][n][1]
for i in range(8): m.voice(f'{V}/line{i}.wav',T[i])
def crowd(a,b,g,up=.4,down=.3):                              # people talking, too soft to make out a word
    t=a
    while t<b: L=min(5.6,b-t+.4); m.put(t,m.smp('cafe',.2,L,1.,lo=180,hi=2600,fi=up if t==a else .3,fo=down if t+L>b else .4),g,0); t+=5.3
def pencil(t,s,g=.07,r=1.): m.put(t,m.smp('pencil_line',.1,s,r,lo=250,hi=6500,fi=.04,fo=.12),g)
dw=W(0,"and")-.1; sale,dn=W(1,"then"),W(1,"stops")+.25
crowd(0,T[1]-.2,.20,.05,.25); crowd(sale+.4,T[2]-.1,.20,2.,.4); crowd(T[3]+.4,T[4]-.5,.07); crowd(T[4]-.2,T[5]-.4,.07); crowd(T[6]-.1,T[7]-.3,.15)
for t in(dw+.17,dn+.17): m.hit(t,'thud',.22,pre=.01,d=.4,hi=3000); m.hit(t+.2,'wood2',.10,pre=.01,d=.3)
for t in(T[2]-.3,T[4]-.25,T[5]-.25,T[6]-.2,T[7]-.2): pencil(t,.75)
for i in range(3): m.hit(T[2]+.55+i*.32,'tap1',.08,pre=.01,d=.18,rate=1+.08*i); 
c=W(3,'so')
for i in range(3): pencil(c-.1+i*.3,.3,.05,1.1); m.hit(c+.35+i*.3,'wood1',.08,pre=.01,d=.25,rate=1+.06*i)
ln=W(4,'line')
for i in range(4): m.hit(ln+i*.1,'metal_tap',.045,pre=.01,d=.2,rate=1+.07*i,hi=5000)
k0=W(4,'an')-.1
for i in range(4):
    if k0+i*.95<T[5]-.5: m.hit(k0+i*.95+.1,'paper_slide1',.06,pre=.02,d=.3)
s,o=W(5,'stops'),W(5,'other'); m.hit(s+.05,'thud',.18,pre=.01,d=.4,hi=2500); m.hit(o+.05,'tap2',.2,pre=.01,d=.15,rate=.8); m.hit(o+.27,'metal_tap',.08,pre=.01,d=.3)
q=W(6,'still'); 
for t in(W(7,'send'),W(7,'and')+.35): m.hit(t+.03,'tap1',.12,pre=.01,d=.2)
m.put(T[1]-.35,m.smp('pencil_write',.4,1.9,1.,lo=250,hi=6500,fi=.03,fo=.25),.10)          # the shop is drawn again
for i in range(5): m.hit(T[1]+.5+i*.42,'wood1',.035,pre=.01,d=.16,rate=1.15+.05*(i%2))    # a few steps on a normal day
m.hit(q+.17,'wood2',.2,pre=.01,d=.3); m.hit(q+.17,'tap2',.12,pre=.01,d=.18); m.out(os.environ['BL_OUT']+'/sound.wav')
