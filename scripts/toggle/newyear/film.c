#include "base.h"
// New year, quiet finish: four cards in one satin body; at midnight light comes up from behind them
static F U[9][4],DAY;static int DA[4],DB[4],PAL;static unsigned char*DG;static F TT,BR0;
static F dig(int d,F x,F y){F X=(x+.5f)*300,Y=(.75f-y)/1.5f*450;int i=floorf(X),j=floorf(Y);if(i<0||j<0||i>=299||j>=449)return 0;F u=X-i,w=Y-j;unsigned char*z=DG+(d*450+j)*300+i;return mx(mx(z[0],z[1],u),mx(z[300],z[301],u),w)/255;}
static F map(V p,int*m){*m=0;return p.z;}static V shade(V p,V n,V d,int m,F t){return v(0,0,0);}
#define CW .50f
#define CH .84f
#define CR_ .13f
static V hx(int h){F c[3];for(int k=0;k<3;k++){F q=((h>>(16-8*k))&255)/255.f;c[k]=q<.04045f?q/12.92f:powf((q+.055f)/1.055f,2.4f);}return v(c[0],c[1],c[2]);}
typedef struct{V ground,body,bodyb,well,card,cardb,ink,rim,glow,hot;F rimA,edge,sh,halo;}P;static P A,Z,Q;
static F rr(F x,F y,F w,F h,F r){F a=fabsf(x)-(w-r),b=fabsf(y)-(h-r);return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
/* direction of the outline at x,y, for light on a rounded edge: 1 = faces the light (up, a little left) */
static F fac(F x,F y,F w,F h,F r){F e=.004f;F gx=rr(x+e,y,w,h,r)-rr(x-e,y,w,h,r),gy=rr(x,y+e,w,h,r)-rr(x,y-e,w,h,r);F l=sqrtf(gx*gx+gy*gy)+1e-9f;return(-.42f*gx+.91f*gy)/l;}
static V lerpv(V a,V b,F t){return mv(a,b,t);}
static V face(int d,F x,F y,F lit,int up){V c=lerpv(Q.cardb,Q.card,up?ss(-.1f,CH,y)*.75f+.25f:ss(-CH,0,y)*.55f);
 /* satin sheen, very wide, drifts slowly */F q=(x*.55f+y*.83f)-.25f-.35f*sinf(6.2832f*TT/8.f);c=mu(c,1+.22f*expf(-q*q*5));
 F g=dig(d,x/.90f,y/.90f);F g2=dig(d,(x+.006f)/.90f,(y-.012f)/.90f);c=mu(c,1-.35f*cl(g2-g,0,1));c=mv(c,mu(Q.ink,.90f+.14f*y/CH),g);return mu(c,lit);}
static V sc(F X,F Y,int qq){
 F r2=(X+.7f)*(X+.7f)*.55f+(Y-2.3f)*(Y-2.3f)*.16f;V w=mu(Q.ground,.55f+.95f*expf(-r2*.50f));
 const F BW=1.36f,BH=2.14f,BR=.36f;F b=rr(X,Y,BW,BH,BR);
 w=mu(w,1-Q.sh*.62f*ss(.75f,-.25f,rr(X-.10f,Y+.30f,BW,BH,BR)));w=mu(w,1-Q.sh*.55f*ss(.10f,-.06f,rr(X-.01f,Y+.05f,BW,BH,BR)));
 w=ad(w,mu(ml(Q.glow,PAL?v(1,1,1):v(1.f,1.1f,2.2f)),Q.halo*expf(-fmaxf(b,0)*1.15f)*(.55f+.45f*ss(-2.6f,2.2f,Y))));
 if(b<.006f){V c=lerpv(Q.bodyb,Q.body,ss(-BH*1.05f,BH,Y+.25f*-X));F f=fac(X,Y,BW,BH,BR);
  F bev=ss(-.060f,-.004f,b);c=mu(c,1+bev*(.55f*fmaxf(f,0)-.38f*fmaxf(-f,0)));c=ad(c,mu(Q.rim,Q.rimA*ss(-.013f,-.006f,b)*ss(.0f,-.004f,b)*(.10f+.90f*powf(fmaxf(f,0),1.6f))));
  F gl=0;
  for(int i=0;i<4;i++){F cx=(i%2?.565f:-.565f),cy=i<2?.965f:-.965f;F x=X-cx,y=Y-cy;const F G=.024f;F we=rr(x,y,CW+G,CH+G,CR_+G);
   {F e=fmaxf(we,0);gl+=(.40f*expf(-e*5.0f)+.95f*expf(-e*15.f))*(.80f+.20f*cl(-y/CH,-1,1));}
   /* pressed-in groove: dark lip above, light lip below */F fw=fac(x,y,CW+G,CH+G,CR_+G);if(we>0){F lp=ss(.030f,.0f,we);c=mu(c,1-lp*.42f*fmaxf(fw,0));c=ad(c,mu(Q.rim,Q.rimA*.34f*ss(.016f,.006f,we)*ss(.0f,.004f,we)*powf(fmaxf(-fw,0),2)));}}
  c=ad(c,mu(Q.glow,gl*Q.edge*.40f*BR0));
  for(int i=0;i<4;i++){F cx=(i%2?.565f:-.565f),cy=i<2?.965f:-.965f;F x=X-cx,y=Y-cy;const F G=.024f;F we=rr(x,y,CW+G,CH+G,CR_+G);if(we>.003f)continue;
   F d=rr(x,y,CW,CH,CR_);V k=Q.well;k=ad(k,mu(Q.hot,Q.edge*(.17f+.36f*ss(.0f,.022f,d))*BR0));c=mv(c,k,ss(.003f,-.003f,we));
   if(d>.004f)continue;
   F u=U[qq][i];int top=y>0;V z;F lt=top?1.06f:.94f;z=face(u<=0?DA[i]:u>=1?DB[i]:top?DB[i]:DA[i],x,y,lt,top);F dd=d,yf=y;int mv_=0;F sn=0;
   if(u>0&&u<1){F th=u*3.14159f,cs=cosf(th);sn=sinf(th);F D=5.5f,Y0=y/(cs+y*sn/D);
    if((cs>0)==(y>0)&&Y0>0&&Y0<CH){F pz=1-Y0*sn/D,x0=x*pz;F q=rr(x0,Y0,CW,CH,CR_);if(q<0){F l=cs>0?1.06f*(1-.50f*sn):.94f*(1-.25f*sn)+.55f*powf(sn,5);z=cs>0?face(DA[i],x0,Y0,l,1):face(DB[i],x0,-Y0,l,0);dd=q;yf=cs>0?Y0:-Y0;mv_=1;}}
    if(!mv_){F s=top?.25f*sn:ss(0,1,sn)*(cs<0?.62f:.38f);z=mu(z,1-s*ss(CH,.0f,-y));}}
   F f=fac(x,yf,CW,CH,CR_);F bv=ss(-.040f,-.002f,dd);z=mu(z,1+bv*(.60f*fmaxf(f,0)-.40f*fmaxf(-f,0)));
   z=ad(z,mu(Q.rim,Q.rimA*1.15f*ss(-.012f,-.006f,dd)*ss(.001f,-.003f,dd)*(.06f+.94f*powf(fmaxf(f,0),1.5f))));
   z=ad(z,mu(Q.glow,Q.edge*.05f*expf(dd*30.f)));
   /* the split: a fine dark line, a light lower lip, two small round pins */F sp=fabsf(y);z=mu(z,1-.86f*ss(.0105f,.0045f,sp));if(y<0)z=ad(z,mu(Q.rim,Q.rimA*.55f*ss(.010f,.0f,fabsf(y+.017f))));
   F pn=rr(fabsf(x)-CW+.030f,y,.017f,.052f,.017f);V pc=mu(Q.rim,.10f+.42f*ss(-.05f,.05f,y)*ss(.02f,-.012f,fabsf(fabsf(x)-CW+.034f)));z=mu(z,1-.5f*ss(.014f,.0f,pn));z=mv(z,pc,ss(.003f,-.003f,pn));
   c=mv(c,z,ss(.004f,-.004f,d));}
  w=mv(w,c,ss(.005f,-.005f,b));}
 return w;}
static F fl(F t,F a){F x=cl((t-a)/.52f,0,1);x=x<1?x*x*(1.9f-.9f*x):1;return x;}
#define T 8.f
static P mixp(P a,P b,F t){P r;F*x=(F*)&a,*y=(F*)&b,*z=(F*)&r;for(unsigned i=0;i<sizeof(P)/sizeof(F);i++)z[i]=mx(x[i],y[i],t);return r;}
static void pal(void){
 if(PAL==0){/* graphite: everything quiet, one champagne light */
  A=(P){hx(0x20222b),hx(0x363844),hx(0x252731),hx(0x0c0d11),hx(0x3b3e4a),hx(0x292b35),hx(0xe9e6e0),hx(0xd4d9ea),v(0,0,0),v(0,0,0),.70f,0,.75f,0};
  Z=(P){hx(0x21222a),hx(0x3a3b44),hx(0x2a2b33),hx(0x15120c),hx(0x444651),hx(0x2e303a),hx(0xfff6e8),hx(0xe6dccf),hx(0xffc163),mu(hx(0xffe9bd),1.35f),.60f,1,.70f,.004f};}
 else{/* porcelain: blue hour to first light, ivory cards, dark ink */
  A=(P){hx(0x59627a),hx(0x8d96ab),hx(0x727b92),hx(0x343b4f),hx(0xb4bbca),hx(0x9aa2b5),hx(0x20263a),hx(0xf2f5fc),v(0,0,0),v(0,0,0),.42f,0,.62f,0};
  Z=(P){hx(0xa58587),hx(0xf0e8df),hx(0xdccfc6),hx(0x8d6052),hx(0xfaf6ef),hx(0xe9e1d7),hx(0x2b2a35),hx(0xffffff),hx(0xf09a6c),mu(hx(0xffb480),1.1f),.30f,1,.55f,.050f};}}
static void set(F t,int q,int main){t=fmodf(t+8.f,8.f);if(t>7.5f)t-=8.f;int a[4]={2,3,5,9};int bk=t>4.6f;for(int i=0;i<4;i++){if(main){DA[i]=bk?0:a[i];DB[i]=bk?a[i]:0;}F s=(bk?5.15f:-.17f)+(bk?i:(3-i))*(bk?.32f:.44f);U[q][i]=fl(t,s);}if(main){TT=t;BR0=.90f+.10f*sinf(6.2832f*(t-2.6f)/4.f);DAY=ss(1.45f,3.0f,t)*ss(7.1f,5.8f,t);Q=mixp(A,Z,DAY);}}
static void frame(F t,unsigned char*o,int fi){for(int q=0;q<9;q++)set(t+((q*4%9)/9.f-.44f)*.7f/30,q,q==4);
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<9;q++){V k=sc((x+(q%3+.5f)/3-540)/272,-(y+(q/3+.5f)/3-806)/272,q);s=ad(s,v(fminf(k.x,2),fminf(k.y,2),fminf(k.z,2)));}F*p=B+(y*W+x)*3;p[0]=s.x/9;p[1]=s.y/9;p[2]=s.z/9;}
 V i0=PAL?v(.95f,.96f,.99f):v(.80f,.81f,.86f),i1=PAL?v(1,.98f,.95f):v(.98f,.94f,.88f);out(o,fi,mv(i0,i1,DAY));}
int main(int c,char**g){PAL=0;pal();FILE*f=fopen("dg.raw","rb");DG=malloc(300*4500);if(fread(DG,1,300*4500,f)<300*4500)return 1;sheet("newyear.raw");unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){for(int i=0;i<T*30-.5f;i++){frame(i/30.f,o,i);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){frame(atof(g[i]),o,i);fwrite(o,1,W*H*3,stdout);}}
