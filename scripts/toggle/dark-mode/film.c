// Dark mode: a switch on a wall of small tiles. It flips, and the tiles turn over in a wave.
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
#define T 6.0f
#define PX 45.f
#define NX 15
#define NY 27
#define CXW 0.f
#define CYW 4.4f   /* the switch, in tiles above the middle */
#define HT .468f
#define RC .10f
#define TH .085f
typedef struct{V c,ax,ay,az;F a,l;int moving;}Tile;static Tile TL[2*NY+1][2*NX+1];
static F ON;/* switch 0 light 1 dark */
static F prog(F t,F r,F j){/* half turns done by a tile at distance r: 0..1 dark, 1..2 light again */F s=0;for(int k=-1;k<4;k++){F u=t+.52f-k*3.f-r/17.5f-j*.05f-.05f;F p=cl(u/.62f,0,1);F q=p<1?1-powf(1-p,2.4f)*cosf(p*4.1f):1;if(k==-1)q=1;s+=q-(k==-1?1:0);}return s;}
static V axis(F dx,F dy){/* a square lands on its own place only when turned about a side or a diagonal */F a=atan2f(dx,-dy);a=roundf(a/.78539816f)*.78539816f;return v(cosf(a),sinf(a),0);}
static void tiles(F t){for(int j=-NY;j<=NY;j++)for(int i=-NX;i<=NX;i++){Tile*q=&TL[j+NY][i+NX];F dx=i-CXW,dy=j-CYW,r=sqrtf(dx*dx+dy*dy)+1e-4f;F a=prog(t,r,hs(i+50,j+90));F ph=a*3.14159265f;V u=axis(dx,dy),w=u;F c=cosf(ph),s=sinf(ph);
  /* turn about u by ph */V X=v(1,0,0),Y=v(0,1,0),Z=v(0,0,1);
  #define RT(P) ad(ad(mu(P,c),mu(cr(u,P),s)),mu(u,dt(u,P)*(1-c)))
  q->ax=RT(X);q->ay=RT(Y);q->az=RT(Z);F l=fabsf(s);q->c=v(i,j,.30f*l+.012f*(hs(i,j)-.5f));q->a=a;q->l=l;q->moving=l>.002f;
  if(l<.02f){/* resting tiles are never perfectly even */F e1=(hs(i+7,j)-.5f)*.010f,e2=(hs(i,j+7)-.5f)*.010f;q->az=nr(ad(q->az,v(e1,e2,0)));}(void)w;}
 F s=0;for(int k=-1;k<4;k++){F u=(t+.58f-k*3.f)/.30f;F p=ss(0,1,u);s+=(k&1)?-p:p;}ON=s+1;/* starts from light */}
static int tile(V o,V d,int i,int j,F mt,F*tt,V*n,F*lx,F*ly,int*side){if(i<-NX||i>NX||j<-NY||j>NY)return 0;Tile*q=&TL[j+NY][i+NX];V p=ad(o,mu(q->c,-1));F ox=dt(p,q->ax),oy=dt(p,q->ay),oz=dt(p,q->az),dx=dt(d,q->ax),dy=dt(d,q->ay),dz=dt(d,q->az);F t0=-1e9f,t1=1e9f;int fz=0;
 if(fabsf(dz)>1e-6f){F a=(-TH-oz)/dz,b=(TH-oz)/dz;t0=fminf(a,b);t1=fmaxf(a,b);fz=dz<0?1:-1;}else if(fabsf(oz)>TH)return 0;
 F l2=sqrtf(dx*dx+dy*dy)+1e-7f;F t=fmaxf(t0,0);for(int k=0;k<14;k++){F x=fabsf(ox+dx*t)-HT+RC,y=fabsf(oy+dy*t)-HT+RC;F s=sqrtf(fmaxf(x,0)*fmaxf(x,0)+fmaxf(y,0)*fmaxf(y,0))+fminf(fmaxf(x,y),0)-RC;if(s<.0015f){if(t>=mt||t>t1)return 0;*tt=t;F X=ox+dx*t,Y=oy+dy*t;*lx=X;*ly=Y;
   if(k==0){*side=fz;V N=mu(q->az,fz);/* soft bevel */F b=ss(-.055f,0,s)*.75f;if(b>0){F gx,gy;if(x>0&&y>0){F g=sqrtf(x*x+y*y);gx=x/g;gy=y/g;}else if(x>y){gx=1;gy=0;}else{gx=0;gy=1;}gx*=X<0?-1:1;gy*=Y<0?-1:1;N=nr(ad(N,ad(mu(q->ax,gx*b),mu(q->ay,gy*b))));}*n=N;}
   else{*side=0;F gx,gy;if(x>0&&y>0){F g=sqrtf(x*x+y*y);gx=x/g;gy=y/g;}else if(x>y){gx=1;gy=0;}else{gx=0;gy=1;}gx*=X<0?-1:1;gy*=Y<0?-1:1;*n=ad(mu(q->ax,gx),mu(q->ay,gy));}
   return 1;}t+=s/l2;if(t>t1)return 0;}return 0;}
#define ZM .98f
static int wall(V o,V d,F*tt,V*n,F*lx,F*ly,int*side,int*ci,int*cj,int any){F ta,tb;if(d.z<0){ta=fmaxf((ZM-o.z)/d.z,0);tb=(-.62f-o.z)/d.z;}else{ta=0;tb=(ZM-o.z)/d.z;}if(tb<=0)return 0;F xa=o.x+d.x*ta,xb=o.x+d.x*tb,ya=o.y+d.y*ta,yb=o.y+d.y*tb;int i0=floorf(fminf(xa,xb)+.5f-.12f),i1=floorf(fmaxf(xa,xb)+.5f+.12f),j0=floorf(fminf(ya,yb)+.5f-.12f),j1=floorf(fmaxf(ya,yb)+.5f+.12f);F best=1e9f;int h=0;for(int j=j0;j<=j1;j++)for(int i=i0;i<=i1;i++){F t,x,y;V nn;int s;if(tile(o,d,i,j,best,&t,&nn,&x,&y,&s)){best=t;*n=nn;*lx=x;*ly=y;*side=s;*ci=i;*cj=j;h=1;if(any)return 1;}}*tt=best;return h;}
// ---- the switch: a thick pill, a dished track and a round knob
#define SL 3.0f
#define SR 2.75f
#define SZ 1.25f
static F stad(F x,F y,F l,F r){x=fabsf(x)-l;x=fmaxf(x,0);return sqrtf(x*x+y*y)-r;}
static F rnd(F a,F z,F h,F r){F b=fabsf(z)-h+r;a+=r;return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
static F KX;
static F sw(V p,int*m){F x=p.x-CXW,y=p.y-CYW,z=p.z-SZ;F b=rnd(stad(x,y,SL,SR),z,.62f,.30f);F tr=rnd(stad(x,y,SL,SR-.42f),z-.62f,.40f,.22f);b=fmaxf(b,-tr);F f=rnd(stad(x,y,SL,SR-.42f),z-.12f,.12f,.05f);F k=rnd(sqrtf((x-KX)*(x-KX)+y*y)-1.92f,z-.62f,.52f,.34f);/* shallow dish in the knob */F dd=sqrtf((x-KX)*(x-KX)+y*y+(z-7.65f)*(z-7.65f))-6.60f;k=fmaxf(k,-dd);*m=0;F r=b;if(f<r){r=f;*m=1;}if(k<r){r=k;*m=2;}return r;}
static int swhit(V o,V d,F*tt,int*m,int n){F t=0;if(o.z>SZ+1.3f){if(d.z>=0)return 0;t=(SZ+1.3f-o.z)/d.z;}for(int i=0;i<n;i++){V p=ad(o,mu(d,t));if((d.z<0&&p.z<SZ-.8f)||(d.z>=0&&p.z>SZ+1.4f))return 0;F s=sw(p,m);if(s<.003f){*tt=t;return 1;}t+=s;if(t>90)return 0;}return 0;}
static F swsh(V p,V l){F s=1,t=.05f;int m;for(int i=0;i<40&&t<9;i++){V q=ad(p,mu(l,t));if(q.z>SZ+1.4f)break;F a=sw(q,&m);s=fminf(s,.5f+.5f*a/(.16f*t));if(s<=0)return 0;t+=cl(a,.05f,.6f);}return s*s*(3-2*s);}
static F wsh(V p,V l){F t,x,y;V n;int s,i,j;return wall(p,l,&t,&n,&x,&y,&s,&i,&j,1)?0:1;}
static unsigned char*TX;/* 1200x300 Light, then Dark */
static F txt(int k,F x,F y){/* wall units, centre of the word */F X=x*PX+600,Y=150-y*PX;if(X<0||Y<0||X>=1199||Y>=299)return 0;int i=X,j=Y;F u=X-i,w=Y-j;unsigned char*m=TX+(k*300+j)*1200+i;return mx(mx(m[0],m[1],u),mx(m[1200],m[1201],u),w)/255.f;}
#define WY -10.0f
static V LD,LA;static F box(V d,V c,F a,F b,F s){F k=dt(d,c);if(k<=0)return 0;V u=nr(cr(c,v(0,0,1.0001f))),w=cr(c,u);F x=dt(d,u)/k,y=dt(d,w)/k;return ss(a+s,a-s,fabsf(x))*ss(b+s,b-s,fabsf(y));}
static V env(V d,F dk){V c=mv(v(.42f,.36f,.32f),v(.035f,.045f,.10f),dk);c=mu(c,.5f+.5f*cl(d.y*.6f+.5f,0,1));c=ad(c,mu(v(1.f,.95f,.88f),mx(3.6f,1.5f,dk)*box(d,LD,.42f,.42f,.40f)));V b=nr(v(.75f,-.35f,.55f));c=ad(c,mu(v(.55f,.70f,1.f),.7f*box(d,b,.14f,.7f,.14f)));return c;}
static V shade(V n,V d,V al,F gl,F sh,F ao,F dk){V R=ad(d,mu(n,-2*dt(d,n)));F co=fmaxf(-dt(n,d),0),f=gl*(.045f+.955f*powf(1-co,5));F l=fmaxf(dt(n,LD),0);V c=ml(al,ad(mu(v(1.f,.94f,.85f),2.15f*l*sh),mu(LA,ao*(.65f+.35f*n.z))));V e=env(R,dk);return ad(mu(c,1-f),mu(e,f*(.35f+.65f*sh)));}
static int NSUB=9;static F halt(int i,int b){F f=1,q=0;while(i){f/=b;q+=f*(i%b);i/=b;}return q;}
#define SHN 6
static F softsh(V q,V n,int k,F r1){/* an even, nearly noise-free disc of light */F s=0;for(int i=0;i<SHN;i++){int m=i*NSUB+k+1;F a=6.2831853f*(halt(m,2)+r1*.06f),r=.135f*sqrtf(halt(m,3));V L=nr(ad(LD,v(r*cosf(a),r*sinf(a),0)));if(dt(n,L)<=0)continue;s+=wsh(q,L);}return s/SHN;}
static F DK;/* how dark the room is */
static V trace(V o,V d,F r1,int kk){F tw,ts,lx,ly;V n;int sd,ci,cj,m;int hs_=swhit(o,d,&ts,&m,90);int h=wall(o,d,&tw,&n,&lx,&ly,&sd,&ci,&cj,0);V L=LD;
 if(hs_&&(!h||ts<tw)){V p=ad(o,mu(d,ts));F e=.004f;int q;V g=nr(v(sw(v(p.x+e,p.y,p.z),&q)-sw(v(p.x-e,p.y,p.z),&q),sw(v(p.x,p.y+e,p.z),&q)-sw(v(p.x,p.y-e,p.z),&q),sw(v(p.x,p.y,p.z+e),&q)-sw(v(p.x,p.y,p.z-e),&q)));F s=swsh(ad(p,mu(g,.03f)),L);V al=m==2?mv(v(.95f,.20f,.055f),v(.96f,.80f,.55f),ON):m==1?mv(v(.60f,.52f,.45f),v(.85f,.14f,.04f),ON):mv(v(.93f,.88f,.80f),v(.050f,.062f,.19f),ON);F ao=1;if(m==1)ao=.72f;V c=shade(g,d,al,m==2?1.2f:1.f,s,ao,DK);return c;}
 if(!h){return mv(v(.36f,.29f,.26f),v(.010f,.011f,.028f),DK);}
 V p=ad(o,mu(d,tw));V q=ad(p,mu(n,.012f));F s=softsh(q,n,kk,r1)*swsh(q,L);V al;F gl;V em=v(0,0,0);
 if(sd==0){F k=ss(.03f,.35f,TL[cj+NY][ci+NX].l);al=mv(mv(v(.84f,.77f,.71f),v(.05f,.065f,.20f),DK),v(1.f,.17f,.035f),k);gl=.7f;em=mv(mu(mv(v(.46f,.40f,.37f),v(.006f,.008f,.03f),DK),.55f),mu(v(1.f,.15f,.025f),.45f),k);}
 else{int dark=sd<0;/* the back, its picture mirrored so that it reads right once turned */Tile*t=&TL[cj+NY][ci+NX];F wx,wy;if(!dark){wx=ci+lx;wy=cj+ly;}else{/* place on the wall when fully turned about the tile's own axis */V U=axis(ci-CXW,cj-CYW);F ux=U.x,uy=U.y;F k=lx*ux+ly*uy;wx=ci+2*k*ux-lx;wy=cj+2*k*uy-ly;}(void)t;F w=txt(dark,wx,wy-WY);F va=.96f+.08f*hs(ci+3,cj+5);if(dark){al=mu(v(.012f,.020f,.095f),va);al=mv(al,v(.90f,.86f,.78f),w);gl=1.15f;}else{al=mu(v(.84f,.765f,.67f),va);al=mv(al,v(.003f,.009f,.075f),w);gl=.8f-.68f*w;}}
 F ao=ss(-.75f,.30f,p.z)*.55f+.45f;F sx=stad(p.x-CXW,p.y-CYW,SL,SR);ao*=1-.45f*expf(-fmaxf(sx,0)/1.1f);
 return ad(shade(n,d,al,gl,s,ao,DK),em);}
static F B[W*H*3],G1[270*480*3],G2[270*480*3];
static F tm(F x){x=x<0?0:x;x=x<.62f?x:.62f+.38f*(1-expf(-(x-.62f)/.38f));return x<=.0031308f?12.92f*x:1.055f*powf(x,1/2.4f)-.055f;}
static void render(F t,unsigned char*o,int fi,int sp){NSUB=sp*sp;tiles(t);KX=mx(-SL,SL,ON);{F a=0;int c=0;for(int j=-20;j<=20;j++)for(int i=-12;i<=12;i++){F p=TL[j+NY][i+NX].a;a+=.5f-.5f*cosf(p*3.14159265f);c++;}DK=a/c;}
 LD=nr(v(-.52f,.62f,.62f));LA=mv(v(.36f,.33f,.36f),v(.20f,.24f,.42f),DK);
 V CO=v(5.5f,-17.f,57.f),at=v(0,0,0),CF=nr(ad(at,mu(CO,-1))),CR=nr(cr(CF,v(0,1,0))),CU=cr(CR,CF);F FO=PX*sqrtf(dt(CO,CO))*1.02f;
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V s=v(0,0,0);for(int q=0;q<sp*sp;q++){F X=x+(q%sp+.5f)/sp,Y=y+(q/sp+.5f)/sp;V c=trace(CO,nr(ad(CF,ad(mu(CR,(X-540)/FO),mu(CU,-(Y-960)/FO)))),hs(x,y),q);c.x=fminf(c.x,3);c.y=fminf(c.y,3);c.z=fminf(c.z,3);s=ad(s,c);}F*p=B+(y*W+x)*3;p[0]=s.x/(sp*sp);p[1]=s.y/(sp*sp);p[2]=s.z/(sp*sp);}
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F s=0;for(int b=0;b<4;b++)for(int a=0;a<4;a++)s+=fmaxf(B[((j*4+b)*W+i*4+a)*3+k]-.95f,0);G1[(j*270+i)*3+k]=fminf(s/16,1.5f);}
 for(int ps=0;ps<2;ps++){F*s=ps?G2:G1,*d=ps?G1:G2;
 #pragma omp parallel for
 for(int j=0;j<480;j++)for(int i=0;i<270;i++)for(int k=0;k<3;k++){F q=0,w=0;for(int r=-15;r<=15;r++){int a=ps?i:i+r,b=ps?j+r:j;if(a<0||b<0||a>=270||b>=480)continue;F g=expf(-r*r/50.f);q+=g*s[(b*270+a)*3+k];w+=g;}d[(j*270+i)*3+k]=q/w;}}
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F X=cl((x+.5f)/4-.5f,0,268.9f),Y=cl((y+.5f)/4-.5f,0,478.9f);int i=X,j=Y;F u=X-i,w=Y-j;F vg=1-.22f*((x-540.f)*(x-540.f)/1.1e6f+(y-860.f)*(y-860.f)/2.4e6f);for(int k=0;k<3;k++){F*g=G1+(j*270+i)*3+k;F b=mx(mx(g[0],g[3],u),mx(g[810],g[813],u),w);F z=tm(B[(y*W+x)*3+k]*vg+b*.6f);z+=(hs(x+k*7+fi*13,y)-.5f)/140;o[(y*W+x)*3+k]=cl(z*255+.5f,0,255);}}
}
int main(int c,char**g){FILE*f=fopen("tx.raw","rb");TX=malloc(1200*600);if(!f||fread(TX,1,1200*600,f)<1)return 1;unsigned char*o=malloc(W*H*3);if(atof(g[1])<0){int n=(int)(T*30+.5f);for(int i=0;i<n;i++){if((i>=52&&i<64)||(i>=142&&i<154))continue;/* shorter rests: the wall stands still here */render(i/30.f,o,i,3);fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){render(atof(g[i]),o,i,3);fwrite(o,1,W*H*3,stdout);}}
