// Shuffle: a pill button with rings of balls round it. Press it and every ring glides round by its own amount, so the colours mix; press again and they sort.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define W 1080
#define H 1920
typedef float F;typedef struct{F x,y,z;}V;
static V v(F a,F b,F c){V r={a,b,c};return r;}static V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static V mu(V a,F s){return v(a.x*s,a.y*s,a.z*s);}static V ml(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}static F dt(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static V nr(V a){return mu(a,1/sqrtf(dt(a,a)));}static V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static F cl(F a,F l,F h){return a<l?l:a>h?h:a;}static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}static F mx(F a,F b,F t){return a+(b-a)*t;}static V mv(V a,V b,F t){return v(mx(a.x,b.x,t),mx(a.y,b.y,t),mx(a.z,b.z,t));}
static F hs(int a,int b){unsigned h=a*374761393u+b*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffffff)/16777216.f;}
static F halt(int i,int b){F f=1,q=0;while(i){f/=b;q+=f*(i%b);i/=b;}return q;}
#define T 7.6f
#define TA (-.30f)      /* pressed: to mixed */
#define TB 3.50f        /* pressed again: back to sorted */
#define PX 88.f         /* pixels per unit at the middle */
#define R .60f
#define GP 1.30f        /* from ring to ring */
#define G0 .88f         /* from the button to the first ring */
#define BY 1.9f         /* the button's height on the board */
#define SL 2.55f
#define SR 1.68f
// ---- the balls: a ring and a place along it
#define MB 700
#define NR 13
static int NB,RG[MB],CN[NR];static F S0[MB],PL[NR];static V COL[MB];
static F stad(F x,F y){x=fabsf(x)-SL;x=fmaxf(x,0);return sqrtf(x*x+y*y)-SR;}
static V ramp(F u){static const V k[6]={{.055f,.045f,.42f},{.36f,.035f,.50f},{.86f,.045f,.24f},{1.f,.15f,.045f},{1.f,.42f,.03f},{1.f,.80f,.42f}};u=cl(u,0,1)*4.999f;int i=u;F w=u-i;return mv(k[i],k[i+1],w);}
static V along(int k,F s){/* the point s along ring k, a pill shape itself */F e=SR+G0+k*GP,a=3.14159265f*e,P=4*SL+2*a;s=fmodf(s,P);if(s<0)s+=P;if(s<2*SL)return v(-SL+s,BY+e,R);s-=2*SL;if(s<a){F u=s/e;return v(SL+e*sinf(u),BY+e*cosf(u),R);}s-=a;if(s<2*SL)return v(SL-s,BY-e,R);s-=2*SL;F u=s/e;return v(-SL-e*sinf(u),BY-e*cosf(u),R);}
static F shift(int k){static const F w[NR]={5.f,8.5f,7.5f,11.5f,9.5f,13.5f,11.f,15.f,12.5f,16.f,13.5f,16.5f,14.f};F d=PL[k]/CN[k];return roundf(w[k]/d)*d*(k&1?-1:1);}
static void setup(void){for(int k=0;k<NR;k++){F e=SR+G0+k*GP,P=4*SL+2*3.14159265f*e;PL[k]=P;CN[k]=(int)(P/(2*R+.09f));for(int i=0;i<CN[k];i++){F q=(i+.5f*(k&1))*P/CN[k];V p=along(k,q);if(NB>=MB)break;RG[NB]=k;S0[NB]=q;F u=(13.5f-p.y)/27.f+(hs(i+40,k+77)-.5f)*.02f;COL[NB++]=mu(ramp(u),.95f+.10f*hs(i+11,k+5));}}}
static F glide(F u){/* sets off at once, arrives slowly, a hair past its place and back */u=cl(u/2.60f,0,1);F q=u*u*(6-8*u+3*u*u);return q+.012f*sinf(3.14159265f*ss(.72f,1,u));}
static V place(int i,F t){int k=RG[i];t=fmodf(t-TA+T*4,T)+TA;F d=.055f*k;F m=t<TB?glide(t-TA-d):1-glide(t-TB-d);return along(k,S0[i]+shift(k)*m);}
// ---- a grid of what is where, one for each moment inside the open shutter
#define GX 24
#define GY 46
#define SH 9
typedef struct{V p[MB];short n[GY][GX],l[GY][GX][10];F zt;F dz,on;}Scene;static Scene SC[SH];
static void build(Scene*s,F t){memset(s->n,0,sizeof s->n);s->zt=0;for(int i=0;i<NB;i++){V p=s->p[i]=place(i,t);s->zt=fmaxf(s->zt,p.z+R);for(int j=floorf(p.y-R)+GY/2;j<=(int)floorf(p.y+R)+GY/2;j++)for(int k=floorf(p.x-R)+GX/2;k<=(int)floorf(p.x+R)+GX/2;k++)if(j>=0&&j<GY&&k>=0&&k<GX&&s->n[j][k]<10)s->l[j][k][s->n[j][k]++]=i;}
 F q=fmodf(t-TA+T*4,T)+TA;s->dz=0;for(int k=0;k<3;k++){F u=q-(k==0?TA:k==1?TB:TA+T);s->dz+=ss(-.13f,-.01f,u)*(1-ss(.05f,.34f,u));}s->on=ss(TA-.04f,TA+.05f,q)*(1-ss(TB-.04f,TB+.05f,q))+ss(TA+T-.04f,TA+T+.05f,q);}
static int balls(const Scene*s,V o,V d,F mt,F*tt,int*id,int any){F t0=0,t1=mt;F zt=s->zt+.01f;if(fabsf(d.z)>1e-6f){F a=(zt-o.z)/d.z,b=(0-o.z)/d.z;t0=fmaxf(t0,fminf(a,b));t1=fminf(t1,fmaxf(a,b));}else if(o.z>zt)return 0;if(t1<=t0)return 0;
 F x=o.x+d.x*t0+GX/2,y=o.y+d.y*t0+GY/2;int i=floorf(x),j=floorf(y),si=d.x>0?1:-1,sj=d.y>0?1:-1;F ix=fabsf(d.x)>1e-7f?1/fabsf(d.x):1e9f,iy=fabsf(d.y)>1e-7f?1/fabsf(d.y):1e9f;F nx=(d.x>0?i+1-x:x-i)*ix+t0,ny=(d.y>0?j+1-y:y-j)*iy+t0;F best=mt;int h=0;
 for(int g=0;g<90;g++){if(i>=0&&i<GX&&j>=0&&j<GY)for(int k=0;k<s->n[j][i];k++){int b=s->l[j][i][k];V q=ad(o,mu(s->p[b],-1));F B=dt(q,d),C=dt(q,q)-R*R,D_=B*B-C;if(D_<=0)continue;F t=-B-sqrtf(D_);if(t>1e-3f&&t<best){best=t;*id=b;h=1;if(any)return 1;}}
  F nt=fminf(nx,ny);if(nt>t1||(h&&best<nt))break;if(nx<ny){i+=si;nx+=ix;}else{j+=sj;ny+=iy;}}*tt=best;return h;}
// ---- the button: a soft thick pill
#define PH .62f
static F rnd(F a,F z,F h,F r){F b=fabsf(z)-h+r;a+=r;return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
static F pill(const Scene*s,V p){F x=p.x,y=p.y-BY,z=p.z-.72f+.48f*s->dz;F a=stad(x,y);F d=rnd(a,z,PH,.40f);/* a shallow dish on top */F dd=ss(-1.5f,-.35f,a);return d+.05f*(1-dd)*(z>0);}
static int pillhit(const Scene*s,V o,V d,F mt,F*tt,int n){F t=0;if(o.z>1.5f){if(d.z>=0)return 0;t=(1.5f-o.z)/d.z;}for(int i=0;i<n;i++){V p=ad(o,mu(d,t));if((d.z<0&&p.z<0)||(d.z>=0&&p.z>1.5f)||t>mt)return 0;F e=pill(s,p);if(e<.002f){*tt=t;return 1;}t+=e*.92f;}return 0;}
static unsigned char*TX;static F txt(F x,F y){F X=x*195+800,Y=250-y*195;if(X<0||Y<0||X>=1599||Y>=499)return 0;int i=X,j=Y;F u=X-i,w=Y-j;unsigned char*m=TX+j*1600+i;return mx(mx(m[0],m[1],u),mx(m[1600],m[1601],u),w)/255.f;}
// ---- light
static V LD;static F box(V d,V c,F a,F b,F s){F k=dt(d,c);if(k<=0)return 0;V u=nr(cr(c,v(0,0,1.0001f))),w=cr(c,u);F x=dt(d,u)/k,y=dt(d,w)/k;return ss(a+s,a-s,fabsf(x))*ss(b+s,b-s,fabsf(y));}
static V env(V d){V c=mv(v(.50f,.40f,.52f),v(.95f,.90f,1.f),ss(-.1f,1,d.z));c=ad(c,mu(v(1.f,.96f,.90f),7.f*box(d,LD,.36f,.52f,.05f)));c=ad(c,mu(v(.80f,.86f,1.f),1.6f*box(d,nr(v(.86f,.15f,.42f)),.10f,.6f,.05f)));return c;}
static int NSUB=9;
static F lit(const Scene*s,V p,V n,int kk,F r1,int cnt){F a=0;for(int i=0;i<cnt;i++){int m=i*NSUB+kk+1;F an=6.2831853f*(halt(m,2)+r1),r=.17f*sqrtf(halt(m,3));V L=nr(ad(LD,v(r*cosf(an),r*sinf(an),0)));F l=dt(n,L);if(l<=0)continue;F t;int id;if(balls(s,p,L,40,&t,&id,1)||pillhit(s,p,L,40,&t,40))continue;a+=l;}return a/cnt;}
static F occ(const Scene*s,V p,V n,int me){/* how much of the sky the balls near it take away */F a=1;int i0=floorf(p.x)+GX/2,j0=floorf(p.y)+GY/2;int seen[64],ns=0;for(int j=j0-1;j<=j0+1;j++)for(int i=i0-1;i<=i0+1;i++)if(i>=0&&i<GX&&j>=0&&j<GY)for(int k=0;k<s->n[j][i];k++){int b=s->l[j][i][k];if(b==me)continue;int q=0;for(int z=0;z<ns;z++)if(seen[z]==b)q=1;if(q||ns>=64)continue;seen[ns++]=b;V d=ad(s->p[b],mu(p,-1));F l2=dt(d,d),l=sqrtf(l2);F c=dt(n,d)/l;a*=1-cl((c+.25f)/1.25f,0,1)*cl(R*R/l2,0,1)*.85f;}return a;}
static V look(const Scene*s,V o,V d,int kk,F r1,int depth){F tb,tp,tf=d.z<-1e-5f?-o.z/d.z:1e9f;int id=-1;int hb=balls(s,o,d,tf,&tb,&id,0);int hp=pillhit(s,o,d,hb?tb:tf,&tp,80);if(hp&&(!hb||tp<tb)){V p=ad(o,mu(d,tp));F e=.004f;V n=nr(v(pill(s,ad(p,v(e,0,0)))-pill(s,ad(p,v(-e,0,0))),pill(s,ad(p,v(0,e,0)))-pill(s,ad(p,v(0,-e,0))),pill(s,ad(p,v(0,0,e)))-pill(s,ad(p,v(0,0,-e)))));
  V al=mv(v(.74f,.69f,.70f),v(.026f,.018f,.115f),s->on);F w=n.z>.75f?txt(p.x,p.y-BY):0;al=mv(al,mv(v(.020f,.014f,.10f),v(1.f,.95f,.90f),s->on),w);F ao=.45f+.55f*ss(.0f,1.f,p.z);F l=lit(s,ad(p,mu(n,.01f)),n,kk,r1,depth?1:8);V c=ml(al,ad(mu(v(1.f,.95f,.88f),1.9f*l),mu(v(.50f,.45f,.56f),ao*(.6f+.4f*n.z))));V r=ad(d,mu(n,-2*dt(d,n)));F f=.04f+.96f*powf(1-fmaxf(-dt(n,d),0),5);if(!depth){V e2=mv(v(.40f,.33f,.46f),v(.75f,.70f,.86f),ss(-.1f,1,r.z));e2=ad(e2,mu(v(1.f,.96f,.90f),3.2f*box(r,LD,.34f,.50f,.30f)*(1-ss(.90f,.985f,n.z))));c=ad(mu(c,1-f),mu(e2,f*(.3f+.7f*ao)));}return c;}
 if(hb){V p=ad(o,mu(d,tb)),n=mu(ad(p,mu(s->p[id],-1)),1/R);V al=COL[id];F l=lit(s,ad(p,mu(n,.006f)),n,kk,r1,depth?1:8);F ao=occ(s,p,n,id);F fl=.5f+.5f*n.z;ao*=mx(1,.35f+.65f*fl,cl(1.4f-p.z,0,1));
  V c=ml(al,ad(mu(v(1.f,.95f,.88f),2.5f*l),mu(v(.60f,.52f,.66f),ao*(.55f+.45f*n.z))));/* light that has been inside the colour */c=ad(c,mu(ml(al,al),.30f*ao));V r=ad(d,mu(n,-2*dt(d,n)));F f=.042f+.958f*powf(1-fmaxf(-dt(n,d),0),5);if(!depth){V q=look(s,ad(p,mu(n,.006f)),r,kk,r1,1);c=ad(mu(c,1-f),mu(q,f));}else c=ad(mu(c,1-f),mu(env(r),f*ao));return c;}
 if(tf<1e8f){V p=ad(o,mu(d,tf));V n=v(0,0,1);/* one shallow groove under each ring */F gx=p.x-(p.x>SL?SL:p.x<-SL?-SL:p.x),gy=p.y-BY,gl=sqrtf(gx*gx+gy*gy)+1e-5f,ge=gl-SR-G0,gk=roundf(ge/GP),q=ge-gk*GP;if(gk>=0&&fabsf(q)<.36f){F w=q/.36f,k=-w*(1-w*w)*.55f;n=nr(v(gx/gl*k,gy/gl*k,1));}
  V al=v(.80f,.70f,.76f);F l=lit(s,ad(p,mu(n,.006f)),n,kk,r1,depth?1:8);F ao=occ(s,p,n,-1);F a=stad(p.x,p.y-BY);ao*=.35f+.65f*ss(-.1f,1.1f,a);return ml(al,ad(mu(v(1.f,.95f,.88f),1.55f*l),mu(v(.60f,.52f,.66f),ao*.75f)));}
 return env(d);}
static F B[W*H*3],G1[270*480*3],G2[270*480*3];
static F tm(F x){x=x<0?0:x;x=x<.62f?x:.62f+.38f*(1-expf(-(x-.62f)/.38f));return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
static void render(F t,unsigned char*o,int fi,int sp){NSUB=sp*sp;LD=nr(v(-.30f,.38f,.88f));for(int i=0;i<NSUB;i++)build(&SC[i],t+(i+.5f)/NSUB*.80f/30);
 V CO=v(1.6f,-14.5f,27.f),at=v(0,-.6f,0),CF=nr(ad(at,mu(CO,-1))),CR=nr(cr(CF,v(0,1,0))),CU=cr(CR,CF);F FO=PX*sqrtf(dt(CO,CO));
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);F r1=hs(x,y)*.03f;for(int q=0;q<NSUB;q++){F X=x+(q%sp+.5f)/sp,Y=y+(q/sp+.5f)/sp;V c=look(&SC[(q*4)%NSUB],CO,nr(ad(CF,ad(mu(CR,(X-540)/FO),mu(CU,-(Y-960)/FO)))),q,r1,0);c.x=fminf(c.x,2.6f);c.y=fminf(c.y,2.6f);c.z=fminf(c.z,2.6f);s=ad(s,c);}F*p=B+(y*W+x)*3;p[0]=s.x/NSUB;p[1]=s.y/NSUB;p[2]=s.z/NSUB;}
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F s=0;for(int b=0;b<4;b++)for(int a=0;a<4;a++)s+=fmaxf(B[((j*4+b)*W+i*4+a)*3+k]-1.05f,0);G1[(j*270+i)*3+k]=fminf(s/16,1.5f);}
 for(int ps=0;ps<2;ps++){F*s=ps?G2:G1,*d=ps?G1:G2;
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F q=0,w=0;for(int r=-12;r<=12;r++){int a=ps?i:i+r,b=ps?j+r:j;if(a<0||b<0||a>=270||b>=480)continue;F g=expf(-r*r/36.f);q+=g*s[(b*270+a)*3+k];w+=g;}d[(j*270+i)*3+k]=q/w;}}
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X=cl((x+.5f)/4-.5f,0,268.9f),Y=cl((y+.5f)/4-.5f,0,478.9f);int i=X,j=Y;F u=X-i,w=Y-j;F vg=1-.18f*((x-540.f)*(x-540.f)/1.1e6f+(y-860.f)*(y-860.f)/2.4e6f);for(int k=0;k<3;k++){F*g=G1+(j*270+i)*3+k;F b=mx(mx(g[0],g[3],u),mx(g[810],g[813],u),w);F z=tm(B[(y*W+x)*3+k]*vg+b*.5f);z+=(hs(x+k*7+fi*13,y)-.5f)/140;o[(y*W+x)*3+k]=cl(z*255+.5f,0,255);}}
}
int main(int c,char**g){setup();FILE*f=fopen("tx.raw","rb");TX=malloc(1600*500);if(!f||fread(TX,1,1600*500,f)<1)return 1;unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){int n=(int)(T*30+.5f);for(int i=0;i<n;i++){render(i/30.f,o,i,3);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){render(atof(g[i]),o,i,3);fwrite(o,1,W*H*3,stdout);}}
