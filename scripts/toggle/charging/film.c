#include "base.h"
// Charging: thick gold honey runs down into a glass battery and fills it
static F LV,TM,ST,Y0,Y1;/* the thread runs from Y1 down to Y0 */static unsigned char*NM;
static F bx(F x,F y,F w,F h,F r){F a=fabsf(x)-(w-r),b=fabsf(y)-(h-r);return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
#define SC 345.f
#define TY 850.f
#define BW .92f
#define BH 1.42f
static F bat(F x,F y){F a=bx(x,y,BW,BH,.40f),b=bx(x,y-BH-.10f,.36f,.17f,.09f);return smin(a,b,.10f);}
static F srf(F x){/* the honey's surface: heaped where the thread lands, slow swell elsewhere */return LV+ST*.075f*expf(-x*x/.022f)+ST*.03f*cosf(x*9-TM*5.f)*expf(-fabsf(x)*2.2f)+.012f*sinf(x*2.6f+TM*1.4f);}
static F thr(F y){F s=srf(0);F g=ss(Y0-.02f,Y0+.35f,y)*(y>Y0?1:0),h=ss(Y1+.05f,Y1-.9f,y);if(Y0<=LV+.02f)g=1;return g*h*(.052f+.010f*sinf(y*5+TM*7.f)+.075f*expf(-(y-s)/.09f)*ST+.03f*ss(1.2f,3.f,y));}
static V honey(F dp,F x,F y){/* deeper is redder; light pools low down */V c=v(1.55f*expf(-dp*.07f),.80f*expf(-dp*.40f),.085f*expf(-dp*1.9f));return c;}
static V wall(F x,F y){F g=(LV+BH)/(2*BH);V w=mv(v(.007f,.011f,.030f),v(.014f,.024f,.066f),ss(-3,2.5f,y));F d=fmaxf(bat(x,y),0);F gl=cl(mx(.10f,1.35f,powf(g,.85f))*expf(-d/mx(.35f,3.2f,g*g))*mx(ss(1.9f,-.8f,y-LV-.3f),1,g*g),0,1);V hot=gl<.42f?mv(v(.030f,.036f,.13f),v(.60f,.150f,.200f),ss(0,.42f,gl)):mv(v(.60f,.150f,.200f),v(1.f,.66f,.255f),ss(.42f,1.f,gl));w=mv(w,hot,ss(0,.40f,gl));{F q=ss(.25f,-.05f,bat(x-.06f,y+.14f));return ml(w,v(1-.16f*q,1-.38f*q,1-.48f*q));}}
static V sceneat(F x,F y){F d=bat(x,y);V k=wall(x,y);F w=thr(y),s=srf(x);
 F th=(fabsf(x)<w&&y>s-.01f)?sqrtf(fmaxf(0,1-x*x/(w*w))):0;F nx=w>0?cl(x/w,-1,1):0;V hy=v(0,0,0);if(w>.002f&&fabsf(x)<w&&y>s-.02f){F lo=ss(.0f,.22f,y-s);hy=honey(.35f+.55f*th,x,y);hy=ad(mu(hy,.72f+.22f*th),mu(v(1,.93f,.72f),lo*(.80f*ss(.16f,.0f,fabsf(nx+.42f))+.20f*ss(.12f,.0f,fabsf(nx-.62f)))));}
 F cov=w>.002f&&y>s-.02f?ss(w+.003f,w-.003f,fabsf(x))*(Y0<LV?ss(s-.005f,s+.055f,y):1):0;
 if(d>=.004f){return mv(k,hy,cov);}
 /* inside the glass */F e=ss(-.26f,0,d);F h=.004f,ex=(bat(x+h,y)-bat(x-h,y))/(2*h),ey=(bat(x,y+h)-bat(x,y-h))/(2*h);F X=x-.16f*e*e*ex,Y=y-.16f*e*e*ey;V i=ad(mu(wall(X,Y),1.15f),v(.012f,.008f,.008f));
 {F a=srf(X);F dep=a-Y;if(dep>-.10f){F full=ss(-.004f,.004f,dep);/* front face */V c=honey(.55f+dep*.55f+.9f*e,X,Y);F glow=.80f+.55f*expf(-dep/.30f)+.35f*expf(-(X*X)/.25f)*expf(-fmaxf(dep,0)/1.3f)*ST+.35f*ss(1.2f,2.8f,dep+(BH-LV));c=mu(c,glow*(1-.35f*e));
   /* soft folds of light where the thread sinks in */F q=sinf(X*5.f+2.f*sinf(Y*2.3f-TM*.8f)+TM*.5f)*sinf(Y*3.1f+TM*.7f);c=mu(c,1+.10f*q*expf(-dep*.6f));
   /* the far edge of the surface, seen slightly from above */F bk=.085f*sqrtf(fmaxf(0,1-powf(X/(BW-.02f),2)));F top=ss(a+bk+.004f,a+bk-.004f,Y);V tc=mu(v(1.f,.62f,.13f),.95f+.35f*(X<-.1f?ss(-.8f,-.3f,X)*ss(-.05f,-.3f,X):0));V body=mv(tc,c,full);i=mv(i,body,fmaxf(full,top));}}
 i=mv(i,hy,cov*(y>s-.02f?1:0));
 F nxl=fmaxf(ex*-.60f+ey*.78f,0),lo=fmaxf(ex*.70f-ey*.45f,0);F op=1-ss(.27f,.19f,fabsf(x))*ss(1.62f,1.66f,y);F r1=op*ss(-.034f,-.012f,d)*ss(.004f,-.006f,d),r2=ss(-.15f,-.10f,d)*ss(-.035f,-.10f,d);
 F below=ss(.05f,-.05f,y-LV);i=mu(i,1-.35f*ss(-.12f,-.01f,d)*(1-r1));i=ad(i,mu(v(1.f,.93f,.86f),r1*(.10f+1.0f*nxl*nxl+.30f*lo)));i=ad(i,mu(v(1.f,.55f,.16f),(r1*.8f+r2*.25f)*lo*below));
 /* a long window reflection on the left */{F wx=ss(-.70f,-.66f,x)*ss(-.50f,-.54f,x),wy=ss(1.05f,.95f,y)*ss(-1.0f,-.85f,y);i=ad(i,mu(v(1,.97f,.92f),.13f*wx*wy));wx=ss(.735f,.745f,x)*ss(.775f,.765f,x);i=ad(i,mu(v(1,.9f,.8f),.16f*wx*wy));}
 return mv(mv(k,i,ss(.004f,-.004f,d)),hy,y>1.5f?cov:0);}
#define T 10.f
static void set(F t){/* the thread arrives, fills it slowly, thins out; the full battery rests, then is used up */
 F up=ss(.0f,1.f,1),q=cl((t-.0f)/6.0f,0,1);(void)up;F fill=q-.5f/3.14159f*sinf(3.14159f*2*q)*.55f;F use=ease((t-7.6f)/2.4f);LV=mx(-BH+.42f,BH-.41f,fill);LV=mx(LV,-BH+.42f,use);TM=t;
 F e=t>9.1f?t-10.f:t;/* a new thread comes down just before the loop turns */
 Y0=e<.05f?mx(3.2f,-BH,cl((e+.85f)/.85f,0,1)):-BH-1;F yy=3.2f-7.5f*powf(cl((e+.80f)/1.0f,0,1),1.9f);Y0=yy>LV?yy:-BH-1;Y1=9-0;if(t>5.3f&&t<9.1f)Y1=3.4f-6.f*powf(cl((t-5.3f)/1.1f,0,1),1.8f)*1.0f;if(t>=9.1f||t<=5.3f)Y1=9;
 ST=(t<9.1f?ss(.02f,.5f,t):0)*ss(6.35f,5.7f,t);}
static F S2[W*H*3];
int main(int c,char**g){sheet("charging.raw");unsigned char*o=malloc(W*H*3);int all=atof(g[1])<0,N=all?300:c-1;for(int n=0;n<N;n++){set(all?n/30.f:atof(g[n+1]));
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X=(x+.5f-540)/SC,Y=-(y+.5f-TY)/SC,d=bat(X,Y);int m=fabsf(d)<.14f||fabsf(X)<.25f||(d<0&&fabsf(Y-LV)<.25f)?3:1;V s=v(0,0,0);for(int q=0;q<m*m;q++){V k=sceneat((x+(q%m+.5f)/m-540)/SC,-(y+(q/m+.5f)/m-TY)/SC);s=ad(s,v(fminf(k.x,2),fminf(k.y,2),fminf(k.z,2)));}F*p=B+(y*W+x)*3;p[0]=s.x/(m*m);p[1]=s.y/(m*m);p[2]=s.z/(m*m);}
 {F z=ss(.08f,.36f,LV);out(o,n,mv(v(1.f,.95f,.88f),v(.24f,.07f,.03f),z));}fwrite(o,1,W*H*3,stdout);}}
