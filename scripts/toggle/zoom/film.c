#include "base.h"
// Zoom: one drop of water slides down a page of small print, and the words under it grow
static unsigned char*PG;static F DX,DY,DR,WB,WA;
#define PW 3240
#define PH 5760
static F pg(F x,F y){x=x*3-.5f;y=y*3-.5f;int i=floorf(x),j=floorf(y);if(i<0||j<0||i>=PW-1||j>=PH-1)return 1;F u=x-i,w=y-j;unsigned char*z=PG+(long)j*PW+i;return mx(mx(z[0],z[1],u),mx(z[PW],z[PW+1],u),w)/255;}
static F paper(F x,F y){/* fine tooth, lit from the upper left */F s=0,a=1;for(int o=0;o<3;o++){F f=.10f*powf(2.2f,o);int i=floorf(x*f),j=floorf(y*f);F u=x*f-i,w=y*f-j;u=u*u*(3-2*u);w=w*w*(3-2*w);s+=a*(mx(mx(hs(i,j+o*999),hs(i+1,j+o*999),u),mx(hs(i,j+1+o*999),hs(i+1,j+1+o*999),u),w)-.5f);a*=.7f;}return s;}
static F rad(F a){return DR*(1+WB*cosf(2*a+WA)+.022f*cosf(3*a+1.1f)+.016f*cosf(2*a-.7f)+.012f*sinf(5*a+WA));}
static V drop(F x,F y,int*in){F dx=x-DX,dy=y-DY,r=hypotf(dx,dy),a=atan2f(dy,dx),R=rad(a),q=r/R;F lx=-.55f,ly=-.835f;/* light from the upper left */
 F ink=1-pg(x,y);V base=v(.90f,.875f,.84f);F n=paper(x,y);base=mu(base,1+.045f*n);F vg=1.03f-.16f*(((x-420)*(x-420)+(y-500)*(y-500))/(1500.f*1500.f));base=mu(base,vg);
 if(q>=1){*in=0;/* shade beside the drop, and the light it throws */F ox=x-(DX+.10f*DR),oy=y-(DY+.15f*DR);F ro=hypotf(ox,oy)/rad(atan2f(oy,ox));F sh=.62f*ss(1.16f,.80f,ro)+.32f*ss(1.045f,.985f,q);F cx=x-(DX+.44f*DR),cy=y-(DY+.70f*DR);F ca=expf(-(cx*cx+cy*cy)/(.085f*DR*DR));V c=mu(base,1-.62f*cl(sh,0,1));c=ad(c,mu(v(1.f,.95f,.86f),.42f*ca));return mv(c,v(.018f,.018f,.024f),ink*.93f);}
 *in=1;F q2=q*q;F h=sqrtf(fmaxf(0,1-q2*.985f));/* a drop is flatter than a ball */F k=.52f+.05f*q2+.64f*powf(q,8);F sx=DX+dx*k,sy=DY+dy*k;F e=0;/* a little colour at the rim, as real water gives */F s=.010f*powf(q,4);
 F ir=1-pg(DX+dx*(k-s),DY+dy*(k-s)),ig=1-pg(sx,sy),ib=1-pg(DX+dx*(k+s),DY+dy*(k+s));(void)e;
 F ux=dx/(R),uy=dy/(R);F to=ux*lx+uy*ly;/* +1 toward the light */V c=mu(base,1-.34f*ss(.15f,1.f,to)*q2-.10f);F far=ss(.05f,1.f,-to)*powf(q,1.6f);c=ad(c,mu(v(1.f,.97f,.90f),.34f*far));c=v(mx(c.x,.018f,ir*.95f),mx(c.y,.018f,ig*.95f),mx(c.z,.026f,ib*.95f));
 F rim=ss(.90f,1.f,q);c=mu(c,1-.55f*rim*ss(-.5f,1.f,to)-.22f*ss(.965f,1,q));c=ad(c,mu(v(1,.98f,.94f),.85f*ss(.90f,.955f,q)*ss(.995f,.965f,q)*ss(.35f,1.f,-to)));
 /* the window, bent over the dome */{F wx=(ux-lx*.72f),wy=(uy-ly*.72f);F t1=wx*-ly+wy*lx,t2=wx*lx+wy*ly;t2+=.55f*t1*t1;F w=ss(.185f,.162f,fabsf(t1))*ss(.074f,.054f,fabsf(t2))*(1-ss(.016f,.008f,fabsf(t1)));c=mv(c,v(1.25f,1.25f,1.25f),w*.92f);}
 {F wx=ux+lx*.70f,wy=uy+ly*.70f;F t1=wx*-ly+wy*lx,t2=wx*lx+wy*ly;t2-=.42f*t1*t1;c=ad(c,mu(v(1,1,1),.30f*ss(.34f,.10f,fabsf(t1))*ss(.022f,.0f,fabsf(t2))));}(void)h;return c;}
#define T 10.f
/* one way only: it rests on the words, slides to the last line, rests, and slips off the page while the next drop arrives */
static F yy(F t){return 1.f*(370+688*ease((t-.08f)/4.5f)+1300*powf(cl((t-5.7f)/1.74f,0,1),2.2f));}
static F y2(F t){F u=cl((t-7.45f)/1.75f,0,1);return -420+790*(1-powf(1-u,3.2f));}
static F xx(F y){return 540+16*sinf((y-370)*.0085f);}
static void at(F t){t=fmodf(t+T,T);F a=yy(t),b=y2(t);int nw=t>7.45f;F y=nw?b:a,e=.01f,sp=nw?(y2(t+e)-y2(t-e))/(2*e):(yy(t+e)-yy(t-e))/(2*e);DY=y;DX=xx(y);if(nw)DX=xx(370);DR=300;F st=cl(sp/2300,0,.12f);
 F l=t<1?t+T:t;F w=.030f*expf(-(l-8.75f)*2.6f)*sinf((l-8.75f)*15)*(l>8.75f);F l2=t-4.2f;w+=.012f*expf(-l2*2.4f)*sinf(l2*13)*(l2>0&&t<5.7f);WB=-.012f-st+w;WA=0;}
static void draw(int n){
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<n*n;q++){int in;V k=drop(x+(q%n+.5f)/n,y+(q/n+.5f)/n,&in);s=ad(s,v(fminf(k.x,1.6f),fminf(k.y,1.6f),fminf(k.z,1.6f)));}F*p=B+(y*W+x)*3;p[0]=s.x/(n*n);p[1]=s.y/(n*n);p[2]=s.z/(n*n);}}
static F S2[W*H*3];
static void frame(F t,unsigned char*o,int fi){at(t-.01f);F a=DY;at(t+.01f);F d=fabsf(DY-a)/.02f/30*.8f;if(d>900)d=0;int n=d<1.5f?1:cl(d/1.2f,4,18);if(n==1){at(t);draw(3);}else{memset(S2,0,sizeof S2);for(int b=0;b<n;b++){at(t+((b+.5f)/n-.5f)*.8f/30);draw(n<8?2:2);
  #pragma omp parallel for
  for(int i=0;i<W*H*3;i++)S2[i]+=B[i]/n;}memcpy(B,S2,sizeof B);}out(o,fi,v(0,0,0));}
int main(int c,char**g){FILE*f=fopen("page.raw","rb");PG=malloc(PW*(long)PH);if(fread(PG,1,PW*(long)PH,f)<1000)return 1;TX=0;unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){for(int i=0;i<T*30-.5f;i++){frame(i/30.f,o,i);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){frame(atof(g[i]),o,i);fwrite(o,1,W*H*3,stdout);}}
