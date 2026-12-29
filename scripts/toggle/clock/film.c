#include "base.h"
// Stop it at your time: twelve hours in five-minute steps, three frames each; one bead is the hour hand
#define FR 432
#define R0 392.f
static unsigned char*NUM,*TI,*TM;static F TT,BA,LX,LY;static int STEP;
static F map(V p,int*m){*m=0;return p.z;}static V shade(V p,V n,V d,int m,F t){return v(0,0,0);}
static V hx(int h){F c[3];for(int k=0;k<3;k++){F q=((h>>(16-8*k))&255)/255.f;c[k]=q<.04045f?q/12.92f:powf((q+.055f)/1.055f,2.4f);}return v(c[0],c[1],c[2]);}
static F px(unsigned char*T,int w,int h,int x,int y){return x<0||y<0||x>=w||y>=h?0:T[y*w+x]/255.f;}
static F wrap(F a){while(a>3.14159265f)a-=6.2831853f;while(a<-3.14159265f)a+=6.2831853f;return a;}
static V GR,GR2,DI,DB,INK,AC,ACD;
/* ring edge: s=+1 the surface faces outward here; returns light on it */
static F lit(F ux,F uy,F s){return s*(ux*LX+uy*LY);}
static V sc(F X0,F Y0){F X=540+(X0-540)/.945f,Y=960+(Y0-982)/.945f;F x=X-540,y=Y-960,r=sqrtf(x*x+y*y)+1e-6f,ux=x/r,uy=y/r;F a=atan2f(x,-y);
 /* wall */
 F gl=expf(-((X-540-LX*620)*(X-540-LX*620)+(Y-760-LY*760)*(Y-760-LY*760))/(1500.f*1500.f));V c=mu(mv(GR2,GR,gl),.80f+.26f*gl);
 /* its shadow turns with the light through the twelve hours */
 F sx=x+LX*62,sy=y+LY*62,s1=sqrtf(sx*sx+sy*sy)-R0;c=mu(c,1-.40f*ss(95,-70,s1));sx=x+LX*12;sy=y+LY*12;s1=sqrtf(sx*sx+sy*sy)-R0;c=mu(c,1-.34f*ss(20,-14,s1));
 if(r<R0+1){F f=.5f+.5f*(x*LX+y*LY)/R0;V d=mu(mv(DB,DI,.25f+.75f*f),.95f+.09f*f);
  F e=R0-r;/* rounded rim */F bv=ss(26,2,e);F li=lit(ux,uy,1);d=mu(d,1+bv*(.20f*fmaxf(li,0)-.34f*fmaxf(-li,0)));d=ad(d,mu(v(1,.99f,.97f),.30f*ss(7,3,e)*ss(0,2,e)*powf(fmaxf(li,0),2)));
  /* pressed-in track at 272, half width 22 */
  F w=fabsf(r-272.f)-23.f;F side=r>272?1:-1;/* wall inside groove: outer wall faces inward */
  if(w<14&&w>0){F l2=lit(ux,uy,side);d=ad(d,mu(v(1,.99f,.97f),.16f*ss(9,1,w)*powf(fmaxf(-l2,0),1.5f)));d=mu(d,1-.10f*ss(14,0,w)*fmaxf(l2,0));}
  if(w<1){V g=mu(d,.83f);F q=23.f-fabsf(r-272.f);/* shadow cast into it by the lit side */F l3=lit(ux,uy,1);F dep=l3>0?(295.f-r):(r-249.f);g=mu(g,1-.42f*fabsf(l3)*ss(20,0,dep)-.10f*ss(8,0,q));F dl=l3>0?(r-249.f):(295.f-r);g=ad(g,mu(v(1,.98f,.95f),.12f*fabsf(l3)*ss(9,1,dl)));
   /* the trail of the last hour and a quarter */
   F da=wrap(BA-a);if(da>-.05f&&da<.95f){F k=1-cl(da/.95f,0,1);k=k*k*(3-2*k);F rr2=fabsf(r-272.f)-9.5f;F m=ss(.8f,-.8f,rr2);V t=mv(AC,ACD,.35f*ss(-9,9,(r-272.f)*(-l3)));g=mv(g,t,m*k*.96f);g=ad(g,mu(AC,.10f*k*ss(13,0,rr2)*(1-m)));}
   d=mv(d,g,ss(.8f,-.8f,w));}
  /* 144 fine marks, hours longer */
  F st=a/6.2831853f*144;F n=roundf(st);int in=((int)n%144+144)%144;int hr=in%12==0;F off=fabsf(st-n)*6.2831853f*r/144;F r1=hr?204.f:216.f,r2=232.f;F hw=hr?1.9f:.95f;F m=ss(.6f,-.6f,off-hw)*ss(.8f,-.8f,fabsf(r-(r1+r2)/2)-(r2-r1)/2);
  F near=expf(-powf(wrap(in*6.2831853f/144-STEP*6.2831853f/144)/.045f,2));d=mv(d,mv(mu(INK,1),AC,near),m*(hr?.92f:mx(.42f,1,near)));
  /* hour numbers; the one being passed takes the colour */
  int iX=floorf(X),iY=floorf(Y);F N=NUM[iY*W+iX]/255.f;if(N>0){F ha=roundf(a/.52359878f)*.52359878f;F k=fabsf(wrap(ha-(STEP/12)*.52359878f))<.2f;d=mv(d,mv(INK,AC,k),N*.94f);}
  /* the dished centre, empty on purpose: pause signs appear there */
  if(r<184){F q=184-r;F l4=lit(ux,uy,1);V h=mu(d,.985f-.055f*l4*r/184);h=mu(h,1-.22f*fmaxf(l4,0)*ss(16,0,q));h=ad(h,mu(v(1,.99f,.97f),.15f*fmaxf(-l4,0)*ss(10,1,q)));d=mv(d,h,ss(-.8f,.8f,q));}
  /* bead */
  F bx=540+272*sinf(BA),by=960-272*cosf(BA);F ex=X-bx,ey=Y-by;F bs=hypotf(ex+LX*13,ey+LY*13)-24;d=mu(d,1-.46f*ss(12,-13,bs));
  F br=hypotf(ex,ey);if(br<28){F z=sqrtf(fmaxf(0,1-br*br/(27.f*27.f)));F nx=ex/27,ny=ey/27;F df=fmaxf(0,.62f*(nx*LX+ny*LY)+.78f*z);V b=mu(AC,.36f+.80f*df);F hx_=nx-LX*.42f,hy=ny-LY*.42f;b=ad(b,mu(v(1,.97f,.93f),.75f*expf(-(hx_*hx_+hy*hy)*26)));b=ad(b,mu(DI,.16f*powf(1-z,3)));d=mv(d,b,ss(27.6f,26.4f,br));}
  c=mv(c,d,ss(.8f,-.8f,r-R0));}
 return c;}
static void frame(int fi,unsigned char*o){fi=(fi%FR+FR)%FR;STEP=fi/3;TT=fi/30.f;BA=6.2831853f*(fi+.5f)/FR;F la=-.72f+6.2831853f*fi/FR;LX=sinf(la);LY=-cosf(la);
 F w=.5f+.5f*cosf(6.2831853f*fi/FR-.4f);GR=mv(hx(0xe9dfd6),hx(0xe6e5eb),w);GR2=mv(hx(0xcdbdb2),hx(0xc8c7d3),w);
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<9;q++){V k=sc(x+(q%3+.5f)/3,y+(q/3+.5f)/3);s=ad(s,k);}s=mu(s,1/9.f);
  s=mv(s,INK,TI[y*W+x]/255.f);if(y>=312&&y<572)s=mv(s,INK,px(TM+STEP*760*260,760,260,x-160,y-312));F*p=B+(y*W+x)*3;p[0]=s.x;p[1]=s.y;p[2]=s.z;}
 out(o,fi,v(0,0,0));}
static unsigned char*rd(const char*f,int n){FILE*h=fopen(f,"rb");unsigned char*b=malloc(n);if(!h||fread(b,1,n,h)<n)exit(1);fclose(h);return b;}
int main(int c,char**g){NUM=rd("num.raw",W*H);TI=rd("title.raw",W*H);TM=rd("time.raw",760*260*144);DI=hx(0xf6f1ea);DB=hx(0xdfd8d0);INK=hx(0x2b2b35);AC=hx(0xef5a35);ACD=hx(0xc8401f);unsigned char*o=malloc(W*H*3);
 if(atof(g[1])<0){for(int i=0;i<FR;i++){frame(i,o);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){frame((int)lroundf(atof(g[i])*30),o);fwrite(o,1,W*H*3,stdout);}}
