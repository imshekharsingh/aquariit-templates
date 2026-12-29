// Tuning: a radio scale in the middle of one smooth surface. Off the station three sets of ripples cross; on the station they are one.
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

#define T 7.0f
#define PX 88.f
#define ST 97.3f
#define BY -.35f
#define SL 3.0f
#define SR 1.55f
static F FR,OFF,LK,TM;
static void clockat(F t){t=fmodf(t+1.80f+T,T);TM=t;/* the film opens as the station is found */F a=t>T-1.f?t-T:t;/* turned in from the right, held, turned away again */F d=a<2.2f?1-ss(-1.f,2.2f,a):ss(3.9f,T-1.f,a);FR=ST+3.4f*d;OFF=d;LK=1-ss(.0f,.16f,d);}
static F stad(F x,F y){x=fabsf(x)-SL;x=fmaxf(x,0);return sqrtf(x*x+y*y)-SR;}
static V CC[5];
static void centres(void){for(int i=0;i<3;i++){F a=i*2.0944f+.35f+OFF*.7f,r=OFF*(2.3f+.35f*i);CC[i]=v(r*cosf(a),BY+r*1.25f*sinf(a),0);}}
#define KK 4.4f
#define AMP .25f
static F hgt(F x,F y,F*gx,F*gy){F h=0,a=0,b=0,w0=6.2831853f*3*TM/T;for(int i=0;i<3;i++){F dx=x-CC[i].x,dy=y-CC[i].y,r=sqrtf(dx*dx+dy*dy+.05f),p=KK*r-w0;h+=cosf(p);F s=-KK*sinf(p)/r;a+=s*dx;b+=s*dy;}F fl=ss(.1f,1.5f,sqrtf(x*x+(y-BY)*(y-BY)));/* the rings run on under the scale; only their middle, which it hides, is flat */F q=AMP/3*fl;*gx=a*q;*gy=b*q;return h*q;}
static F rnd(F a,F z,F h,F r){F b=fabsf(z)-h+r;a+=r;return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}

#define PH .50f
static F pill(V p){F x=p.x,y=p.y-BY,z=p.z-.74f;F a=stad(x,y);F d=rnd(a,z,PH,.34f);F dd=ss(-1.2f,-.25f,a);return d+.05f*(1-dd)*(z>0);}
static int pillhit(V o,V d,F mt,F*tt,int n){F t=0;if(o.z>1.3f){if(d.z>=0)return 0;t=(1.3f-o.z)/d.z;}for(int i=0;i<n;i++){V p=ad(o,mu(d,t));if((d.z<0&&p.z<.1f)||(d.z>=0&&p.z>1.3f)||t>mt)return 0;F e=pill(p);if(e<.002f){*tt=t;return 1;}t+=e*.92f;}return 0;}
static int surf(V o,V d,F*tt){if(d.z>=0)return 0;F t=(AMP*1.6f-o.z)/d.z,a,b;for(int i=0;i<90;i++){V p=ad(o,mu(d,t));F e=p.z-hgt(p.x,p.y,&a,&b);if(fabsf(e)<.0006f)break;t+=e*.60f/fmaxf(-d.z,.3f);}*tt=t;return 1;}
static F sshadow(V p,V L){F s=1,t=.05f,a,b;for(int i=0;i<80&&t<3.0f;i++){V q=ad(p,mu(L,t));if(q.z>AMP*1.7f)break;F e=q.z-hgt(q.x,q.y,&a,&b);s=fminf(s,.5f+.5f*e/(.13f*t));if(s<=0)return 0;t+=cl(e*.5f,.018f,.16f);}return s*s*(3-2*s);}
static F pshadow(V p,V L){F s=1,t=.04f;for(int i=0;i<36&&t<5;i++){V q=ad(p,mu(L,t));if(q.z>1.3f)break;F e=pill(q);s=fminf(s,.5f+.5f*e/(.20f*t));if(s<=0)return 0;t+=cl(e,.05f,.5f);}return s*s*(3-2*s);}
static unsigned char*TK,*DG;
static F px2(unsigned char*m,int w,int h,F X,F Y){if(X<0||Y<0||X>=w-1||Y>=h-1)return 0;int i=X,j=Y;F u=X-i,q=Y-j;m+=j*w+i;return mx(mx(m[0],m[1],u),mx(m[w],m[w+1],u),q)/255.f;}
static F face(F x,F y,F*nd){/* number above, scale below, needle over the scale */F a=0;
 int f=(int)(FR*10+.5f),d[5]={f/1000,f/100%10,f/10%10,-1,f%10};F wd[5];F tot=0;for(int i=0;i<5;i++){wd[i]=i==3?.36f:(i==0&&d[0]==0)?0:.76f;tot+=wd[i];}F X=-tot/2;for(int i=0;i<5;i++){if(wd[i]>0&&x>=X&&x<X+wd[i]){int g=i==3?10:d[i];F lx=(x-X-wd[i]/2)*(62/.76f);if(fabsf(lx)<31)a=px2(DG,682,120,g*62+31+lx,60-(y-.46f)*82);}X+=wd[i];}
 F e=ss(3.9f,2.5f,fabsf(x));a=fmaxf(a,e*px2(TK,5600,150,400+(FR-86)*200+x*112,75-(y+.62f)*112));
 F n=fmaxf(fabsf(x)-.045f,fabsf(y+.55f)-.37f);*nd=ss(.012f,-.012f,n);return a;}
static V LD;static F box(V d,V c,F a,F b,F s){F k=dt(d,c);if(k<=0)return 0;V u=nr(cr(c,v(0,0,1.0001f))),w=cr(c,u);F x=dt(d,u)/k,y=dt(d,w)/k;return ss(a+s,a-s,fabsf(x))*ss(b+s,b-s,fabsf(y));}

static V env(V d){V c=mv(v(.40f,.36f,.50f),v(.80f,.80f,.95f),ss(-.1f,1,d.z));c=ad(c,mu(v(1.f,.95f,.88f),2.6f*box(d,LD,.40f,.55f,.35f)));c=ad(c,mu(v(.85f,.90f,1.f),.9f*box(d,nr(v(.80f,.1f,.55f)),.12f,.7f,.12f)));return c;}
static V look(V o,V d){F tp,ts;int hp=pillhit(o,d,1e9f,&tp,90);surf(o,d,&ts);V L=LD;
 if(hp&&tp<ts){V p=ad(o,mu(d,tp));F e=.004f;V n=nr(v(pill(ad(p,v(e,0,0)))-pill(ad(p,v(-e,0,0))),pill(ad(p,v(0,e,0)))-pill(ad(p,v(0,-e,0))),pill(ad(p,v(0,0,e)))-pill(ad(p,v(0,0,-e)))));V al=v(.80f,.76f,.76f);F nd=0,w=n.z>.75f?face(p.x,p.y-BY,&nd):0;al=mv(al,v(.022f,.018f,.075f),w);al=mv(al,v(1.f,.13f,.025f),nd);F l=fmaxf(dt(n,L),0);F ao=.45f+.55f*ss(.2f,1.0f,p.z);V c=ml(al,ad(mu(v(1.f,.95f,.88f),1.75f*l),mu(v(.48f,.45f,.58f),ao*(.6f+.4f*n.z))));c=ad(c,mu(v(1.f,.12f,.02f),.5f*nd*LK));V r=ad(d,mu(n,-2*dt(d,n)));F f=.03f+.97f*powf(1-fmaxf(-dt(n,d),0),5);return ad(mu(c,1-f),mu(env(r),f*(.3f+.7f*ao)*(1-.7f*ss(.9f,.99f,n.z))));}
 V p=ad(o,mu(d,ts));F gx,gy,h=hgt(p.x,p.y,&gx,&gy);V n=nr(v(-gx,-gy,1));F e=stad(p.x,p.y-BY);F rr=sqrtf(p.x*p.x+(p.y-BY)*(p.y-BY));
 /* the warm colour runs out from the needle once the station is found */F a=TM>T-1.f?TM-T:TM;F wv=a<3.9f?ss(0,1,((a-1.35f)*9.f-rr)/5.f+.5f):1-ss(0,1,((a-4.0f)*9.f-rr)/5.f+.5f);
 V al=mv(v(.20f,.23f,.66f),v(1.f,.33f,.11f),wv);F q=h/AMP;al=mu(al,.90f+.12f*q);
 F l=fmaxf(dt(n,L),0)*sshadow(ad(p,mu(n,.02f)),L)*pshadow(ad(p,mu(n,.02f)),L);F ao=(.62f+.38f*ss(-1,1,q))*(.45f+.55f*ss(-.1f,.9f,e));
 V am=mv(v(.50f,.52f,.80f),v(.74f,.42f,.60f),wv);V c=ml(al,ad(mu(v(1.f,.94f,.86f),2.0f*l),mu(am,ao*.85f)));c=ad(c,mu(ml(al,al),.18f*ao));
 V r=ad(d,mu(n,-2*dt(d,n)));F f=.045f+.955f*powf(1-fmaxf(-dt(n,d),0),5);return ad(mu(c,1-f),mu(env(r),f*(.3f+.7f*ao)));}
static F B[W*H*3],G1[270*480*3],G2[270*480*3];
static F tm(F x){x=x<0?0:x;x=x<.62f?x:.62f+.38f*(1-expf(-(x-.62f)/.38f));return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
static void render(F t,unsigned char*o,int fi,int sp){int NS=sp*sp;clockat(t);centres();LD=nr(v(-.62f,.60f,.50f));
 V CO=v(0,-13.5f,28.f),at=v(0,-.6f,0),CF=nr(ad(at,mu(CO,-1))),CR=nr(cr(CF,v(0,1,0))),CU=cr(CR,CF);F FO=PX*sqrtf(dt(CO,CO));
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<NS;q++){F X=x+(q%sp+.5f)/sp,Y=y+(q/sp+.5f)/sp;V c=look(CO,nr(ad(CF,ad(mu(CR,(X-540)/FO),mu(CU,-(Y-960)/FO)))));c.x=fminf(c.x,2.6f);c.y=fminf(c.y,2.6f);c.z=fminf(c.z,2.6f);s=ad(s,c);}F*p=B+(y*W+x)*3;p[0]=s.x/NS;p[1]=s.y/NS;p[2]=s.z/NS;}
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F s=0;for(int b=0;b<4;b++)for(int a=0;a<4;a++)s+=fmaxf(B[((j*4+b)*W+i*4+a)*3+k]-1.05f,0);G1[(j*270+i)*3+k]=fminf(s/16,1.5f);}
 for(int ps=0;ps<2;ps++){F*s=ps?G2:G1,*d=ps?G1:G2;
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F q=0,w=0;for(int r=-12;r<=12;r++){int a=ps?i:i+r,b=ps?j+r:j;if(a<0||b<0||a>=270||b>=480)continue;F g=expf(-r*r/36.f);q+=g*s[(b*270+a)*3+k];w+=g;}d[(j*270+i)*3+k]=q/w;}}
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X=cl((x+.5f)/4-.5f,0,268.9f),Y=cl((y+.5f)/4-.5f,0,478.9f);int i=X,j=Y;F u=X-i,w=Y-j;F vg=1-.18f*((x-540.f)*(x-540.f)/1.1e6f+(y-860.f)*(y-860.f)/2.4e6f);for(int k=0;k<3;k++){F*g=G1+(j*270+i)*3+k;F b=mx(mx(g[0],g[3],u),mx(g[810],g[813],u),w);F z=tm(B[(y*W+x)*3+k]*vg+b*.5f);z+=(hs(x+k*7+fi*13,y)-.5f)/140;o[(y*W+x)*3+k]=cl(z*255+.5f,0,255);}}
}
static unsigned char*rd(const char*n,int z){FILE*f=fopen(n,"rb");unsigned char*m=malloc(z);if(!f||fread(m,1,z,f)<(size_t)z)exit(1);return m;}
int main(int c,char**g){TK=rd("tk.raw",5600*150);DG=rd("dg.raw",682*120);unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){int n=(int)(T*30+.5f);for(int i=0;i<n;i++){render(i/30.f,o,i,3);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){render(atof(g[i]),o,i,3);fwrite(o,1,W*H*3,stdout);}}
