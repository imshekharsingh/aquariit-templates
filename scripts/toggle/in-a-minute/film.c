#include "base.h"
// One ice lolly, put down for a minute.
static F YB,M,LE,PR,SLD,SQ,ICE,LET,CH,CHT,PH,RG;static F RX[6],RA[6];static F RZ[6];static V L0,LC,AM,GRD;static F LS,TT;static unsigned char*WT;
static F vn(F x,F y){int i=floorf(x),j=floorf(y);F a=x-i,b=y-j;a=a*a*(3-2*a);b=b*b*(3-2*b);return mx(mx(hs(i,j),hs(i+1,j),a),mx(hs(i,j+1),hs(i+1,j+1),a),b);}
static F smax(F a,F b,F k){return -smin(-a,-b,k);}
static F cap(V p,V a,V b,F r0,F r1){V ba=su(b,a),pa=su(p,a);F h=cl(dt(pa,ba)/dt(ba,ba),0,1);return ln(su(pa,mu(ba,h)))-mx(r0,r1,h);}
#define CYY 1.42f
static V loc(V p){p.y=(p.y+SLD-.0f)/SQ;p.x/=(1+.55f*(1-SQ));p.z/=(1+1.3f*(1-SQ));F a=LE,c=cosf(a),s=sinf(a);p.y-=.5f;V q=v(p.x*c+p.y*s,-p.x*s+p.y*c,p.z);q.y-=CYY-.5f;return q;}
static F ice0(V p){F m=M;
 F hw=mx(.54f,.33f-.05f*cl(p.y/.5f,-1,1),m),hh=mx(.86f,.40f,m),hd=mx(.215f,.105f,m),y0=-.06f*m; /* melts from the edges inwards */
 F wob=.050f*m*(vn(p.x*7+3,p.y*1.6f)-.5f)+.012f*m*sinf(p.y*5+p.x*3);
 F rt=mx(.44f,.28f,m),rb_=mx(.13f,.24f,m),r=p.y>0?rt:rb_;F X=fabsf(p.x)-hw+r,Y=fabsf(p.y-y0)-hh+r;F d2=fminf(fmaxf(X,Y),0)+hypotf(fmaxf(X,0),fmaxf(Y,0))-r;
 F R=mx(.12f,.10f,m);F e=d2+R,f=fabsf(p.z)-hd+R;F d=fminf(fmaxf(e,f),0)+hypotf(fmaxf(e,0),fmaxf(f,0))-R;
 F g=mx(1,.35f,m);if(g>.01f)for(int s=-1;s<=1;s+=2){F c=cap(v(p.x,p.y,fabsf(p.z)),v(s*.19f,-.48f,hd+.035f),v(s*.19f,.44f,hd+.02f),.095f*g,.095f*g);d=smax(d,-c,.045f);}
 /* one bite from the corner */F k=mx(.05f,.16f,m);F b=hypotf(p.x-.62f,p.y-.74f)-.30f;b=smin(b,hypotf(p.x-.33f,p.y-.98f)-.22f,.02f);b=smin(b,hypotf(p.x-.72f,p.y-.40f)-.19f,.02f);d=smax(d,-(b+.012f*sinf(p.z*22)),k);
 /* drops on their way down: each finds its own track, slow at first and quicker as it grows */
 for(int i=0;i<7;i++){F f=PH*(.8f+.07f*i)+i*.37f;int k=floorf(f);F u=f-k;F x=(hs(i*7+1,k+3)*2-1)*.40f*hw/.54f;if(i<4)x=(-.33f+.23f*i)*hw/.54f+.03f*(hs(i,k)-.5f);F w=u*u*.75f+u*.25f;F yy=mx(mx(.55f,-.25f,hs(i,k+11)),-hh/.86f*.90f,w)*hh/.86f+y0;F r=mx(.018f,.050f,ss(0,.55f,u))*mx(1,.25f,ss(.90f,1.f,u))*((i&1)?1-.85f*ss(.72f,.95f,M):1);F tl=mx(.03f,.26f,ss(0,.5f,u))*mx(1,.3f,ss(.85f,1,u));
  if(fabsf(p.x-x)>.15f||fabsf(p.y-yy-.05f)>.22f)continue;V c0=v(x,yy,hd-.012f);V e0=v(p.x-c0.x,(p.y-c0.y)*.88f,p.z-c0.z);d=smin(d,ln(e0)-r,.022f);d=smin(d,cap(p,ad(c0,v(0,.01f,-.010f)),ad(c0,v(.005f*sinf(yy*9+i),tl*.55f,-.026f)),r*.62f,r*.50f),.030f);}
 /* drops that gather on the lower edge */
 for(int i=0;i<4;i++){F f=PH*(1.0f+.13f*i)+i*.29f;F u=f-floorf(f);F x=(-.33f+.23f*i)*hw/.54f;F l=mx(.005f,.105f,u*u);d=smin(d,cap(p,v(x,-hh+y0-l,.02f),v(x,-hh+y0+.05f,.0f),mx(.022f,.043f,u),.045f),.07f);}
 return d+wob;}
#define CX_ .47f
#define CY_ .44f
#define FL .580f
#define DX .25f
#define DZ .36f
static F blk(V p){return ln(v(p.x-CX_,(p.y-CY_)*.85f,p.z*.55f))-.345f+.02f*sinf(p.y*19)*sinf(p.z*15+1);}
static F ice(V p){p=loc(p);{F a=fabsf(p.x)-mx(.58f,.46f,M),b=fabsf(p.y)-mx(1.02f,.90f,M),c=fabsf(p.z)-mx(.27f,.18f,M);F q=hypotf(hypotf(fmaxf(a,0),fmaxf(b,0)),fmaxf(c,0));if(q>.46f)return (q+.02f)*fminf(SQ*1.6f,1);}F d=ice0(p);if(CH>0)d=smax(d,-blk(p),mx(.02f,.09f,cl(CHT,0,1)));return d*fminf(SQ*1.6f,1);}
/* the corner that falls: same ice, cut out, turning as it drops, then a blob that melts flat */
static F chunk(V p){if(CH<=0)return 9;{F y=CYY+CY_,f=fminf(5.2f*CH*CH,y-.10f);V q=v(p.x-CX_-DX*sqrtf(fminf(CH,FL)/FL),p.y-(y-f),p.z-DZ*fminf(CH,FL)/FL);F b=ln(q)-.62f;if(b>.42f)return b;}F T_=CHT;F g=CH;F y=CYY+CY_;F fall=fminf(5.2f*g*g,y-.10f);F land=ss(y-.11f,y-.10f,5.2f*g*g);F mel=ss(.25f,2.6f,g);V q=v(p.x-CX_-DX*sqrtf(fminf(g,FL)/FL),p.y-(y-fall),p.z-DZ*fminf(g,FL)/FL);if(g>FL)return 9;F an=-2.6f*g,c=cosf(an),s=sinf(an);V w=v(q.x*c+q.y*s+CX_,-q.x*s+q.y*c+CY_,q.z);(void)T_;return smax(ice0(w),blk(w),.02f);}
/* drops in the air */
static F air(V p){F o=9;if(ICE<=0||TT>9.2f)return 9;{F b=hypotf(hypotf(fmaxf(fabsf(p.x)-.42f,0),p.z),fmaxf(p.y-.6f,0))-.08f;if(b>.42f)return b;}for(int i=0;i<4;i++){F f=PH*(1.0f+.13f*i)+i*.29f;int k=floorf(f);F u=f-k;if(k<1)continue;F a=u*7;if(a<1){F y=mx(YB,0,a*a);F x=(-.33f+.23f*i)*mx(.54f,.30f,M)/.54f;o=fminf(o,cap(p,v(x,y,.03f),v(x,y+.012f,.03f),.037f,.034f));}}return o;}
static F stick(V p){p.y-=.72f;return rbox(p,v(.190f,.80f,.030f),.028f);}
static F pud(V p){if(PR<.02f)return 9;F a=atan2f(p.z*1.05f,p.x),r=hypotf(p.x,p.z*1.05f);F R=PR*(1+.10f*sinf(2*a+.7f)+.07f*sinf(3*a+2.1f)+.035f*sinf(5*a+PR*3));F q=fmaxf(r-R+.075f,0);F d=(hypotf(q,p.y*1.45f)-.075f)*.62f;
 static const F S[4][4]={{-.98f,.34f,.060f,1.6f},{1.05f,-.42f,.036f,3.4f},{-.96f,-.34f,.042f,4.8f},{-1.14f,.14f,.026f,1.9f}};for(int i=0;i<4;i++){F z=ss(S[i][3],S[i][3]+.12f,TT);if(z<=0)continue;F g=hypotf(p.x-S[i][0],p.z-S[i][1]);d=smin(d,(hypotf(g,p.y*1.5f)-S[i][2]*z)*.62f,.04f);}return d;}
static F pud2(V p){F d=pud(p);if(CH>FL){F mel=ss(.58f,3.2f,CH),pop=ss(.56f,.66f,CH);F h=mx(.23f,.032f,powf(mel,.6f)),r=mx(.17f,.24f,pop)+.05f*mel;V q=v((p.x-CX_-DX)/r,p.y/h,(p.z-DZ)/(r*.95f));F l=ln(q);F e=(l-1)*h*.8f;if(l>1)e=fmaxf(e,(ln(v(p.x-CX_-DX,p.y,p.z-DZ))-r)*.8f);d=smin(d,e,.05f);}return d;}
static F map(V p,int*m){*m=1;F o=p.y;F bd=ln(v(p.x,(p.y-1.3f)*.8f,p.z))-1.05f;if(bd>.45f){if(bd<o){o=bd;*m=2;}}else{if(ICE>0){F c=ice(p)*.80f;if(c<o){o=c;*m=2;}}F s=stick(p);if(s<o){o=s;*m=4;}}{F c=fminf(chunk(p)*.8f,air(p));if(c<o){o=c;*m=5;}}F q=pud2(p);if(q<o){o=q;*m=3;}return o;}
static V env(V d){if(d.y<0)return mv(mu(GRD,.8f),ml(GRD,ad(AM,mu(LC,LS*.8f))),ss(0,-.2f,d.y));V c=mu(AM,.8f+.5f*d.y);F k=dt(d,L0);c=ad(c,mu(LC,LS*(.30f*powf(fmaxf(k,0),5)+6.f*ss(.975f,.992f,k))));/* a large soft window in front */F w=soft(d,nr(v(-.45f,.75f,.55f)),nr(v(.8f,.1f,.3f)),.30f,.42f,.06f);return ad(c,mu(v(1,1,1),1.5f*w));}
static F sh2(V p,V n){F s=1,t=.02f;int m;V q=ad(p,mu(n,.008f));for(int i=0;i<120&&t<5.f;i++){F h=map(ad(q,mu(L0,t)),&m);s=fminf(s,.5f+.5f*h/(.060f*t+.004f));if(s<=0)return 0;t+=cl(h*.7f,.008f,.09f);}s=cl(s,0,1);return s*s*(3-2*s);}
static V gnd(V p,int sh){V n=v(0,1,0);F s=sh?sh2(p,n):1,a=ao(p,n,.4f);V c=ml(GRD,ad(mu(AM,.30f+.70f*a),mu(LC,LS*L0.y*1.15f*s)));/* sunlight that came through the ice falls orange */if(ICE>0)c=ad(c,mu(v(.50f,.14f,.01f),.10f*(1-s)*LS*ss(2.3f,.2f,hypotf(p.x-.35f,p.z-.45f))));F r=p.x*p.x*.020f+(p.z+.2f)*(p.z+.2f)*.0030f;return mu(c,1.04f*expf(-r));}
static V iceC(V p,V n,V d,F s,F a){F l=fmaxf(dt(n,L0),0),co=fmaxf(-dt(d,n),0);int m;F th=0;for(int i=1;i<=6;i++){F h=map(ad(p,mu(L0,.09f*i)),&m);th+=cl(-h/.10f,0,1);}F tr=expf(-th*.75f);F ed=ss(.02f,-.16f,-.0f);(void)ed;
 V al=v(1.f,.27f,.020f);al=mv(al,v(1.f,.15f,.016f),.35f*ss(1.9f,.7f,p.y));
 V c=ml(al,ad(mu(AM,(.45f+.55f*a)*(.80f+.30f*n.y)),mu(LC,LS*(.70f*l*s+.10f+.30f*fmaxf(dt(n,nr(v(-.75f,.35f,.55f))),0)))));
 c=ad(c,ml(v(1.f,.33f,.020f),mu(LC,LS*(.10f+.62f*tr)*(.45f+.55f*a))));
 return c;(void)co;}
static F let(F x,F y){if(!WT)return 0;F a=0;for(int j=-3;j<=3;j++)for(int i=-3;i<=3;i++){int X=(x+.190f+i*.026f)/.380f*380,Y=(1.52f-y-j*.026f)/1.6f*1600;if(X>=0&&X<380&&Y>=0&&Y<1600)a+=WT[Y*380+X]/255.f;}return a/49;}
static V gl(V c,V n,V d,F s,F a,F k0){V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0);F fr=k0+(1-k0)*.8f*powf(1-co,5);return ad(c,mu(env(R),fr*(.35f+.65f*a)*(.5f+.5f*s)));}
static V shade(V p,V n,V d,int m,F t){if(m==1)return gnd(p,1);F s=sh2(p,n),a=ao(p,n,.25f);
 if(m==2){F e=.9f;V q=mu(p,e*26);V nn=nr(ad(n,mu(v(vn(q.x,q.y)-.5f,vn(q.x+9,q.y+5)-.5f,0),.10f*(1-M)+.03f)));V c=iceC(p,n,d,s,a);if(LET>0&&p.z>0){F x=p.x+.018f*n.x,y=p.y-.10f;F k=ss(.02f,-.03f,fabsf(x)-.19f)*ss(1.60f,1.50f,y);c=mv(c,mv(c,v(.80f,.48f,.16f),.5f),LET*k*.6f);c=mv(c,v(.20f,.05f,.012f),LET*.80f*let(x,y)*ss(1.6f,1.5f,y));}return gl(c,nn,d,s,a,.055f+.05f*M);}
 if(m==5)return gl(iceC(p,n,d,s,a),n,d,s,a,.055f);
 if(m==4){F g=vn(p.x*60,p.y*2.2f)*.6f+vn(p.x*140,p.y*5)*.4f;V c=mv(v(.80f,.60f,.38f),v(.66f,.45f,.26f),g*.7f);/* stained where the ice was */c=mv(c,ml(c,v(1,.66f,.34f)),.55f*ss(.50f,.72f,p.y));
  if(WT&&n.z>.5f){int X=(p.x+.190f)/.380f*380,Y=(1.38f-p.y)/1.6f*1600;if(X>=0&&X<380&&Y>=0&&Y<1600)c=mv(c,v(.10f,.035f,.02f),WT[Y*380+X]/255.f*.92f);}
  F l=fmaxf(dt(n,L0),0);c=ml(c,ad(mu(AM,.5f+.6f*a),mu(LC,LS*(.9f*l*s+.20f))));return gl(c,n,d,s,a,.02f);}
 F bw=CH>.5f?ss(.44f,.31f,hypotf(p.x-CX_-DX,p.z-DZ))*ss(3.0f,1.1f,CH):0;bw=fmaxf(bw,ss(.050f,.075f,p.y));V bc=v(0,0,0);if(bw>0)bc=gl(iceC(p,n,d,fmaxf(s,.6f),.6f+.4f*a),n,d,fmaxf(s,.6f),a,.07f);if(bw>=1)return bc;
 n.y=fmaxf(n.y,.30f);n=nr(n);
 /* the puddle: clear orange, the ground shows through at its thin edge */
 if(p.y>.03f&&p.y<.056f){V q=v(0,0,0);for(int i=0;i<6;i++)if(RA[i]>0&&RA[i]<1.2f){F dx=p.x-RX[i],dz=p.z-RZ[i],r=hypotf(dx,dz)+1e-4f,w=r-RA[i]*.85f;F z=expf(-w*w*220)*sinf(w*42)*expf(-RA[i]*3.2f)*(i==5?.40f:.16f);q.x+=dx/r*z;q.z+=dz/r*z;}n=nr(ad(n,q));}
 F h=cl(p.y/.052f,0,1);V g=gnd(v(p.x,.0f,p.z),0);V c=iceC(p,v(0,1,0),d,s,1);c=mu(c,.86f);c=mv(ml(g,v(1,.5f,.12f)),c,.72f+.28f*ss(.1f,.9f,h));c=mu(c,mx(.62f,1,s)*fmaxf(.88f,1+.9f*(dt(n,L0)-L0.y)));
 V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0),fr=.07f+.75f*powf(1-co,5);V rf=env(R);/* what stands in it is mirrored */{F u=.03f;int k=0;V q=ad(p,mu(n,.01f));for(int i=0;i<70&&u<4;i++){F w=map(ad(q,mu(R,u)),&k);if(w<.002f)break;u+=w*.8f;}if(u<4&&(k==2||k==4)){V z=ad(q,mu(R,u));rf=k==2?iceC(z,nrm(z),R,1,1):v(.6f,.42f,.25f);fr+=.16f;}}
 c=ad(mu(c,1-fr),mu(rf,fr));return mv(c,bc,bw);}
#include "smart.h"
#define DUR 12.0f
static void set(F t){if(t>11.15f){F u=(t-11.15f)/.85f;u=u*u*(3-2*u);t=u<.12f?11.15f-u/.12f*1.05f:10.1f*(1-(u-.12f)/.88f);}TT=t;
 M=t<4?.47f*powf(t/4,.85f):.47f+.53f*cl((t-4)/5.2f,0,1);YB=0;
 /* it lets go of the stick a little at a time: each slip is quick, then it holds */
 SLD=0;{static const F A[3]={5.00f,6.70f,8.35f},S[3]={.50f,.05f,.22f};for(int i=0;i<3;i++){F q=t-A[i];if(q>0)SLD+=S[i]*(1-expf(-q*9)*cosf(q*15));}}SLD+=.02f*ss(5,9,t);
 LE=-.02f-.030f*ss(5.f,8.2f,t)-.045f*({F q=t-5.00f;q<0?0:1-expf(-q*7)*cosf(q*17);})+.05f*({F q=t-6.70f;q<0?0:1-expf(-q*7)*cosf(q*15);})+.006f*sinf(t*2.1f);PH=.72f+.42f*t+.055f*t*t;
 YB=fmaxf(CYY-.06f*M-mx(.86f,.40f,M)-SLD-.10f,.12f);
 {F u=cl((t-9.20f)/.95f,0,1);SLD+=.13f*ss(0,.45f,u);SQ=1-.94f*ss(.22f,1,u);ICE=u<1;}
 CH=t-1.80f;CHT=cl((t-1.80f)/2.5f,0,1);LET=0;
 PR=mx(.20f,.66f,sqrtf(cl(t/9.0f,0,1)))+.12f*ss(9.4f,10.2f,t)+.012f*cl((t-10.2f)/2,0,1);
 for(int i=0;i<4;i++){F f0=(1.f+.13f*i),f=PH*f0+i*.29f;int k=floorf(f);/* when this drop let go */F P=(k-i*.29f)/f0;F t0=(-.42f+sqrtf(fmaxf(.1764f+.22f*(P-.72f),0)))/.11f;F dP=.42f+.11f*t;RX[i]=(-.33f+.23f*i)*mx(.54f,.30f,M)/.54f;RZ[i]=.03f;RA[i]=(ICE>0&&k>=1)?t-t0-1.f/(7*f0*dP):-1;}
 RX[4]=CX_+DX;RZ[4]=DZ;RA[4]=-1;RX[5]=0;RZ[5]=0;RA[5]=t-9.72f;
 GRD=v(.135f,.335f,.600f);LC=v(1.f,.95f,.86f);AM=v(.52f,.58f,.70f);LS=.98f;L0=nr(v(-.62f,.95f,-.50f));
 cam(v(0,4.45f,8.35f),v(.10f,1.08f,0),4150);{F k=1+.30f*ease((t-9.25f)/1.05f);FO*=k;CY=1330+(790-1330)*k-60*(k-1)/.30f;CX=540+44*(k-1)/.30f;}}
static unsigned char*GS;/* ten digits and a colon, 98 x 180 each, then the line */
static void put(int sx,int sy,int w,int h,int dx,int dy,F k){for(int y=0;y<h;y+=DIV)for(int x=0;x<w;x+=DIV){int q=(dy+y)/DIV*W+(dx+x)/DIV,z=GS[(sy+y)*1080+sx+x]*k;if(z>TX[q])TX[q]=z;}}
static V ink(void){F t=TT;memset(TX,0,W*H);int a=14*60+(int)(46.99f*powf(cl(t/10.1f,0,1),.92f)),d[5]={a/600,a/60%10,10,a%60/10,a%10};int x=540-(4*98+56)/2;for(int i=0;i<5;i++){int w=i==2?56:98;put(d[i]*98+(98-w)/2,0,w,180,x,1372,1);x+=w;}F k=1-ss(9.15f,9.5f,t);if(k>0)put(0,200,1080,110,0,1540,k*.92f);return v(1,1,1);}
int main(int c,char**g){T=DUR;FILE*f=fopen("stick.raw","rb");if(!f)return 1;WT=malloc(380*1600);if(!fread(WT,1,380*1600,f))return 1;fclose(f);TX=malloc(W*H);GS=malloc(1080*320);f=fopen("type.raw","rb");if(!f||!fread(GS,1,1080*320,f))return 1;return run(c,g,ink);}
