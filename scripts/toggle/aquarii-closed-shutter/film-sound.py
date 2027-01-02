"""Sound of a service film: the voice and real CC0 recordings on what moves in the picture. No music, no synth. python film-sound.py <post>"""
import sys,json,os; TG=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; ROOT=TG+'../../'; sys.path.insert(0,ROOT+'scripts/blender/voiced'); import mixlib as M, numpy as np
D=TG+sys.argv[1]+'/'; R=os.environ['BL_OUT']+'/rec'; os.makedirs(R,exist_ok=True)
for q in ('scripts/blender/voiced/rec','scripts/sound/foley'):
    for f in os.listdir(ROOT+q):
        if f.endswith('.flac') and not os.path.exists(f'{R}/{f}'): os.symlink(os.path.abspath(f'{ROOT}{q}/{f}'),f'{R}/{f}')
M.REC=R; T=json.load(open(D+'times.json')); m=M.Mix(T['end'])
SH=('383828',1.15,.95,1.5)
def crowd(a,b,g,up=.4,down=.4):
    t=a
    while t<b-.3: L=min(5.6,b-t+.3); m.put(t,m.smp('cafe',.2,L,1.,lo=180,hi=2600,fi=up if t==a else .3,fo=down if t+L>b else .4),g,0); t+=5.3
def pencil(t,s=.7,g=.07,r=1.): m.put(max(0,t),m.smp('pencil_line',.1,s,r,lo=250,hi=6500,fi=.04,fo=.12),g)
def steps(a,b,g=.035):
    i=0
    while a+i*.42<b: m.hit(a+i*.42,'wood1',g,pre=.01,d=.16,rate=1.15+.05*(i%2)); i+=1
for k,q in enumerate(T['scenes']):
    if 'line' in q: m.voice(f"{D}voice/line{q['line']}.wav",q['at'])
    n=q['scene']; a,b=q['from'],q['to']; W=lambda w:[x for x in q['w'] if x[0].startswith(w)][0][1]
    if k: pencil(a,.7)
    if n in('slow','endfast'): m.put(a,m.smp('clock_tick',0,b-a,1.,fi=.1,fo=.3),.12)
    if n in('road','near') or n.startswith('end'): steps(a+.5,b-.4) if n!='road' else [m.hit(a+.4+i*.2,'wood1',.035,pre=.01,d=.12,rate=1.2+.05*(i%2)) for i in range(int((b-a-.6)/.2))]
    if n in('fake','hundred'): crowd(a,b,.16 if n=='fake' else .08)
    if n=='fake': pencil(W('arent')-.3,.9,.08,.9)
    if n=='hundred':
        for i in range(12): m.hit(W('in')+.4+i*.15,'tap1',.05,pre=.01,d=.12,rate=.9+.03*i)
    if n in('clock','phone'):
        c=W('count')-.1 if n=='clock' else W('open')+.4
        for i in range(int((b-c)*2.5)): m.hit(c+(i+1)*.4,'tap2',.13,pre=.01,d=.12,rate=1.1-.12*(i%2))
        m.hit(W('off')+.05,'tap1',.1,pre=.01,d=.15)
    if n=='two': m.put(W('write')-.12,m.smp('pencil_write',.4,1.05,1.,lo=250,hi=6500,fi=.03,fo=.15),.16); m.hit(W('proof')+.15,'tap2',.2,pre=.01,d=.18,rate=.8)
    if n=='trays': m.hit(W('signature')+.08,'thud',.24,pre=.01,d=.35,hi=3000); m.hit(W('asks')+.38,'paper_slide1',.2,pre=.02,d=.35); m.hit(W('asks')+.4,'wood2',.12,pre=.01,d=.25); m.hit(W('usually')+.28,'paper_slide2',.2,pre=.02,d=.35); m.hit(W('usually')+.3,'wood2',.12,pre=.01,d=.25)
    if n=='pwd':
        z=a+.25
        while z+.6<b:
            for i in range(4): m.hit(z+.1+i*.1,'tap1',.07,pre=.005,d=.09,rate=1.1)
            m.hit(z+.5,'metal_tap',.12,pre=.01,d=.25,rate=.8); z+=.75
    if n=='lapse': m.hit(W('website')+.2,'thud',.24,pre=.01,d=.4,hi=2500); pencil(W('email')-.05,.35,.14); 
    if n=='racksok': m.hit(W('when')+.32,'tap2',.18,pre=.01,d=.18,rate=.8)
    if n=='near':
        for i in range(3): m.hit(W('copies')+.05+i*.28,'wood1',.1,pre=.01,d=.25,rate=1+.06*i)
    if n=='fakeline': crowd(a,b,.14); steps(W('buy'),b-.2,.06); m.hit(W('buy')+.12,'tap2',.2,pre=.01,d=.18,rate=.8)
    if n=='gate': m.hit(W('gate')-.2,'metal_tap',.12,pre=.01,d=.35,rate=.8); m.hit(W('gate')+.05,'wood2',.14,pre=.01,d=.3); steps(W('people')-.2,b-.2,.05)
    if n in('mail','mailgood'):
        s0,g=(.5+.12,.42) if n=='mail' else (.5+.12,.34); N=5 if n=='mail' else 8
        for i in range(N):
            if a+s0+i*g+.2<b: m.hit(a+s0+i*g+.2,'paper_slide1' if i%2 else 'paper_slide2',.13,pre=.03,d=.28,rate=1+.05*(i%3))
    if n=='unsigned': m.hit(W('needs')+.12,'tap2',.2,pre=.01,d=.18,rate=.8)
    if n=='signed': m.hit(W('signature')+.08,'thud',.24,pre=.01,d=.35,hi=3000); m.hit(W('signature')+.08,'paper_slide1',.06,pre=.02,d=.25)
    if n=='lock': m.hit(W('fix')+.22,'metal_tap',.24,pre=.01,d=.35,rate=.75); m.hit(W('fix')+.23,'wood2',.14,pre=.01,d=.25)
    if n=='cal':
        r=W('address')-.35; z=(r-a-.35)/13
        for i in range(13): m.hit(a+.35+(i+1)*z,'tap1',.045,pre=.01,d=.1,rate=1.1+.02*(i%3))
        pencil(r,.5,.12)
    if n=='racksok': m.hit(W('backup')-.1,'metal_tap',.12,pre=.01,d=.3); m.hit(W('backup')+.45,'tap2',.14,pre=.01,d=.15,rate=.8)
    if n in('check','endcheck'): m.put(a+.4,m.smp('cloth1',0,.7,.8,fi=.15,fo=.3),.06)
    if n=='lockshop': m.hit(W('padlock')+.1,'tap2',.14,pre=.01,d=.18); m.hit(W('https')+.1,'tap2',.12,pre=.01,d=.18,rate=1.1); m.hit(W('so')+.66,'metal_tap',.24,pre=.01,d=.35,rate=.75); m.hit(W('so')+.66,'wood2',.12,pre=.01,d=.3); steps(.2,1.6,.03)
    if n in('seal','far'):
        i=0
        while .3+i*.85<b:
            z=.3+i*.85; i+=1
            if z>a+.3: m.hit(z,'paper_slide1' if i%2 else 'paper_slide2',.10,pre=.02,d=.3)
    if n=='seal': m.hit(W('seals'),'metal_tap',.16,pre=.01,d=.35,rate=.75); m.hit(W('nobody')+.05,'tap2',.16,pre=.01,d=.18,rate=.8)
    if n=='far': m.hit(W('who')+.05,'tap2',.18,pre=.01,d=.18,rate=.7)
    if n=='twins': m.hit(W('scam')+.35,'wood2',.12,pre=.01,d=.25); m.hit(W('scam')+.6,'wood2',.12,pre=.01,d=.25,rate=.94)
    if n=='bump': m.hit(a+.62,'thud',.30,pre=.01,d=.4,hi=3000); m.hit(a+.63,'metal_tap',.2,pre=.01,d=.35,rate=.7); steps(a+1.35,b-.1,.06)
    if n=='sold': [m.hit(a+max(0,-.02+j*.15),'paper_slide1' if j%2 else 'paper_slide2',.15,pre=.02,d=.25,rate=1.1+.04*j) for j in range(6)]; m.hit(a+.93,'thud',.30,pre=.01,d=.4,hi=3000); m.hit(a+.93,'wood2',.14,pre=.01,d=.3)
    if n=='bots': [m.hit(a+.62+j*.27+.24,'paper_slide1' if j%2 else 'paper_slide2',.13,pre=.03,d=.25,rate=1+.04*(j%3)) for j in range(9) if a+.9+j*.27<b]; m.hit(W('tap')+.05,'tap2',.18,pre=.01,d=.18,rate=.8)
    if n=='spot': [m.hit(a+z,'wood1',.13,pre=.01,d=.25,rate=r_) for z,r_ in((.40,1.1),(.90,.95),(1.40,1.1),(1.90,.95)) if a+z<b]
    if n=='nearer': m.hit(W('second')+.22,'wood1',.2,pre=.01,d=.3,rate=.95); m.hit(W('its')+.21,'tap2',.13,pre=.01,d=.18); m.hit(W('its')+.55,'tap2',.13,pre=.01,d=.18,rate=1.1); m.hit(W('zero')+.36,'metal_tap',.2,pre=.01,d=.3,rate=.75)
    if n=='spell':
        s0=W('address')-.1; dt=(W('before')-.2-s0)/3; [m.hit(s0+i*dt+.30,'tap2' if i!=2 else 'metal_tap',.15,pre=.01,d=.2,rate=1.1 if i!=2 else .7) for i in range(4)]
    if n=='addr': [(m.hit(W('letter')+z,'wood1',.15,pre=.01,d=.25,rate=r_)) for z,r_ in((.08,1.1),(.40,.95))]
    if n=='endlock': m.hit(a+.35,'metal_tap',.13,pre=.01,d=.35,rate=.75)
    if n=='signin': [m.hit(a+.1+i*.11,'tap1',.09,pre=.005,d=.09,rate=1.1) for i in range(6)]
    if n=='facade': [m.hit(a+z,'paper_slide1',.14,pre=.02,d=.25) for z in(.05,.2)]; m.hit(a+.84,'thud',.36,pre=.01,d=.5,hi=3000); steps(a+1.3,b-.1,.06)
    if n=='pair': m.hit(W('copy')-.40,'paper_slide2',.22,pre=.02,d=.4); [m.hit(W(w),'wood1',.15,pre=.01,d=.25,rate=r_) for w,r_ in(('name',1.),('photos',1.08))]; m.hit(W('lower')+.16,'thud',.28,pre=.01,d=.35,hi=2800)
    if n=='twoaddr': [m.hit(W('copy')-.05+.32*i,'paper_slide2',.16,pre=.02,d=.3) for i in(0,1)]; [m.hit(W('they')+z,'paper_slide1',.17,pre=.02,d=.3) for z in(-.1,.25)]
    if n=='typed': [m.hit(W('type')-.15+i*.075,'tap2',.10,pre=.005,d=.08,rate=1.1+.04*(i%3)) for i in range(0,13)]; m.hit(W('don')-.2,'paper_slide2',.16,pre=.02,d=.3); m.hit(W('advert')-.03,'thud',.26,pre=.01,d=.35,hi=2800)
    if n=='card': m.hit(a+.28,'wood1',.18,pre=.01,d=.25); [m.hit(W('money')-.35+i*.16,'paper_slide1' if i%2 else 'paper_slide2',.12,pre=.02,d=.25) for i in range(7)]
    if n=='endcopy': [m.hit(W('copied')-.28+.28*i,'wood2',.18,pre=.01,d=.3) for i in range(2)]; [m.hit(W('message')+.06+.25*i,'thud',.28,pre=.01,d=.4,hi=2800,rate=1.05-.08*i) for i in range(2)]; steps(a+.1,b-.4,.04)
    if n=='drain': [m.hit(a+.30+i*.17,'paper_slide1' if i%2 else 'paper_slide2',.15,pre=.02,d=.3) for i in range(6)]; m.hit(a+1.42,'thud',.30,pre=.01,d=.4,hi=3000)
    if n=='twosame': [m.hit(W(w)+z,'metal_tap',.18,pre=.01,d=.35,rate=r_) for w,z,r_ in(('can',.05,.9),('same',.05,.8))]
    if n=='twopages': [m.hit(a+z+.12,'thud',.26,pre=.01,d=.35,hi=2800,rate=r_) for z,r_ in((.50,1.1),(.95,.95))]
    if n=='boxes': [m.hit(W(w)-.08,'wood2',.20,pre=.01,d=.35,hi=2800,rate=r_) for w,r_ in(('cookies',1.1),('our',1.),('big',.9))]
    if n=='peek': [m.hit(a+z,'tap2',.24,pre=.01,d=.18) for z in(.42,1.30)]; [m.hit(a+z+.1,'thud',.26,pre=.01,d=.35,hi=2800) for z in(1.04,1.80)]
    if n=='carry': [m.hit(W(w)+z,'wood2',.2,pre=.01,d=.3,rate=r_) for w,z,r_ in(('box',.15,1.1),('bring',.25,1.),('code',.1,.9))]; steps(a+.1,b-.2,.05)
    if n=='leave': steps(W('some')-.3,b-.1,.06)
    if n=='clean': [m.hit(W('let')-.05+.17*i,'paper_slide2' if i%2 else 'paper_slide1',.16,pre=.02,d=.3) for i in range(3)]; m.hit(W('small')+.05,'wood1',.16,pre=.01,d=.25)
    if n=='pagend': [m.hit(W('how')+.09+.22*i,'thud',.18,pre=.01,d=.3,hi=2800,rate=1.15-.05*i) for i in range(6)]; m.hit(W('message')-.25,'paper_slide1',.2,pre=.02,d=.4); m.hit(W('message')+.3,'wood1',.16,pre=.01,d=.25)
    if n=='twodoors': [m.hit(W(w)+z,'metal_tap',.18,pre=.01,d=.35,rate=r_) for w,z,r_ in(('pizza',-.1,.9),('bank',.05,.8))]
    if n=='leak': m.hit(W('broken')+.1,'wood2',.22,pre=.01,d=.3); m.hit(W('broken')+.25,'thud',.2,pre=.01,d=.35,hi=2500); m.hit(W('password'),'metal_tap',.18,pre=.01,d=.35,rate=1.)
    if n=='tryall':
        z0=W('they')-.1; z=max(.35,(b-z0-.35)/4)
        for i in range(4): m.hit(z0+i*z+.45*z+.1,'metal_tap',.13,pre=.01,d=.25,rate=.85+.03*i); steps(z0+i*z,z0+i*z+.3,.05)
    if n=='each': [m.hit(W('give')-.1+i*.22+.27,'metal_tap',.14,pre=.01,d=.3,rate=.8+.08*i) for i in range(4)]
    if n=='ring': [m.hit(W('app')-.1+i*.28+.58,'tap2',.15,pre=.01,d=.18,rate=.9+.06*i) for i in range(4)]
    if n=='enddoor': m.hit(a+.35,'metal_tap',.13,pre=.01,d=.35,rate=.8)
    if n=='askb': m.hit(a+.25,'tap2',.16,pre=.01,d=.18); steps(a+9,b)
    if n=='rooms': m.hit(W('light')-.05,'tap1',.2,pre=.01,d=.15,rate=.8); m.hit(W('contacts'),'wood1',.14,pre=.01,d=.25)
    if n=='opened': [m.hit(W('opens')-.15+i*.38+.2,'wood2',.16,pre=.01,d=.3,rate=.9+.06*i) for i in range(4)]
    if n=='needs': m.hit(W('location')+.05,'wood1',.16,pre=.01,d=.25); m.hit(W('torch')+.1,'wood1',.14,pre=.01,d=.25,rate=.9); pencil(W('doesnt')-.05,.45,.15)
    if n=='shut': [m.hit(W('take')-.1+i*.36+.27,'wood2',.18,pre=.01,d=.3,rate=1.-.05*i) for i in range(4)]; m.hit(W('take')+1.2,'tap1',.16,pre=.01,d=.15,rate=.8)
    if sys.argv[1] in('25-page-stuck','26-sofa') and n in('slowpg','queue'):    # the photo bumps against the phone
        for i in range(9 if sys.argv[1]=='25-page-stuck' else 0):
            h=.17+.62*i
            if a<=h<b: m.hit(h,'thud' if i%2==0 else 'wood2',.20-.012*i,pre=.01,d=.3,hi=2600,rate=1.0-.04*(i%3))
        if sys.argv[1]=='26-sofa':
            for c0 in(0,2.6,5.2):
                for z,w_,v_,r_ in((.22,'thud',.24,1.),(.24,'wood2',.12,.9),(1.22,'paper_slide2',.16,.8),(1.42,'thud',.12,1.2),(1.75,'tap2',.10,.9),(2.05,'tap2',.10,.95)):
                    if a<=c0+z<b: m.hit(c0+z,w_,v_,pre=.01,d=.35,hi=2800,rate=r_)
    if n in('slowpg','queue'): [m.hit(a+.25+i*.5,'tap2',.10,pre=.01,d=.12,rate=1.1-.1*(i%2)) for i in range(int((b-a-.2)/.5))]
    if n=='queue': [m.hit(W('often')+i*.16+.05,'wood2',.20-.03*i,pre=.01,d=.3,rate=.9-.05*i) for i in range(3)]; m.hit(W('photos')+.25,'thud',.12,pre=.01,d=.25,hi=2500)
    if n=='toobig': m.hit(a+.6,'thud',.22,pre=.01,d=.35,hi=2500)
    if n=='shrink': m.hit(W('send')+.2,'paper_slide1',.2,pre=.02,d=.4); m.hit(W('send')+.95,'wood1',.18,pre=.01,d=.25,rate=1.1); m.hit(W('rest')+.1,'paper_slide2',.18,pre=.02,d=.4); m.hit(W('rest')+.45,'wood1',.16,pre=.01,d=.25); steps(W('then' if sys.argv[1]=='26-sofa' else 'now'),b-.1,.05)
    if n=='codes': m.hit(a+.06,'metal_tap',.14,pre=.005,d=.3,rate=1.15); m.hit(a+.34,'paper_slide1',.15,pre=.02,d=.3); m.hit(a+1.03,'tap2',.10,pre=.01,d=.15)
    if n=='same': m.hit(a+.15,'wood1',.15,pre=.01,d=.25); m.hit(W('almost')+.20,'wood1',.15,pre=.01,d=.25,rate=.95); m.hit(W('same')+.1,'paper_slide1',.14,pre=.02,d=.3)
    if n=='peel': [m.hit(a+.25+i*.26,'paper_slide2' if i%2 else 'paper_slide1',.17,pre=.03,d=.4,rate=.9+.06*i) for i in range(5)]
    if n=='town': m.hit(W('over')-.10,'paper_slide2',.16,pre=.02,d=.4); m.hit(W('over')+.40,'paper_slide1',.16,pre=.02,d=.4,rate=.9)
    if n=='slip': m.hit(a+.42,'wood1',.17,pre=.01,d=.3,rate=.9); m.hit(W('this')+.05,'tap2',.15,pre=.01,d=.18)
    if n=='right': m.hit(W('name')+.14,'tap2',.2,pre=.01,d=.18,rate=.8); m.hit(W('first'),'paper_slide2',.17,pre=.02,d=.4); m.hit(W('first')+.37,'metal_tap',.17,pre=.01,d=.35,rate=1.1)
    if n=='dial': m.hit(a+.60,'metal_tap',.26,pre=.01,d=.35,rate=.9)
    if n=='swaps': [m.hit(h+.13,'tap2',.20,pre=.01,d=.18,rate=r_) for h,r_ in((W('five')+.25,1.),(W('five')+.41,1.08),(W('zero')+.25,.95))]
    if n=='spring': [m.hit(a+.10+.07*i,'tap2',.09,pre=.005,d=.1,rate=1.1) for i in(2,3,5)]; z=W('too')+.45; m.hit(z,'metal_tap',.34,pre=.005,d=.5,rate=.6); m.hit(z+.03,'thud',.26,pre=.01,d=.4,hi=3000); m.hit(z+.36,'metal_tap',.14,pre=.005,d=.4,rate=.8)
    if n=='three': [m.hit(a+.28+.09*i,'wood1',.10-.015*i,pre=.01,d=.2,rate=1.2-.05*i) for i in range(4)]; [m.hit(W(w)-.08,'thud',.36,pre=.005,d=.45,hi=2800,rate=1.05-.1*j) for j,w in enumerate(('three','random','words'))]; m.hit(W('long')+.09,'metal_tap',.36,pre=.005,d=.5,rate=.65); m.hit(W('long')+.10,'thud',.30,pre=.005,d=.4,hi=3000,rate=.9)
    if n=='blank': [m.hit(W('pick')-.15+.14*j,'paper_slide1',.14,pre=.02,d=.25,rate=1+.06*j) for j in range(3)]
    if n in('codekey','cut','rest') or n=='never':               # the phone hums while it rings
        e_=W('hang')+.24 if n=='never' else b
        for i in range(40):
            for z in(0,.12,.24,.36,.48,.60):
                h=i*1.3+z
                if a+(.4 if n=='never' else 0)<=h<e_-.05: m.hit(h,'tap2',.055,pre=.005,d=.09,rate=.6)
    if n in('cut','rest'):
        for h in ([W(w)+.06 for w in('four','eight','two')] if n=='cut' else [W('every')+.28,W('digit')+.31,W('cuts')]): m.hit(h,'metal_tap',.24,pre=.005,d=.3,rate=1.15); m.hit(h,'wood2',.16,pre=.005,d=.2,rate=1.1)
    if n=='rest': m.hit(W('their')+.45,'metal_tap',.18,pre=.005,d=.5,rate=.8)
    if n=='door': z=W('opens')-.10; m.hit(a+.38,'thud',.22,pre=.01,d=.35,hi=2600); m.hit(a+.86,'metal_tap',.20,pre=.005,d=.3,rate=.95); m.hit(z-.20,'metal_tap',.28,pre=.005,d=.4,rate=.65); m.hit(z+.04,'wood1',.20,pre=.01,d=.4,rate=.8); m.hit(z+.50,'thud',.24,pre=.01,d=.4,hi=2600)
    if n=='never': m.hit(a+.22,'thud',.24,pre=.01,d=.35,hi=2600); m.hit(W('hang')+.24,'tap2',.22,pre=.01,d=.18,rate=.8); m.hit(W('call')+.05,'paper_slide1',.18,pre=.02,d=.35); m.hit(W('never')-.05,'wood1',.14,pre=.01,d=.25)
    if sys.argv[1]=='aquarii-closed-shutter':                        # carts against the shutter, heard from both sides; one bell; the shutter goes up
        bump=lambda h,v,hi=5000: (m.hit(h,'metal_tap',v,pre=.005,d=.4,rate=.62,hi=hi),m.hit(h+.01,'thud',v*.9,pre=.01,d=.4,hi=min(hi,3000)),m.hit(h+.09,'metal_tap',v*.4,pre=.005,d=.3,rate=.8,hi=hi))
        roll=lambda h,d,v: [m.hit(h+i*.085,'wood1',v*(.7+.3*(i%3)/2),pre=.005,d=.07,rate=1.5+.1*(i%2)) for i in range(int(d/.085))]
        if n=='front1': bump(.42,.34); roll(.02,.36,.05); roll(.85,.9,.05); roll(2.0,.55,.05)
        if n=='front2': bump(2.62,.28); roll(3.0,1.0,.045); roll(4.1,.55,.05); bump(4.72,.28); roll(5.1,.9,.045)
        if n in('back1','back2'): e_=b if n=='back1' else W('who')-.3; m.put(a,m.smp('clock_tick',0,e_-a,1.,fi=.15,fo=.1),.13)
        if n=='back1': bump(a+.95,.10,700); bump(a+2.05,.10,700)
        if n=='back2': m.hit(W('who')-.28,'wood2',.16,pre=.01,d=.3); m.put(W('message')-.03,m.smp('200318',.18,b-W('message')+.1,1.,lo=250,hi=9000,fi=.005,fo=.5),.15)
        if n=='raise1': m.put(a+.36,m.smp(SH[0],SH[1],SH[2],SH[3],lo=90,hi=6000,fi=.04,fo=.2),.26); roll(a+.6,.8,.05); m.hit(W('set')+.12,'metal_tap',.2,pre=.005,d=.3,rate=1.25); m.hit(W('set')+.14,'tap2',.2,pre=.01,d=.18)
    if sys.argv[1]=='32-who-comes-in':                          # small wheels, a rope going tight, a crowd at the door, and one cart that rolls in
        WW={}
        for q_ in T['scenes']:
            for x in q_['w']: WW.setdefault(x[0],x[1])
        X=lambda i,a_:next(x[1] for x in T['scenes'][i]['w'] if x[0]==a_); AD=X(1,'last')+.05; PE=X(2,'people'); NO=X(4,'not'); OF=X(4,'off')
        roll=lambda h,d,v,r=1.5: [m.hit(h+i*.085,'wood1',v*(.7+.3*(i%3)/2),pre=.005,d=.07,rate=r+.1*(i%2)) for i in range(int(d/.085))]
        bump=lambda h,v: (m.hit(h,'thud',v,pre=.01,d=.35,hi=3000),m.hit(h+.01,'metal_tap',v*.7,pre=.005,d=.3,rate=.7))
        if n=='train1': roll(.02,.34,.06); bump(.36,.30); m.hit(.37,'wood2',.16,pre=.005,d=.2,rate=.7); bump(1.08,.18); roll(1.38,.40,.05)
        if n=='train2':
            m.hit(1.80,'thud',.16,pre=.01,d=.3,hi=2600); bump(2.80,.12)
            for h_,r_ in((WW['visitor']-.28,1.35),(AD-.20,1.2)): roll(h_,.40,.05,r_); m.hit(h_+.55,'thud',.16,pre=.01,d=.3,hi=2600)
            [m.hit(WW['chat']+.06+.11*i,'tap2',.13,pre=.005,d=.12,rate=1.0+.12*i) for i in range(3)]; m.hit(WW['counter']+.08,'metal_tap',.24,pre=.005,d=.25,rate=1.4); m.hit(WW['counter']+.10,'wood2',.14,pre=.005,d=.15,rate=1.4); [m.hit(AD+.30+.12*i,'metal_tap',.12-.03*i,pre=.005,d=.2,rate=.9) for i in range(3)]
        if n=='jam1': roll(a+.12,.45,.07); bump(a+.62,.34); bump(a+1.0,.24); bump(a+1.38,.18); roll(PE,.9,.06)
        if n=='still1': m.hit(X(3,'of')+.25,'metal_tap',.14,pre=.01,d=.3,rate=.6); m.hit(X(3,'do')+.26,'wood2',.13,pre=.01,d=.3,rate=.7); [m.hit(X(3,'use')+.05+.10*i,'tap2',.13,pre=.005,d=.12,rate=1.0+.12*i) for i in range(3)]
        if n=='drop1': roll(a+.12,.45,.05); m.hit(NO,'metal_tap',.18,pre=.005,d=.3,rate=1.1); roll(NO,.4,.035,.9); roll(NO+.3,.4,.03,.9); m.hit(OF+.22,'thud',.14,pre=.01,d=.3,hi=2600); m.hit(OF+.50,'tap2',.15,pre=.005,d=.15,rate=.9); m.hit(OF+.96,'thud',.22,pre=.01,d=.3,hi=3000); m.hit(OF+.97,'paper_slide1',.10,pre=.01,d=.2)
    if sys.argv[1]=='30-shoes':                                 # the shoes stomp: one step each time a sole lands
        import math
        def stomp(f,t0,t1,v):
            k=0
            for i in range(600):
                h=t0+i/120
                if h>=t1: break
                for ph in(0,math.pi):
                    if math.sin(f(h)+ph)>0>=math.sin(f(h+1/120)+ph): m.hit(h,'thud',v,pre=.01,d=.3,hi=2600,rate=1.0+.06*(k%2)); m.hit(h,'wood1',v*.45,pre=.01,d=.2,rate=.9+.05*(k%3)); k+=1
        g=lambda t:t*7.2+3.4
        if n in('follow','tied'): stomp(g,a,b,.24 if n=='follow' else .16)
        if n=='pages': stomp(g,W('now')-.05,b,.22); [m.hit(h+.05,'paper_slide1' if i%2 else 'paper_slide2',.18,pre=.02,d=.35) for i,h in enumerate((a,W('now')-.12,W('and')-.12))]
        if n=='tied': m.hit(W('called')+.14,'wood2',.20,pre=.01,d=.3,rate=1.15)
        if n=='clear': m.hit(W('clear')+.34,'tap2',.34,pre=.01,d=.2,rate=.8); m.hit(W('cut')-.10,'wood2',.34,pre=.005,d=.25,rate=1.35); m.hit(W('cut')+.45,'thud',.20,pre=.01,d=.35,hi=2600)
        if n=='lost': m.hit(W('off')+.10,'tap2',.28,pre=.01,d=.18,rate=.85); [m.hit(W('off')+.12+z,'thud',.12,pre=.01,d=.25,hi=2600,rate=1.2) for z in(.28,.57)]; stomp(lambda t:(t-a)*8,W('in')+.2,W('in')+1.5,.13)
    if n=='readers': m.hit(a+.35,'wood2',.12,pre=.01,d=.3)
    if n=='jumpq': m.hit(a+.47,'paper_slide1',.16,pre=.02,d=.3); m.hit(a+.70,'tap2',.26,pre=.01,d=.18,rate=.8); m.hit(a+1.07,'thud',.32,pre=.01,d=.4,hi=3000)
    if n=='misstap': m.hit(a+.45,'paper_slide2',.14,pre=.02,d=.3); m.hit(W('arrives')+.12,'thud',.2,pre=.01,d=.35,hi=2500)
    if n=='calm': m.hit(W('jump')-.42,'thud',.26,pre=.01,d=.35,hi=2500); m.hit(W('jump')+.30,'thud',.26,pre=.01,d=.35,rate=1.1,hi=2500); m.hit(W('message')-.2,'paper_slide1',.18,pre=.02,d=.3); m.hit(W('message')+.05,'wood1',.16,pre=.01,d=.25)
    if n=='landed': m.hit(W('tap')-.15,'wood1',.16,pre=.01,d=.25); m.hit(W('where'),'tap2',.24,pre=.01,d=.18,rate=1.05)
    if n=='shove': steps(a+.15,a+1.05,.06); [m.hit(W('everyone')-.34+.27*i,'wood2' if i%2 else 'thud',.17,pre=.01,d=.3,rate=1.1-.06*i) for i in range(3)]; steps(W('everyone')+.35,W('everyone')+1.1,.05)
    if n=='kept': m.hit(a+.35,'wood2',.12,pre=.01,d=.3); steps(W('turns')-.35,W('turns')+.4,.06); m.hit(W('turns')+.42,'wood1',.17,pre=.01,d=.25)
    if n=='tickbot': m.hit(W('tick')+.05,'tap2',.24,pre=.01,d=.18,rate=.8); m.hit(W('tick')-.2,'metal_tap',.12,pre=.01,d=.3,rate=.8)
    if n=='many': [m.hit(a+.5+i*.22,'metal_tap',.14,pre=.01,d=.3,rate=.7+.06*i) for i in range(3)]; m.hit(W('stolen')+.02,'metal_tap',.14,pre=.01,d=.3,rate=1.1); [m.hit(W('buy')+.15+i*.22,'paper_slide1',.15,pre=.02,d=.3) for i in range(2)]
    if n=='gatein': m.hit(a+1.3,'metal_tap',.18,pre=.01,d=.35,rate=.7); m.hit(W('lets')-.35,'wood2',.16,pre=.01,d=.3); steps(W('lets')-.9,b-.1,.05)
    if n=='quiet': steps(a+.2,b-.3,.045); m.hit(W('stop')+.4,'metal_tap',.18,pre=.01,d=.35,rate=.7)
    if n=='gateend': steps(a+.2,b-.6,.03)
    if n=='laterq': m.hit(a+.98,'tap2',.24,pre=.01,d=.18,rate=.8)
    if n=='window': m.hit(W('found')-.05,'tap2',.16,pre=.01,d=.18); m.hit(a+.5,'wood2',.10,pre=.01,d=.3)
    if n=='thief': m.hit(W('news')-.2,'paper_slide1',.18,pre=.02,d=.35); steps(W('thieves')-.1,b-.4,.05)
    if n=='night': m.hit(W('automatic')+.12,'tap2',.20,pre=.01,d=.18); steps(W('closes')-1.4,W('closes')+.3,.045); m.hit(W('closes')+.42,'wood2',.26,pre=.01,d=.3); m.hit(W('closes')+.46,'metal_tap',.12,pre=.01,d=.3); steps(W('closes')+.7,b-.1,.045)
    if n=='homes': [m.hit(W('updates')+.32+i*.22,'wood2',.17,pre=.01,d=.3,rate=1.05-.05*i) for i in range(3)]
m.out(os.environ['BL_OUT']+'/sound.wav')
