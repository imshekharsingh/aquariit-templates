// Timer: a round button on a pleated paper fan. The fan folds away as five real seconds run out, then sweeps open again.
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

#define T 7.7f
#define PX 88.f
#define BY -.35f
#define SL 0.f
#define SR 2.45f
#define PI2 6.2831853f
#define N 40            /* pleats */
#define K .112f         /* length of one paper panel, per unit of radius */
#define AM .085f        /* folded away: a thin stack */
#define NSM 49
typedef struct{F A,sec,w,hh,sl,pn;}St;static St SQ[NSM];
static St at(F t){St s;t=fmodf(t+6.95f+T,T);/* the film opens inside the sweep */F a;
 if(t<5.f){F u=t/5;a=1-u;s.sec=5-t;}else if(t<6.0f){a=0;s.sec=0;}else{F u=cl((t-6.0f)/1.5f,0,1);u=u*u*u*(u*(6*u-15)+10);a=u;s.sec=5*u;}
 s.A=AM+(PI2-AM)*a;s.w=s.A/N;s.hh=sqrtf(fmaxf(K*K-s.w*s.w*.25f,0))*mx(.22f,1,ss(AM,1.7f,s.A));/* the closed stack leans over and lies low */s.pn=mx(.36f,.10f,ss(.9f,2.2f,s.A));s.sl=2*s.hh/s.w;return s;}
static F stad(F x,F y){x=fabsf(x)-SL;x=fmaxf(x,0);return sqrtf(x*x+y*y)-SR;}
/* the paper: angle runs clockwise from twelve; a height and its slopes. side = how far round to the paper when p is off it */
static F hgt(const St*S,F x,F y,F*gx,F*gy,F*side,F*lev){y-=BY;F r2=x*x+y*y,r=sqrtf(r2)+1e-4f,f=atan2f(x,y);if(f<0)f+=PI2;*gx=*gy=0;*lev=-1;
 if(f>S->A){F e=fminf(f-S->A,PI2-f);*side=e<1.5f?r*sinf(e):r;return 0;}
 *side=0;F u=f/S->w,c=-cosf(PI2*u),sn=sinf(PI2*u),q=.985f*c,rt=sqrtf(1-q*q),tr=asinf(q)/1.3974f,dt_=.985f*sn*PI2/S->w/rt/1.3974f;
 F fine=ss(.016f,.050f,S->w*r);tr*=fine;dt_*=fine;F ht=S->hh*(.5f+.5f*tr);*lev=.5f+.5f*tr;F gr=ht,gt=S->hh*.5f*dt_;/* gt already per unit of radius */
 *gx=gr*x/r+gt*y/r;*gy=gr*y/r-gt*x/r;return ht*r;}
static F rnd(F a,F z,F h,F r){F b=fabsf(z)-h+r;a+=r;return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}

#define PH .50f
static F pill(V p){F x=p.x,y=p.y-BY,z=p.z-.74f;F a=stad(x,y);F d=rnd(a,z,PH,.34f);F dd=ss(-1.2f,-.25f,a);return d+.05f*(1-dd)*(z>0);}
static int pillhit(V o,V d,F mt,F*tt,int n){F t=0;if(o.z>1.3f){if(d.z>=0)return 0;t=(1.3f-o.z)/d.z;}for(int i=0;i<n;i++){V p=ad(o,mu(d,t));if((d.z<0&&p.z<.1f)||(d.z>=0&&p.z>1.3f)||t>mt)return 0;F e=pill(p);if(e<.002f){*tt=t;return 1;}t+=e*.92f;}return 0;}
static F stp(const St*S,F e,F side,F r){F k=1/sqrtf(1+S->sl*S->sl*.8f);if(side>0)return fmaxf(fminf(e*.9f,side*.9f),.012f);return e*k;}
static int surf(const St*S,V o,V d,F*tt){if(d.z>=0)return 0;F t=(1.5f-o.z)/d.z,a,b,sd,lv,pt=t;if(t<0)t=0;for(int i=0;i<340;i++){V p=ad(o,mu(d,t));/* nothing is higher than the crests: cross the empty air in long steps */F ry=p.y-BY,eb=p.z-S->hh*sqrtf(p.x*p.x+ry*ry);if(eb>.01f){pt=t;t+=eb*.96f/(-d.z+S->hh);continue;}F e=p.z-hgt(S,p.x,p.y,&a,&b,&sd,&lv);if(e<.0015f){if(e<-.004f){F lo=pt,hi=t;for(int j=0;j<12;j++){F m=(lo+hi)/2;V q=ad(o,mu(d,m));if(q.z-hgt(S,q.x,q.y,&a,&b,&sd,&lv)>0)lo=m;else hi=m;}t=hi;}break;}pt=t;t+=stp(S,e,sd,1)/fmaxf(-d.z,.3f)*(sd>0?1:1.f);}*tt=t;return 1;}
static F sshadow(const St*S,V p,V L,int fl){F pn=fl?S->pn:.10f,s=1,t=.03f,a,b,sd,lv;for(int i=0;i<120&&t<3.2f;i++){V q=ad(p,mu(L,t));if(q.z>1.5f)break;F qy=q.y-BY,eb=q.z-S->hh*sqrtf(q.x*q.x+qy*qy);if(eb>.5f*pn*t&&eb>.02f)break;F e=q.z-hgt(S,q.x,q.y,&a,&b,&sd,&lv);F k=1/sqrtf(1+S->sl*S->sl);F ee=sd>0?mx(sqrtf(sd*sd+fmaxf(eb,0)*fmaxf(eb,0)),sd*.8f+e*.3f,ss(.9f,2.2f,S->A)):e*k;s=fminf(s,.5f+.5f*ee/(pn*t));if(s<=0)return 0;t+=cl(sd>0?sd*.6f:e*k*.8f,.02f,.2f);}return s*s*(3-2*s);}
static F pshadow(V p,V L){F s=1,t=.04f;for(int i=0;i<60&&t<5;i++){V q=ad(p,mu(L,t));if(q.z>1.3f)break;F e=pill(q);s=fminf(s,.5f+.5f*e/(.34f*t));if(s<=0)return 0;t+=cl(e*.7f,.04f,.3f);}return s*s*(3-2*s);}
static unsigned char*TK,*DG;
static F px2(unsigned char*m,int w,int h,F X,F Y){if(X<0||Y<0||X>=w-1||Y>=h-1)return 0;int i=X,j=Y;F u=X-i,q=Y-j;m+=j*w+i;return mx(mx(m[0],m[1],u),mx(m[w],m[w+1],u),q)/255.f;}
static F face(F x,F y,F sec){x/=1.2f;y/=1.2f;/* 0:05 and a small word */F a=0;int n=(int)ceilf(sec-.30f);if(n<0)n=0;int d[4]={0,10,0,n};F wd[4]={.80f,.42f,.80f,.80f},X=-1.41f;for(int i=0;i<4;i++){if(x>=X&&x<X+wd[i]){F lx=(x-X-wd[i]/2)*(62/.80f);if(fabsf(lx)<31)a=px2(DG,682,120,d[i]*62+31+lx,60-(y-.12f)*78);}X+=wd[i];}
 return fmaxf(a,.80f*px2(TK,400,100,200+x*108,50-(y+.92f)*108));}
static V LD;static F box(V d,V c,F a,F b,F s){F k=dt(d,c);if(k<=0)return 0;V u=nr(cr(c,v(0,0,1.0001f))),w=cr(c,u);F x=dt(d,u)/k,y=dt(d,w)/k;return ss(a+s,a-s,fabsf(x))*ss(b+s,b-s,fabsf(y));}

static V env(V d){V c=mv(v(.40f,.36f,.50f),v(.80f,.80f,.95f),ss(-.1f,1,d.z));c=ad(c,mu(v(1.f,.95f,.88f),2.6f*box(d,LD,.40f,.55f,.35f)));c=ad(c,mu(v(.85f,.90f,1.f),.9f*box(d,nr(v(.80f,.1f,.55f)),.12f,.7f,.12f)));return c;}
static V look(const St*S,V o,V d){F tp,ts;int hp=pillhit(o,d,1e9f,&tp,90);surf(S,o,d,&ts);V L=LD;
 if(hp&&tp<ts){V p=ad(o,mu(d,tp));F e=.004f;V n=nr(v(pill(ad(p,v(e,0,0)))-pill(ad(p,v(-e,0,0))),pill(ad(p,v(0,e,0)))-pill(ad(p,v(0,-e,0))),pill(ad(p,v(0,0,e)))-pill(ad(p,v(0,0,-e)))));V al=v(.84f,.79f,.76f);F w=n.z>.75f?face(p.x,p.y-BY,S->sec):0;al=mv(al,v(.16f,.012f,.03f),w);F l=fmaxf(dt(n,L),0);F ao=.45f+.55f*ss(.2f,1.0f,p.z);V c=ml(al,ad(mu(v(1.f,.95f,.88f),1.65f*l),mu(v(.56f,.48f,.50f),ao*(.6f+.4f*n.z))));V r=ad(d,mu(n,-2*dt(d,n)));F f=.03f+.97f*powf(1-fmaxf(-dt(n,d),0),5);return ad(mu(c,1-f),mu(env(r),f*(.3f+.7f*ao)*(1-.7f*ss(.9f,.99f,n.z))));}
 V p=ad(o,mu(d,ts));F gx,gy,sd,lv;hgt(S,p.x,p.y,&gx,&gy,&sd,&lv);F e=stad(p.x,p.y-BY),r=e+SR;V n=v(0,0,1),al=v(.90f,.62f,.55f),am=v(.62f,.52f,.56f);F ao=.45f+.55f*ss(-.1f,.9f,e),tr=0;
 if(lv>=0){n=nr(v(-gx,-gy,1));/* cream by the button, coral, then red at the rim */F q=r/12.f;al=mv(v(1.f,.80f,.56f),v(1.f,.36f,.20f),ss(.12f,.50f,q));al=mv(al,v(.78f,.035f,.07f),ss(.40f,1.02f,q));ao*=mx(.42f,1,ss(0,.9f,lv));tr=1;am=v(.66f,.50f,.52f);}
 V sp_=ad(p,mu(n,.02f));/* the button's shadow falls as if on the middle height of the pleats, so its edge stays soft */V sq=v(p.x,p.y,tr?S->hh*.5f*r+.02f:.02f);F nl=dt(n,L),sh=e>4.5f?1:pshadow(sq,L),l=fmaxf(nl,0);if(l>0)l*=sshadow(S,sp_,L,!tr);l*=sh;
 V c=ml(al,ad(mu(v(1.f,.94f,.86f),(tr?2.0f:1.45f)*l),mu(am,ao*.80f)));/* light through the paper from the other side */if(tr)c=ad(c,mu(ml(al,al),(.16f*ao+.55f*fmaxf(-nl,0)+.10f)*(.4f+.6f*sh)));
 V rf=ad(d,mu(n,-2*dt(d,n)));F f=.02f+.40f*powf(1-fmaxf(-dt(n,d),0),5);return ad(mu(c,1-f),mu(env(rf),f*.5f*ao));}
static F B[W*H*3],G1[270*480*3],G2[270*480*3];
static F tm(F x){x=x<0?0:x;x=x<.62f?x:.62f+.38f*(1-expf(-(x-.62f)/.38f));return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
static void render(F t,unsigned char*o,int fi,int sp){int NS;{F v0=fabsf(at(t).A-at(t+.02f).A)/.02f;if(t*0==0&&v0>2.2f)sp=5;if(v0>5.f)sp=6;}NS=sp*sp;for(int i=0;i<NS;i++)SQ[i]=at(t+((i*(NS==16?5:NS==25?7:11))%NS+.5f)/NS*.9f/30),SQ[i].sec=at(t+.45f/30).sec;LD=nr(v(-.62f,.60f,.50f));
 V CO=v(0,-13.5f,28.f),tg=v(0,-.6f,0),CF=nr(ad(tg,mu(CO,-1))),CR=nr(cr(CF,v(0,1,0))),CU=cr(CR,CF);F FO=PX*sqrtf(dt(CO,CO));
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<NS;q++){F X=x+(q%sp+.5f)/sp,Y=y+(q/sp+.5f)/sp;V c=look(&SQ[q],CO,nr(ad(CF,ad(mu(CR,(X-540)/FO),mu(CU,-(Y-960)/FO)))));c.x=fminf(c.x,2.6f);c.y=fminf(c.y,2.6f);c.z=fminf(c.z,2.6f);s=ad(s,c);}F*p=B+(y*W+x)*3;p[0]=s.x/NS;p[1]=s.y/NS;p[2]=s.z/NS;}
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F s=0;for(int b=0;b<4;b++)for(int a=0;a<4;a++)s+=fmaxf(B[((j*4+b)*W+i*4+a)*3+k]-1.05f,0);G1[(j*270+i)*3+k]=fminf(s/16,1.5f);}
 for(int ps=0;ps<2;ps++){F*s=ps?G2:G1,*d=ps?G1:G2;
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F q=0,w=0;for(int r=-12;r<=12;r++){int a=ps?i:i+r,b=ps?j+r:j;if(a<0||b<0||a>=270||b>=480)continue;F g=expf(-r*r/36.f);q+=g*s[(b*270+a)*3+k];w+=g;}d[(j*270+i)*3+k]=q/w;}}
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X=cl((x+.5f)/4-.5f,0,268.9f),Y=cl((y+.5f)/4-.5f,0,478.9f);int i=X,j=Y;F u=X-i,w=Y-j;F vg=1-.18f*((x-540.f)*(x-540.f)/1.1e6f+(y-860.f)*(y-860.f)/2.4e6f);for(int k=0;k<3;k++){F*g=G1+(j*270+i)*3+k;F b=mx(mx(g[0],g[3],u),mx(g[810],g[813],u),w);F z=tm(B[(y*W+x)*3+k]*vg+b*.5f);z+=(hs(x+k*7+fi*13,y)-.5f)/140;o[(y*W+x)*3+k]=cl(z*255+.5f,0,255);}}
}
static unsigned char*rd(const char*n,int z){FILE*f=fopen(n,"rb");unsigned char*m=malloc(z);if(!f||fread(m,1,z,f)<(size_t)z)exit(1);return m;}
int main(int c,char**g){TK=rd("tk.raw",400*100);DG=rd("dg.raw",682*120);unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){int n=(int)(T*30+.5f);for(int i=0;i<n;i++){render(i/30.f,o,i,4);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){render(atof(g[i]),o,i,4);fwrite(o,1,W*H*3,stdout);}}
