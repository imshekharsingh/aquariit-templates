#include "base.h"
// Refresh: a sheet of soft jelly pulled down into a drop
// Each pull ends in letting go, and the new colour runs out through the jelly from where it was pulled. Two pulls, two colours, one loop.
#define T 10.f
static F PL,SW,SPIN;static int WH;
static F pull(F t){/* 0 up, 1 fully pulled: a slow draw, a short hold, then it lets go and settles like jelly */
 t=fmodf(t+2*T,5.f);F a=ease((t-.12f)/2.25f);F u=t-2.85f;if(u<=0)return mx(.20f,1,a);
 F up=ss(0,.10f,u);(void)up;F w=7.6f,k=3.3f;F e=expf(-k*u)*(cosf(w*u)+k/w*sinf(w*u));return .20f+.80f*e*(1-ss(1.55f,2.1f,u));}
static F sweep(F t){return ease((fmodf(t+2*T,5.f)-2.95f)/1.60f);}
static V tint(V pink,V blue,V p){/* which colour this spot has now */F d=sqrtf(p.x*p.x*.8f+(p.y-1.3f)*(p.y-1.3f)*.5f);F k=ss(d-.55f,d+.55f,SW*5.6f-.55f);k=WH?1-k:k;return mv(pink,blue,k);}
static F seg(V p,V a,V b,F*h){V pa=su(p,a),ba=su(b,a);*h=cl(dt(pa,ba)/dt(ba,ba),0,1);return ln(su(pa,mu(ba,*h)));}
static F map(V p,int*m){F y0=mx(1.45f,-.42f,PL);
 F sheet=rbox(su(p,v(0,2.62f,.26f)),v(2.6f,1.25f,.24f),.22f);
 F up=ss(.55f,.12f,PL);V q=su(p,v(0,y0,mx(.34f,.24f,up)));q.z*=1.10f;F ball=(ln(q)-.60f)/1.08f;
 F h;F s=seg(p,v(0,mx(1.55f,1.72f,up),mx(.28f,.20f,up)),v(0,y0+.25f,.32f),&h);F r=mx(.40f,.27f,ss(0,.62f,h))+.10f*ss(.7f,1.f,h);r=mx(r,.42f,ss(.75f,.15f,PL));F d=smin(sheet,s-r,.95f);d=smin(d,ball,mx(.62f,.80f,up));
 F w=p.z;*m=0;F o=w;if(d*.9f<o){o=d*.9f;*m=1;}return o;}
static const V KEY={-.55f,.60f,.85f};
static F arrow(F x,F y){/* a round arrow, 1 inside */F r=sqrtf(x*x+y*y),a=atan2f(y,x);F R=.235f,w=.034f;F g=fabsf(r-R)-w;/* gap at the top right */F ga=a-.62f;F gap=(a>.62f&&a<1.45f);F c1x=R*cosf(1.45f),c1y=R*sinf(1.45f),d1=sqrtf((x-c1x)*(x-c1x)+(y-c1y)*(y-c1y))-w;F d=gap?1:g;d=fminf(d,d1);
 /* head at a=.62, pointing up along the ring */F hx=R*cosf(.62f),hy=R*sinf(.62f),tx=-sinf(.62f),ty=cosf(.62f),nx=cosf(.62f),ny=sinf(.62f);F u=(x-hx)*tx+(y-hy)*ty,q=(x-hx)*nx+(y-hy)*ny;F k=fmaxf(-u-.030f,(u*.62f+fabsf(q)*.80f)-.078f)-.010f;d=fminf(d,k);(void)ga;return ss(.005f,-.005f,d);}
static V env(V d){F h=cl(d.y*.5f+.5f,0,1);V c=mu(mv(mv(v(.95f,.50f,.56f),v(.50f,.66f,.95f),WH?1-SW:SW),v(.97f,.93f,.96f),h),.50f);V a=nr(v(-.72f,.50f,.42f));F k=soft(d,a,v(0,0,0),1,1,.1f);(void)k;V u=nr(cr(a,v(0,1,0))),w=cr(a,u);F q=dt(d,a);if(q>0){F x=dt(d,u)/q,y=dt(d,w)/q;c=ad(c,mu(v(1,.99f,.98f),8.f*ss(.17f,.13f,fabsf(x))*ss(1.05f,.85f,fabsf(y))));}V b=nr(v(.93f,.05f,.30f));u=nr(cr(b,v(0,1,0)));w=cr(b,u);q=dt(d,b);if(q>0){F x=dt(d,u)/q,y=dt(d,w)/q;c=ad(c,mu(v(.98f,.97f,1.f),4.f*ss(.07f,.045f,fabsf(x))*ss(1.3f,1.f,fabsf(y))));}return c;}
static V shade(V p,V n,V d,int m,F t){V L=nr(KEY);F l=fmaxf(dt(n,L),0),a=ao(p,n,.5f),sh=shadow(ad(p,mu(n,.006f)),L,.20f);V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0);int q;
 if(m==1){/* light goes in, spreads and comes out warmer: thin parts glow */F th=0;for(int i=1;i<=5;i++){F s=.11f*i;th+=cl(-map(ad(p,mu(d,s)),&q)/s,0,1)/5;}F bk=0;for(int i=1;i<=5;i++){F s=.13f*i;bk+=cl(.5f+.5f*map(ad(p,mu(L,s)),&q)/s,0,1)/5;}
  V deep=tint(v(.80f,.030f,.135f),v(.035f,.13f,.86f),p),lite=tint(v(1.05f,.23f,.34f),v(.22f,.50f,1.10f),p);V al=mv(lite,deep,cl(th*1.25f,0,1));F wl=cl((dt(n,L)+.45f)/1.45f,0,1);V c=ml(al,ad(mu(tint(v(1.f,.86f,.88f),v(.88f,.94f,1.f),p),.42f*(.4f+.6f*a)),mu(v(1,.97f,.95f),.78f*wl*mx(.45f,1,sh))));c=ad(c,mu(tint(v(1.f,.20f,.27f),v(.16f,.42f,1.f),p),.26f*bk*(1-th*.5f)));
  F y0=mx(1.45f,-.42f,PL);F ax=p.x,ay=p.y-y0,cs=cosf(SPIN),sn=sinf(SPIN),ik=p.z>.4f?arrow(ax*cs-ay*sn,ax*sn+ay*cs):0;c=mv(c,mu(v(1,.97f,.965f),.62f+.42f*wl),ik);F f=.050f+.70f*powf(1-co,5);return ad(c,mu(env(R),f*(.4f+.6f*a)*(ik>0?.6f:1)*(1-ss(.90f,1.30f,p.y))));}
 V al=tint(v(.98f,.66f,.67f),v(.62f,.79f,.98f),p);V am=ad(mu(tint(v(1.f,.95f,.97f),v(.95f,.98f,1.f),p),.40f*(.2f+.8f*a)),mu(v(1.f,.965f,.93f),.72f*l*sh));/* pink light through the jelly tints its own shade */V c=ml(al,am);c=ad(c,mu(tint(v(.55f,.06f,.10f),v(.05f,.13f,.55f),p),.58f*(1-sh)*(.3f+.7f*a)));F r2=p.x*p.x*.05f+(p.y+.2f)*(p.y+.2f)*.02f;return mu(c,1.06f*expf(-r2));}
static unsigned char*T3;/* the word and the three small lines, each a 1080x260 strip */
static void set(F t){F q=fmodf(t+2*T,T);WH=q>=5;PL=pull(q);SW=sweep(q);F u=fmodf(q,5.f);SPIN=-1.1f*(PL-.20f)/.80f*(u<2.85f)-(u>=2.85f?1.1f*((PL-.2f)/.8f>0?0:0)+mx(1.1f,6.2831853f,ease((u-2.85f)/1.45f)):0);cam(v(0,-.5f,9.f),v(0,.12f,.2f),2520);CY=905;}
static F S2[W*H*3];static unsigned char ED[W*H];
static void smart(void){trace(1);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F m=0;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){int a=x+i,b=y+j;if(a<0||b<0||a>=W||b>=H)continue;for(int k=0;k<3;k++)m=fmaxf(m,fabsf(B[(b*W+a)*3+k]-B[(y*W+x)*3+k]));}ED[y*W+x]=m>.018f;}
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(ED[y*W+x]){V s=v(0,0,0);for(int q=0;q<9;q++){V c=ray(x+(q%3+.5f)/3,y+(q/3+.5f)/3);s=ad(s,v(fminf(c.x,2.f),fminf(c.y,2.f),fminf(c.z,2.f)));}F*p=B+(y*W+x)*3;p[0]=s.x/9;p[1]=s.y/9;p[2]=s.z/9;}}
static void frame(F t,unsigned char*o,int fi){F m=fabsf(pull(t+.017f)-pull(t-.017f));int n=m>.012f?(m>.05f?7:4):1;if(n==1){set(t);smart();}else{memset(S2,0,sizeof S2);for(int b=0;b<n;b++){set(t+((b+.5f)/n-.5f)*.6f/30);CX=540+(b*3%8)/8.f-.44f;CY=905+(b*5%8)/8.f-.44f;trace(1);
  #pragma omp parallel for
  for(int i=0;i<W*H*3;i++)S2[i]+=fminf(B[i],2.f)/n;}memcpy(B,S2,sizeof B);CX=540;}
 set(t);F u=fmodf(t+2*T,5.f);F a=ss(.55f,.25f,u)+0,g=ss(2.05f,2.35f,u)*ss(3.05f,2.85f,u),d=ss(3.55f,3.9f,u)*ss(4.95f,4.65f,u);a=ss(4.80f,5.0f,u)+ss(1.95f,1.65f,u);if(a>1)a=1;
 V ink=tint(v(.36f,.02f,.10f),v(.02f,.07f,.36f),v(0,-1.6f,0));
 #pragma omp parallel for
 for(int i=0;i<W*H;i++){int y=i/W,x=i%W;F q=0;if(y>=1385&&y<1495)q=T3[(y-1385)*W+x]/255.f;if(y>=1500&&y<1560){int k=(y-1500)*W+x;q=.86f*(a*T3[W*260+k]+g*T3[W*520+k]+d*T3[W*780+k])/255.f;}for(int k=0;k<3;k++){F z=tmo(B[i*3+k]);z=mx(z,k==0?ink.x:k==1?ink.y:ink.z,cl(q,0,1));z+=(hs(x+k*7+fi*13,y)-.5f)/140;o[i*3+k]=cl(z*255+.5f,0,255);}}}
int main(int c,char**g){FILE*f=fopen("tx.raw","rb");T3=malloc(W*1040);if(!f||fread(T3,1,W*1040,f)<W*1040)return 1;unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){int n=T*30+.5f;for(int i=0;i<n;i++){if(atof(g[1])<-1.5f&&i%150<88)continue;frame(i/30.f,o,i);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){frame(atof(g[i]),o,i);fwrite(o,1,W*H*3,stdout);}}
