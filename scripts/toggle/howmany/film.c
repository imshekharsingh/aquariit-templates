#include "base.h"
// How many things change? A still life in which the vase changes colour in plain view while four other things change just as slowly; then both pictures, one above the other, and the count
static F TT,K,KB;static V L0,PB;
static int SOL;
#pragma omp threadprivate(SOL)
static F vase(V p){F y=p.y,r=hypotf(p.x,p.z);F u=cl(y/2.35f,0,1);
 F R=.36f+.40f*powf(sinf(3.14159f*cl(powf(u,.80f)*.93f+.05f,0,1)),1.25f)-.17f*ss(.55f,.93f,u)+.085f*ss(.92f,1.f,u);
 F d=(r-R)*.72f;F t=fabsf(y-1.175f)-1.175f+.03f;F a=fmaxf(d+.03f,0),b=fmaxf(t,0);d=sqrtf(a*a+b*b)+fminf(fmaxf(d+.03f,t),0)-.03f;
 /* open neck */F in=fmaxf((r-(R-.055f))*.72f,1.75f-y);d=-smin(-d,in,.03f);return d;}
static F cyl(V p,F R,F h,F k){F a=hypotf(p.x,p.z)-R+k,b=fabsf(p.y-h/2)-h/2+k;return hypotf(fmaxf(a,0),fmaxf(b,0))+fminf(fmaxf(a,b),0)-k;}
static F map(V p,int*m){*m=1;F o=smin(p.y,p.z+2.1f,1.5f);F q;
#define O(e,k) q=e;if(q<o){o=q;*m=k;}
 O(vase(p),2);
 O(ln(su(p,v(1.04f,mx(.42f,.29f,K),.80f)))-mx(.42f,.29f,K),3);
 {V a=su(p,v(1.12f,0,-.62f));F rr=.21f-.10f*ss(mx(1.20f,.72f,K),mx(1.52f,1.02f,K),a.y);O(cyl(a,rr,mx(2.05f,1.36f,K),.03f)*.8f,4);}
 {V a=su(p,v(-1.14f,.34f,-.35f));F c=.94f,s=.34f;V b=v(a.x*c-a.z*s,a.y,a.x*s+a.z*c);O(rbox(b,v(.38f,.34f,.38f),.035f),5);}
 {V a=su(p,v(-.66f,0,1.45f));F bw=-smin(-(fabsf(ln(v(a.x,a.y-.66f,a.z))-.62f)-.026f),-(a.y-.40f),.03f);F ft=fabsf(hypotf(a.x,a.z)-.23f)-.03f;bw=smin(bw,hypotf(fmaxf(ft,0),fmaxf(fabsf(a.y-.045f)-.035f,0))-.008f,.05f);if(SOL)bw=fmaxf(ln(v(a.x,a.y-.66f,a.z))-.646f,a.y-.40f);O(bw*.9f,6);}
 {V a=su(p,v(-1.14f,.68f,-.35f));F c=.94f,s=.34f,h=mx(.17f,.155f,K);V b=v(a.x*c-a.z*s,a.y-h,a.x*s+a.z*c);O(rbox(b,v(h,h,h),mx(.17f,.03f,K)),7);}
 O(ln(su(p,PB))-.085f,8);
 return o;}
static V env(V d){V c=mv(v(.50f,.47f,.45f),v(.95f,.95f,.97f),ss(-.3f,.8f,d.y));V u=nr(v(.3f,1,0));c=ad(c,mu(v(3.0f,2.9f,2.75f),soft(d,nr(v(-.75f,.55f,.45f)),nr(cr(nr(v(-.75f,.55f,.45f)),u)),.30f,.42f,.12f)));return c;}
static V al(int m,V p){if(m==2){F k=K;V a=v(.185f,.245f,.345f),b=v(.345f,.215f,.285f),c=v(.56f,.165f,.085f);return k<.5f?mv(a,b,k*2):mv(b,c,k*2-1);}
 switch(m){case 3:return v(.60f,.385f,.155f);case 4:return v(.78f,.735f,.68f);case 5:return mv(v(.085f,.095f,.125f),v(.27f,.33f,.43f),KB);case 6:return v(.82f,.79f,.75f);case 7:return v(.80f,.76f,.71f);case 8:return v(.035f,.036f,.05f);case 9:return v(.25f,.23f,.22f);}return v(.74f,.70f,.66f);}
static V shade(V p,V n,V d,int m,F t){V a=al(m,p);F l=fmaxf(dt(n,L0),0);SOL=m==1;F s=0;if(l>0){s=1;F tt=.01f;int mm;V q=ad(p,mu(n,.008f));for(int i=0;i<130&&tt<6;i++){F h=map(ad(q,mu(L0,tt)),&mm);s=fminf(s,.5f+.5f*h/(.11f*tt+.004f));if(s<=0){s=0;break;}tt+=cl(h*.6f,.010f,.075f);}s=cl(s,0,1);s=s*s*(3-2*s);}F o=ao(p,n,m==1?.55f:.35f);SOL=0;F sk=.62f+.38f*n.y;
 V c=ml(a,ad(mu(v(.50f,.52f,.58f),sk*(.25f+.75f*o)),mu(v(1.16f,1.05f,.92f),l*s)));/* a little light back from the table */c=ad(c,mu(ml(a,v(.30f,.27f,.24f)),fmaxf(-n.y*.5f+.35f,0)*.5f*o));
 if(m==1){F r=p.x*p.x*.03f+(p.y-1.2f)*(p.y-1.2f)*.018f;return mu(c,expf(-r));}
 V R=su(d,mu(n,2*dt(d,n)));F f=powf(1-fmaxf(-dt(d,n),0),5);F g=m==8?.12f:m==7?.07f:.035f;V e=env(R);return ad(c,mu(e,(g+.45f*f)*(.3f+.7f*o)*(.55f+.45f*s)));}

/* a rectangle of the picture, with the edges drawn finer, into a finished picture P */
static unsigned char ED[W*H];
static void rect(F*P,int x0,int y0,int x1,int y1){
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){V c=ray(x+.5f,y+.5f);F*p=B+(y*W+x)*3;p[0]=c.x;p[1]=c.y;p[2]=c.z;}
 #pragma omp parallel for
 for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){F m=0;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){int a=x+i,b=y+j;if(a<x0||b<y0||a>=x1||b>=y1)continue;for(int k=0;k<3;k++)m=fmaxf(m,fabsf(B[(b*W+a)*3+k]-B[(y*W+x)*3+k]));}ED[y*W+x]=m>.016f;}
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){F*p=B+(y*W+x)*3;if(ED[y*W+x]){V s=v(0,0,0);for(int q=0;q<9;q++){V c=ray(x+(q%3+.5f)/3,y+(q/3+.5f)/3);s=ad(s,v(fminf(c.x,2.f),fminf(c.y,2.f),fminf(c.z,2.f)));}p[0]=s.x/9;p[1]=s.y/9;p[2]=s.z/9;}for(int k=0;k<3;k++)P[(y*W+x)*3+k]=tmo(p[k]);}}
#define T 15.f
static F PA[W*H*3],PZ[W*H*3],PM[W*H*3];static int hA,hZ;static unsigned char*GS;
/* the first and last pictures stand still but for the marble, so only the bowl is drawn again */
static F*first(void){K=KB=0;if(!hA){rect(PA,0,0,W,H);hA=1;}else rect(PA,120,1215,530,1490);return PA;}
static F*last(void){K=KB=1;if(!hZ){rect(PZ,0,0,W,H);hZ=1;}else rect(PZ,120,1215,530,1490);return PZ;}
static void at(const F*P,F x,F y,F*c){x=cl(x-.5f,0,W-1.001f);y=cl(y-.5f,0,H-1.001f);int a=x,b=y;F u=x-a,w=y-b;const F*p=P+(b*W+a)*3;for(int k=0;k<3;k++)c[k]+=mx(mx(p[k],p[k+3],u),mx(p[k+W*3],p[k+W*3+3],u),w);}
static F OUT[W*H*3];
static F rr(F x,F y,F x0,F y0,F w,F h,F r){F a=fabsf(x-x0-w/2)-w/2+r,b=fabsf(y-y0-h/2)-h/2+r;return hypotf(fmaxf(a,0),fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
#define SX 40.f
#define SY 556.f
#define SW 1000.f
#define SH 930.f
#define DW 640.f
#define DH 595.f
#define DX 220.f
static const F DY[2]={352,975};
/* one picture as a card: q=0 fills the frame, q=1 lies in its place */
static void card(const F*P,F q,int w,F al){F dx=DX*q,dy=DY[w]*q,dw=mx(W,DW,q),dh=mx(H,DH,q),sx=SX*q,sy=SY*q,sw=mx(W,SW,q),sh=mx(H,SH,q),r=34*q;int n=q>0?3:1;
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F d=rr(x+.5f,y+.5f,dx,dy,dw,dh,r);F*o=OUT+(y*W+x)*3;
  if(d>-.5f){F s=al*q*.13f*expf(-fmaxf(rr(x+.5f,y+.5f-14,dx,dy,dw,dh,r),0)/22);for(int k=0;k<3;k++)o[k]*=1-s;}
  if(q==0)d=-1;if(d<.5f){F c[3]={0,0,0};for(int g=0;g<n*n;g++)at(P,sx+(x+(g%n+.5f)/n-dx)*sw/dw,sy+(y+(g/n+.5f)/n-dy)*sh/dh,c);F a=al*cl(.5f-d,0,1);for(int k=0;k<3;k++)o[k]=mx(o[k],c[k]/(n*n),a);}}}
static void inkp(int x,int y,F a){static const F c[3]={.17f,.165f,.20f};if(a<=0||x<0||y<0||x>=W||y>=H)return;F*o=OUT+(y*W+x)*3;for(int k=0;k<3;k++)o[k]=mx(o[k],c[k],a);}
static void put(int sy,int h,int dx,int dy,F a){if(a>0)for(int y=0;y<h;y++)for(int x=0;x<W;x++)if(GS[(sy+y)*W+x])inkp(x+dx,y+dy,a*GS[(sy+y)*W+x]/255.f);}
/* where each change is marked, in the picture */
static const F M[5][2]={{540,985},{838,948},{852,1240},{240,1140},{138,962}};
#define T0 8.65f
#define T1 9.5f
#define R0 9.85f
#define RS .5f
#define T2 14.1f
#define T3 14.95f
static void frame(F t,unsigned char*o,int fi){TT=t;F w=6.2831853f*9/T*t;PB=v(-.66f+.385f*cosf(w),.66f-sqrtf(.509f*.509f-.385f*.385f),1.45f+.385f*sinf(w));
 /* the box starts later and keeps an even, slow pace */F b=cl((t-1.7f)/6.8f,0,1),k=ss(.4f,8.4f,t);b=b<.15f?b*b/.255f:b>.85f?1-(1-b)*(1-b)/.255f:(b-.075f)/.85f;F q=t<T2?ease((t-T0)/(T1-T0)):1-ease((t-T2)/(T3-T2));
 if(t<T0||t>=T3){F*P;if(k<=0||t>=T3)P=first();else if(k>=1&&b>=1)P=last();else{K=k;KB=b;rect(PM,0,0,W,H);P=PM;}memcpy(OUT,P,sizeof OUT);}
 else{for(int i=0;i<W*H;i++){OUT[i*3]=.925f;OUT[i*3+1]=.905f;OUT[i*3+2]=.885f;}
  F*a=first();F*z=last();if(t<T2){F i=ss(T1-.12f,T1+.25f,t);if(i>0)card(a,1,0,i);card(z,q,1,1);}else{card(z,1,1,1);card(a,q,0,1);}
  F l=ss(.93f,1,q);put(600,50,(int)DX-12,(int)DY[0]+12,t<T2?ss(T1,T1+.3f,t):l);if(t<T2+.3f)put(700,60,(int)DX-12,(int)DY[1]+12,t<T2?l:1-ss(T2,T2+.2f,t));
  F of=1-ss(T2-.03f,T2+.14f,t);for(int i=0;i<5;i++){F g=ss(R0+i*RS,R0+i*RS+.22f,t)*of;if(g>0)for(int c=0;c<2;c++){int cx=DX+(M[i][0]-SX)*DW/SW,cy=DY[c]+(M[i][1]-SY)*DW/SW;F R=20*(.7f+.3f*g);
   for(int y=-26;y<=26;y++)for(int x=-26;x<=26;x++){F d=hypotf(x,y);int X=cx+x,Y=cy+y;F e=g*cl(R+3.5f-d,0,1);F*p=OUT+(Y*W+X)*3;for(int k=0;k<3;k++)p[k]=mx(p[k],.97f,e);inkp(X,Y,g*cl(R+.5f-d,0,1));
    F n=GS[(670+y)*W+(i+1)*100+x]/255.f*g*(d<18);for(int k=0;k<3;k++)p[k]=mx(p[k],.97f,n);}}}}
 put(0,100,0,230,(1-ss(T0-.05f,T0+.25f,t))+ss(T3-.35f,T3-.05f,t));
 /* the count: only the figure rolls */
 F in=ss(R0-.05f,R0+.15f,t)*(1-ss(T2,T2+.22f,t));if(in>0){F c=1;for(int i=1;i<5;i++)c+=ease((t-R0-i*RS)/.26f);int a=cl(c,1,5);F u=c-a;for(int y=0;y<100;y++)for(int x=0;x<W;x++){if(x>=432){inkp(x,230+y,in*GS[(100+y)*W+x]/255.f);continue;}F s=100+(a-1)*100+y+u*78;/* figures stand 78 px apart while rolling */int g;if(y+u*78<89)g=GS[(int)(100*a+y+u*78)*W+x];else g=a<5?GS[(int)(100*(a+1)+y+u*78-78)*W+x]:0;(void)s;inkp(x,230+y,in*g/255.f*ss(8,22,y)*ss(94,82,y));}}
 #pragma omp parallel for
 for(int i=0;i<W*H;i++)for(int c=0;c<3;c++){F z=OUT[i*3+c]+(hs(i%W+c*7+fi*13,i/W)-.5f)/140;o[i*3+c]=cl(z*255+.5f,0,255);}}
int main(int c,char**g){GS=malloc(W*800);FILE*f=fopen("cnt.raw","rb");if(!f||fread(GS,1,W*800,f)<W*800)return 1;L0=nr(v(-.62f,.74f,.52f));cam(v(0,4.6f,9.7f),v(0,1.05f,0),2950);CY=960;
 unsigned char*o=malloc(W*H*3);int all=c>1&&atof(g[1])<0,n=all?(int)(T*30+.5f):c-1;for(int i=0;i<n;i++){int j=all?i:(int)lroundf(atof(g[i+1])*30);frame(j/30.f,o,j);fwrite(o,1,W*H*3,stdout);}return 0;}
