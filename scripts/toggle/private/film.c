// Private: a switch draws a satin curtain across a bright morning. The curtain is pleats of cloth lit from behind by the sun and from the front by the room.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define W 1080
#define H 1920
#define T 8.0f
typedef float F;typedef struct{F x,y,z;}V;
static V v(F a,F b,F c){V r={a,b,c};return r;}static V ad(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}static V mu(V a,F s){return v(a.x*s,a.y*s,a.z*s);}static V ml(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static F mx(F a,F b,F t){return a+(b-a)*t;}static V mv(V a,V b,F t){return v(mx(a.x,b.x,t),mx(a.y,b.y,t),mx(a.z,b.z,t));}
static F cl(F a,F l,F h){return a<l?l:a>h?h:a;}static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static F hs(int a,int b){unsigned h=a*374761393u+b*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffffff)/16777216.f;}
static F ease(F x){x=cl(x,0,1);return x*x*x*(x*(6*x-15)+10);}
// ---- the clock
static F knob(F t){t=fmodf(t+2*T,T);return ease((t-.10f)/2.4f)-ease((t-4.45f)/2.6f);}
// the cloth follows the knob a moment later, its lower part later still, and swings a little past before it hangs still
static F cloth(F t,F y){F s=0,w=0;F lag=.05f+.20f*y;for(int i=0;i<14;i++){F d=i*.05f,g=expf(-d*5.2f)*(cosf(d*6.f)+.6f*sinf(d*6.f));s+=g*knob(t-lag-d);w+=g;}return s/w;}
#define N 5
static F PH;/* one slow turn per loop: the sea shimmers, the hung cloth breathes */
static F NX;static F EY[H+1],EYP[H+1];
static F pl[N+2];
static V sun(F x,F y,F s){/* blurred daylight behind: s = size of the blur */F dx=x-610,dy=y-560;F r2=dx*dx+dy*dy;V k=mv(v(.62f,.82f,1.f),v(.16f,.42f,.90f),ss(1250,-100,y));F g=expf(-r2/(2*s*s));return ad(mu(k,1),mu(v(1.f,.93f,.74f),g));}
static F GL[W*H];
static void glints(void){/* sparkle on the water, far out of focus: soft round lights that come and go, the same every loop */
 memset(GL,0,sizeof GL);for(int i=0;i<430;i++){F d=.31f*powf(hs(i,1),1.5f),y=1352+d*610,sp=60+230*d;F g=hs(i,2)+hs(i,3)+hs(i,4)-1.5f;F x=610+g*sp*1.35f,r=2.2f+6*d;int k=1+(int)(hs(i,5)*2);F a=sinf(PH*k+hs(i,6)*6.2831853f);a=a<0?0:a*a;a*=(.20f+.45f*hs(i,7))*(1-ss(.10f,.31f,d));if(a<.004f)continue;
  for(int v=fmaxf(0,y-r-2);v<fminf(H,y+r+3);v++)for(int u=fmaxf(0,x-r-2);u<fminf(W,x+r+3);u++){F q=sqrtf((u+.5f-x)*(u+.5f-x)+(v+.5f-y)*(v+.5f-y)*1.5f);GL[v*W+u]+=a*ss(r+1.5f,r-1.5f-.45f*r,q);}}}
static V view(F x,F y){/* a real morning, out of focus: a soft sun in haze, a nearly still sea that melts into the sky */
 V k=mv(mv(v(1.f,.80f,.62f),v(.62f,.80f,.98f),ss(1400,820,y)),v(.075f,.29f,.82f),powf(ss(1150,-250,y),.95f));F dx=x-610,dy=y-560,r=sqrtf(dx*dx+dy*dy);
 k=ad(k,mu(v(1.f,.80f,.48f),.62f*expf(-r*r/(2*215.f*215.f))+.16f*expf(-r/400)));k=ad(k,mu(v(1.f,.95f,.80f),1.6f/(1+expf((r-122)/15.f))));
 F hz=1330,b=ss(hz-26,hz+30,y);if(b>0){F d=cl((y-hz)/590,0,1);V s=mv(v(.80f,.76f,.76f),v(.045f,.20f,.62f),powf(d,.50f));F w=100+190*d;F gl=expf(-dx*dx/(2*w*w));s=ad(s,mu(v(1.f,.80f,.50f),.50f*gl*(1-.62f*d)));int X=cl(x,0,W-1),Y=cl(y,0,H-1);s=ad(s,mu(v(1.f,.90f,.68f),GL[Y*W+X]));k=mv(k,s,b);}
 return k;}
// cloth height at (x,y): pleats of a fixed length of cloth, so they stand deeper when pushed together; no two are the same width
#define LP 285.f
static F amp(F E){F s=E/N;return fminf(sqrtf(fmaxf(LP*LP-s*s,900))/4.4f,.225f*s);}
static F fold(F x,F y,F E){F u=x/E,yy=y/H,q=u*N;F s=E/N;
 q+=mx(.20f,.13f,ss(110,60,s))*sinf(u*9.1f+1.0f+yy*.55f)+.10f*sinf(u*21.f+.4f-yy*.9f)*yy;
 F a=6.2831853f*q;F id=u*N;F m=1+.22f*sinf(id*1.7f+.5f)+.10f*sinf(id*3.9f+yy*2.f);
 a+=.38f*sinf(yy*4.1f+id*1.9f)+.10f*(.3f+yy)*sinf(2*PH-yy*2.6f+id*.8f);F c=sinf(a+.30f*sinf(a));/* full on one side, pinched on the other, like hung cloth */c+=.34f*yy*sinf(a*.5f+1.3f+yy*2.6f);
 F dr=sinf(x*.0105f+y*.0040f+1.f)*2.6f+sinf(x*.0165f-y*.0052f)*1.5f;
 F w3=ss(110,60,s);c=mx(c,sinf(a)*1.05f,w3);return amp(E)*mx(m,1.12f,w3)*(1.06f-.20f*yy)*c+dr*ss(60,140,s);}
static V satin(F x,F y,F E,F*al){
 F e=2.0f;F z=fold(x,y,E),zx=(fold(x+e,y,E)-fold(x-e,y,E))/(2*e),zy=(fold(x,y+8,E)-fold(x,y-8,E))/16;F k=1/sqrtf(1+zx*zx+zy*zy);V n=v(-zx*k,-zy*k,k);
 F hz=cl(z/amp(E),-1.3f,1.3f),yy=y/H;
 F dx=x-610,dy=y-560,g=expf(-(dx*dx+dy*dy)/(2*400.f*400.f));
 /* light through the cloth: thicker where the cloth turns away, and thicker is more orange, never greener */
 F p=.42f+.40f/fmaxf(k,.24f)+.16f*(1-hz);V tr=v(expf(-.10f*p),expf(-.70f*p),expf(-3.1f*p));
 F g2=expf(-(dx*dx+dy*dy)/(2*165.f*165.f));V bk=ad(ad(v(.92f,.74f,.34f),mu(v(1.f,.94f,.80f),.62f*g)),mu(v(1.f,.98f,1.6f),.95f*g2));V c=ml(bk,tr);
 F tight=ss(170,70,E/N);c=mu(c,mx(.86f,.80f,tight)+mx(.12f,.24f,tight)*hz);
 F df=fmaxf(n.x*-.55f+n.y*-.30f+n.z*.78f,0);c=ad(c,mu(v(1.f,.58f,.055f),.34f*df*df));
 F h1=n.x+.40f,h2=n.x-.46f;F sp=expf(-h1*h1/.115f)*.27f+expf(-h2*h2/.050f)*.08f;c=ad(c,mu(v(1.f,.86f,.42f),sp*(1.05f-.30f*yy)*(1-.45f*tight)));
 return c;}
static F B[W*H*3];static unsigned char*TX;
static F pill(F x,F y,F hx,F r){F a=fabsf(x)-(hx-r);a=a<0?0:a;return sqrtf(a*a+y*y)-r;}
static F tm(F x){x=x<0?0:x;x=x<.70f?x:.70f+.30f*(1-expf(-(x-.70f)/.30f));return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
#define CY 960
static V sw(F x,F y,V c,F K){/* the switch, drawn over the scene */
 F X=x-540,Y=y-CY;F d=pill(X,Y,330,158);
 F sh=pill(X-10,Y-46,322,150);c=mu(c,1-.46f*ss(70,-70,sh));F s2=pill(X-3,Y-12,330,158);c=mu(c,1-.34f*ss(22,-14,s2));
 if(d<1.0f){/* body: white, soft round edge */F b=cl(1+d/46,0,1);F gx=0,gy=0;{F a=fabsf(X)-172;a=a<0?0:a;F l=sqrtf(a*a+Y*Y)+1e-3f;gx=(X<0?-a:a)/l;gy=Y/l;}F t=b*b*.92f;F nz=sqrtf(1-t*t*.98f);F nx=gx*t,ny=gy*t;F li=.60f+.44f*(-.40f*nx-.62f*ny+.68f*nz);V bd=mu(v(.96f,.95f,.93f),li*.99f);F rim=ss(.70f,.98f,b)*fmaxf(-ny,0);bd=ad(bd,mu(v(1,.98f,.92f),.25f*rim));bd=ad(bd,mu(v(.55f,.36f,.06f),.20f*fmaxf(ny,0)*b*K));bd=ad(bd,mu(v(.10f,.22f,.42f),.20f*fmaxf(ny,0)*b*(1-K)));c=mv(c,bd,ss(1,-1,d));}
 F g=pill(X,Y,284,112);if(g<1.5f){/* the slot */V on=v(.030f,.085f,.42f),of=v(.50f,.56f,.64f);F kx=mx(-172,172,K);V tc=mv(of,on,mx(ss(kx+30,kx-30,X)*ss(.02f,.22f,K),1,ss(.80f,.98f,K)));F in=pill(X-6,Y-22,284,112);F q=ss(-52,4,in);tc=mu(tc,1-.58f*q);F lo=ss(-10,0,g)*ss(20,112,Y);tc=ad(tc,mu(v(1,1,1),.16f*lo));c=mv(c,tc,ss(1,-1,g));
 }
 {F kx=mx(-172,172,K);F dx=X-kx,r=sqrtf(dx*dx+Y*Y);F s=sqrtf((dx-6)*(dx-6)+(Y-30)*(Y-30))-92;if(g<0)c=mu(c,1-.55f*ss(34,-34,s));
  F R=98;if(r<R+1){F b=cl(1-(R-r)/40,0,1),t=b*b*.93f;F gx=dx/(r+1e-3f),gy=Y/(r+1e-3f);F nx=gx*t,ny=gy*t,nz=sqrtf(1-t*t);F li=.62f+.42f*(-.42f*nx-.62f*ny+.66f*nz);V k=mu(v(1.f,.985f,.96f),li*1.03f);F di=cl(1-r/58,0,1);k=mu(k,1-.05f*ss(0,.12f,di)*(1+Y/58*-.8f));F rr=ss(.6f,.98f,b);k=ad(k,mu(v(1,1,1),.28f*rr*fmaxf(-ny*.8f-nx*.4f,0)));k=ad(k,mu(v(.05f,.12f,.5f),.35f*rr*fmaxf(ny,0)));c=mv(c,k,ss(R+1,R-1,r));}}
 return c;}
static void add(F t,int sp){PH=t*6.2831853f/T;glints();for(int y=0;y<H;y++)EY[y]=mx(345,1180,cloth(t,(y+.5f)/H));F K=knob(t);
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<sp*sp;q++){F X=x+(q%sp+.5f)/sp,Y=y+(q/sp+.5f)/sp;F E=EY[y]+9*sinf(Y*.0048f+1)*ss(1200,900,EY[y])+5*sinf(Y*.011f)*ss(1200,900,EY[y]);
  V c=view(X,Y);F d=X-E;/* the cloth throws a soft shade beside its edge */c=mu(c,1-.20f*expf(-fmaxf(d,0)/40));if(d<1){V k=satin(X,Y,E,0);F hm=ss(-30,-26,d);k=mu(k,1-.13f*hm);F ed=ss(-8,0,d);k=mu(k,1-.25f*ed);c=mv(c,k,ss(.7f,-.7f,d));}
  c=sw(X,Y,c,K);s=ad(s,c);}F*p=B+(y*W+x)*3;F w=1.f/(sp*sp);p[0]+=s.x*w;p[1]+=s.y*w;p[2]+=s.z*w;}}
static void render(F t,unsigned char*o,int fi,int bl){memset(B,0,sizeof B);F m=fabsf(knob(t+.02f)-knob(t-.02f))+fabsf(cloth(t+.02f,.5f)-cloth(t-.02f,.5f));int n=bl&&m>2e-4f?10:1;for(int b=0;b<n;b++)add(t+(n>1?((b+.5f)/n-.5f)*.85f/30:0),n>1?1:2);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F q=0;if(y>=1210&&y<1340)q=TX[(y-1210)*W+x]/255.f;for(int k=0;k<3;k++){F z=tm(B[(y*W+x)*3+k]/n);static const F ink[3]={.045f,.10f,.34f};z=mx(z,ink[k],q);z+=(hs(x+k*7+fi*13,y)-.5f)/140;o[(y*W+x)*3+k]=cl(z*255+.5f,0,255);}}}
int main(int c,char**g){FILE*f=fopen("tx.raw","rb");TX=malloc(W*130);if(!f||fread(TX,1,W*130,f)<1)return 1;unsigned char*o=malloc(W*H*3);
 if(atof(g[1])<0){int n=(int)(T*30+.5f);for(int i=0;i<n;i++){render(i/30.f,o,i,1);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){render(atof(g[i]),o,i,1);fwrite(o,1,W*H*3,stdout);}}
