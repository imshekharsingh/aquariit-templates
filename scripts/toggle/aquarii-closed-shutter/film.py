"""One maker for the short service films.
  film.py times <post>            words + voice lengths -> <post>/times.json   (voice: <post>/voice/line0.wav.. + words.json)
  film.py ink <post> <a> <b> [k]  inks the pictures of anim.py and sets the captions -> BL_OUT/ink
<post> = the piece's folder beside this one"""
import sys,json,os,re; CMD,POST=sys.argv[1:3]; HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; DIR=HERE+POST+'/'; ARG=sys.argv[3:]
norm=lambda w:re.sub(r'[^a-z0-9%]','',w.lower()); clean=lambda l:re.sub(r'\{[ob]:|\}','',l)
FJ=json.load(open(DIR+'film.json')); F=FJ['lines']
if CMD=='times':
    import soundfile as sf
    H=json.load(open(DIR+'voice/words.json')); t=.12; S=[]; CAPS=[]
    for i,l in enumerate(F):
        d=sf.info(f'{DIR}voice/line{i}.wav').duration; w=H[i]; want=[norm(x) for x in l['say'].split()]; have=[x[0] for x in w]
        if want!=have: print('WORDS DIFFER',i,want,have)
        assert len(want)==len(have); gap=l.get('gap',.55) if i<len(F)-1 else FJ.get('tail',1.7)
        S.append(dict(scene=l['scene'],line=i,at=round(t,3),d=round(d,3),w=[[a,round(t+b,3)] for a,b in w])); n=0; st=[]
        for c in l.get('cuts',[]): z=next(j for j,x in enumerate(want) if x==c['word'] and j>=c.get('after',0)); S.append(dict(scene=c['scene'],at=round(t+w[z][1],3),d=round(d-w[z][1],3),w=[[a,round(t+b,3)] for a,b in w[z:]],cut=1))
        for c in l['cap']: st.append(t+w[n][1]); n+=len(clean(' '.join(c)).split())
        assert n==len(want),(i,n,len(want))
        for k,c in enumerate(l['cap']): CAPS.append({'from':0 if not i and not k else round(st[k]-.06,2),'to':round(st[k+1]-.06 if k+1<len(st) else t+d+.3,2),'lines':c})
        t+=d+gap
    end=round(t,2); CAPS[-1]['to']=end+1
    for i,q in enumerate(S): q['from']=0 if not i else round(int((q['at']-(.12 if q.get('cut') else .3))*12)/12,4)
    for i,q in enumerate(S): q['to']=S[i+1]['from'] if i+1<len(S) else end
    for q in S:                                              # the words of a new scene come with its first picture
        if q.get('cut') or not q['from']: continue
        i=next(i for i,c in enumerate(CAPS) if c['from']>q['from']-.02 and c['from']<q['from']+.5); CAPS[i]['from']=q['from']; CAPS[i-1]['to']=min(CAPS[i-1]['to'],q['from'])
    TL=round(end-FJ.get('tail',1.7)+.15+FJ.get('hold',0),2); CAPS[-1]['to']=TL; CAPS.append({'from':TL,'to':end+1,'lines':FJ.get('last',['{b:Message us}','your website link.'])})      # how to reach us, on the last still picture
    json.dump(dict(scenes=S,caps=CAPS,end=end,frames=int(end*12)+1),open(DIR+'times.json','w'),indent=1); print(POST,end,'s',[(q['scene'],q['from']) for q in S]); sys.exit()
T=json.load(open(DIR+'times.json')) if os.path.exists(DIR+'times.json') else None
PEN=HERE+'aquarii-busiest-day/'; os.chdir(PEN); sys.argv=['pen','0','0']; src=open('pen.py').read().split('def rough(')
import numpy as np
h=src[0].replace('W,H=1440,2560','W,H=1440,1800').replace('(1920,1080,1)','(1350,1080,1)').replace('(1080,1920)','(1080,1350)').replace('np.arange(1920)','np.arange(1350)')
h=re.sub(r"k=np\.clip\(\(yy-1385\).*?im=im\*\(1-k\)","k=np.clip((TOP+70-yy)/70,0,1); k=np.maximum(k,np.clip((yy-BOT)/75,0,1)); im=im*(1-k)",h,flags=re.S)
h=h.replace("over(im,t,n); im.save(f'{OUT}/{n:04d}.png',compress_level=1)","return im").replace("COL=dict(","COL=dict(warm=np.array([255,203,110],np.float32),sky1=np.array([44,62,108],np.float32),dusk=np.array([126,146,190],np.float32),dusk2=np.array([84,103,150],np.float32),fake=np.array([112,120,142],np.float32),navy=np.array([20,34,70],np.float32),")
h=h.replace('im=im*(1-k)+PAP*k','im=im*(1-k)+FADE*k'); assert 'FADE' in h
BOT=1070; __file__=PEN+'pen.py'; exec(h); TOP=235; OFF=230; FADE=PAP; NIGHT=False
CO={'o':'#c85f00','b':'#2f68b0'}; NV=(20,34,70); CO2={'o':'#ffb070','b':'#ffcb6e'}
rich=lambda l:[(p[3:-1],(CO2 if NIGHT else CO)[p[1]]) if p[0]=='{' else (p,'#f6f3ed' if NIGHT else '#142246') for p in re.split(r'(\{[ob]:[^}]*\})',l) if p]
def mid(d,yb,l,z,u=1.):
    f=FT(z); ps=rich(l); xx=540-sum(f.getlength(p) for p,_ in ps)/2; assert xx>=50,('too wide',l)
    for p,c in ps: d.text((xx,yb),p,font=f,fill=c,anchor='ls'); xx+=f.getlength(p)
G2=np.random.default_rng(2).normal(0,2.2,(1920,1080,1)).astype(np.float32)
def sheet(im):                                               # the 4:5 drawing on the tall page
    b=np.zeros((1920,1080,3),np.float32)+PAP
    if NIGHT: b[:960]=COL['sky1']; b[960:]=COL['dusk2']
    b=np.clip(b+G2,0,255); a=np.asarray(im,np.float32); b[OFF:OFF+1350]=a; return Image.fromarray(np.uint8(b))
from PIL import ImageChops
def logo(im,w,x0,y0,u):
    g=LOGO.resize((w,w*LOGO.height//LOGO.width),1); b=(x0,y0,x0+g.width,y0+g.height); base=im.crop(b); im.paste(Image.blend(base,ImageChops.multiply(base,g),u),b)
FULL=('jumpq',) if False else ('twopages',) if False else ('drain',) if False else ('facade',) if False else ('racepage',) if False else ('slowpg',) if False else ('codes',) if False else ('dial',) if False else ('codekey',) if False else ('follow',) if False else ('front1',) if True else ('train1',) if False else ()                     # first pictures that use the sheet down to its edge
if CMD=='ink':
    IN=os.environ['BL_OUT']; O_=IN+'/ink'; os.makedirs(O_,exist_ok=True); a,b=map(int,ARG[:2]); k=int(ARG[2]) if len(ARG)>2 else 1
    P=json.load(open(DIR+'post.json')) if os.path.exists(DIR+'post.json') else {}
    for n in range(a,min(b,T['frames']),k):
        p=f'{O_}/f{n:04d}.png'
        if os.path.exists(p) and k==1: continue
        t=n/12; NIGHT=max((z for z in T['scenes'] if z['from']<=t+1e-6),key=lambda z:z['from'])['scene']=='night'
        if NIGHT: FADE=np.zeros((1350,1,3),np.float32)+COL['dusk2']; FADE[:675]=COL['sky1']
        else: FADE=PAP
        BOT=1070+(210*(1-float(ez((t-T['scenes'][1]['from']+.31)/.3))) if T['scenes'][0]['scene'] in FULL else 0)
        LG=T['scenes'][-1]['at']+.1
        if False:                                    # no headline in the middle: the picture may stand higher, until the logo comes
            LG=next(w[1] for w in T['scenes'][-1]['w'] if w[0]=='first')+.25; TOP=235-175*float(ez((t-T['scenes'][1]['to'])/.5)-ez((t-LG+.35)/.4))
        if False or False or False or True or False: LG=T['caps'][-1]['from']-.05; TOP=235-175*float(ez((t-T['scenes'][0]['to']+(.30 if False or True else 0))/(.3 if False or True else .4))-ez((t-LG+.35)/.4))
        if True or False: q=float(ez((t-T['scenes'][1]['from']+.31)/.3)); OFF=230-round(80*q); BOT=1290-140*q; TOP=-70   # higher on the page: wheels stay clear of the words
        im=sheet(frame(n)); d=ImageDraw.Draw(im,'RGBA'); S=T['scenes'][-1]; i=max(j for j,q in enumerate(T['scenes']) if q['from']<=t+1e-6)
        q=next((c for c in T['caps'] if c['from']<=t<c['to']),None)
        if q and not(i==0 and P.get('slides') and (P['slides'][0].get('only') or set(norm(x) for x in clean(' '.join(q['lines'])).split())<=set(norm(x) for x in clean(' '.join(P['slides'][0]['head'])).split()))):
            for j,l in enumerate(q['lines']): mid(d,1428+j*88,l,76)
        if T['scenes'][i]['scene']=='hundred':                # where the number comes from
            mid(d,330,'Measured in 2025.',44); mid(d,386,'Source in the caption.',44)
        if i==0 and P.get('slides'):                         # the question stands on top while the first scene runs
            u=1-float(ez((t-T['scenes'][1]['from']+(.48 if True or False else .35))/(.22 if True or False else .3))); l2=Image.new('RGBA',im.size); d2=ImageDraw.Draw(l2); H_=P['slides'][0]['head']; z=100
            while max(sum(FT(z).getlength(p) for p,_ in rich(l)) for l in H_)>940: z-=2
            for j,l in enumerate(H_): mid(d2,330+j*(z+12),l,z)
            l2.putalpha(l2.getchannel('A').point(lambda v:int(v*u))); im.paste(l2,(0,0),l2)
        if i==len(T['scenes'])-1:
            u=float(ez((t-LG)/(.25 if False or False or False or True or False else .6))); 
            if u>0: logo(im,300,390,215,u)
        im.save(p+'_.png',compress_level=1); os.rename(p+'_.png',p)
