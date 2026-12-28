#include "base.h"
// New year: a big split-flap clock turns from 23:59 to 00:00
static F U[9][4],DAY;static int DA[4],DB[4];static unsigned char*DG;
static F dig(int d,F x,F y){F X=(x+.5f)*300,Y=(.75f-y)/1.5f*450;int i=floorf(X),j=floorf(Y);if(i<0||j<0||i>=299||j>=449)return 0;F u=X-i,w=Y-j;unsigned char*z=DG+(d*450+j)*300+i;return mx(mx(z[0],z[1],u),mx(z[300],z[301],u),w)/255;}
static F map(V p,int*m){*m=0;return p.z;}static V shade(V p,V n,V d,int m,F t){return v(0,0,0);}
#define CW .50f
#define CH .86f
/* one card, w=half width; returns colour of a flat card face at local x,y */
static V face(int d,F x,F y,F lit){F g=dig(d,x/.92f,y/.92f);V c=mv(v(.030f,.031f,.036f),v(.93f,.91f,.87f),g*.97f);return mu(c,lit);}
static F rr(F x,F y,F w,F h,F r){F a=fabsf(x)-(w-r),b=fabsf(y)-(h-r);return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
static const F CX4[4]={-1.03f,-.03f+.0f,.0f,0};
static V sc(F X,F Y,int qq){/* 2 x 2: hours above, minutes below */V w=mv(mv(v(.007f,.010f,.036f),v(.022f,.034f,.115f),ss(-3,2.6f,Y)),mv(v(.62f,.060f,.020f),v(.98f,.18f,.050f),ss(-3,2.6f,Y)),ss(-.0f,1.f,DAY*2.2f-.38f*hypotf(X,Y+.6f)));w=mu(w,1.05f*expf(-(X-.4f)*(X-.4f)*.05f-(Y-.6f)*(Y-.6f)*.03f));
 for(int i=0;i<4;i++){F cx=(i%2?.545f:-.545f),cy=i<2?.98f:-.98f;F x=X-cx,y=Y-cy;F sh=rr(x-.09f,y+.13f,CW,CH,.10f);w=mu(w,1-.55f*ss(.22f,-.12f,sh));}
 for(int i=0;i<4;i++){F cx=(i%2?.545f:-.545f),cy=i<2?.98f:-.98f;F x=X-cx,y=Y-cy;F d=rr(x,y,CW,CH,.10f);if(d>.012f)continue;F u=U[qq][i];V c;
  F lt=y>0?mx(1.35f,1.0f,y/CH):mx(.82f,1.05f,-y/CH);int top=y>0;/* behind the moving flap */c=face(u<=0?DA[i]:u>=1?DB[i]:top?DB[i]:DA[i],x,y,lt);
  if(u>0&&u<1){F th=u*3.14159f,cs=cosf(th),sn=sinf(th);/* flap swings toward us; simple perspective */F D=5.5f;F yy=y;/* solve y = Y0*cs/(1 - Y0*sn/D) */F Y0=yy/(cs+yy*sn/D);if((cs>0)==(y>0)&&Y0>0&&Y0<CH){F pz=1-Y0*sn/D;F x0=x*pz;if(rr(x0,Y0,CW,CH,.10f)<0){F l=cs>0?mx(1.35f,1.0f,Y0/CH)*(1+.9f*sn*.35f-.55f*sn):mx(.82f,1.05f,Y0/CH)*(1-.40f*sn)+.75f*powf(sn,6);c=cs>0?face(DA[i],x0,Y0,l):face(DB[i],x0,-Y0,l);d=-1;}}
   else{/* its shadow on what is below */F s=top?0:ss(0,1,sn)*(cs<0?.55f:.35f);c=mu(c,1-s*ss(CH,.0f,-y));}}
  /* the split, pins and the lit edges */F sp=fabsf(y);c=mu(c,1-.92f*ss(.016f,.006f,sp));if(y<0)c=ad(c,mu(v(1,.95f,.9f),.10f*ss(.012f,.0f,fabsf(y+.020f))));F pin=rr(fabsf(x)-CW+.028f,y,.028f,.085f,.012f);c=mv(c,mu(v(.36f,.35f,.34f),.5f+.5f*ss(-.085f,.085f,y)),ss(.004f,-.004f,pin));
  c=ad(c,mu(v(1.f,.92f,.86f),.20f*ss(-.020f,-.003f,d)*ss(.2f,.8f,y)));
  w=mv(w,c,ss(.005f,-.005f,d));}
 return w;}
static F fl(F t,F a){F x=cl((t-a)/.52f,0,1);x=x<1?x*x*(1.9f-.9f*x):1;return x;}
#define T 8.f
static void set(F t,int q,int main){int A[4]={2,3,5,9};int bk=t>4.6f;for(int i=0;i<4;i++){if(main){DA[i]=bk?0:A[i];DB[i]=bk?A[i]:0;}F a=(bk?5.25f:.12f)+(bk?i:(3-i))*(bk?.30f:.42f);U[q][i]=fl(t,a);}if(main)DAY=ss(1.75f,2.9f,t)*ss(7.3f,6.1f,t);}
static void frame(F t,unsigned char*o,int fi){for(int q=0;q<9;q++)set(t+((q*4%9)/9.f-.44f)*.7f/30,q,q==4);
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<9;q++){V k=sc((x+(q%3+.5f)/3-540)/300,-(y+(q/3+.5f)/3-760)/300,q);s=ad(s,v(fminf(k.x,2),fminf(k.y,2),fminf(k.z,2)));}F*p=B+(y*W+x)*3;p[0]=s.x/9;p[1]=s.y/9;p[2]=s.z/9;}
 out(o,fi,v(1,.96f,.92f));}
int main(int c,char**g){FILE*f=fopen("dg.raw","rb");DG=malloc(300*4500);if(fread(DG,1,300*4500,f)<300*4500)return 1;sheet("newyear.raw");unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){for(int i=0;i<T*30-.5f;i++){frame(i/30.f,o,i);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){frame(atof(g[i]),o,i);fwrite(o,1,W*H*3,stdout);}}
