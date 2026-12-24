#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define W 1080
#define H 1920
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){V a={x,y,z};return a;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V norm(V a){return mul(a,1/sqrtf(dot(a,a)));}
static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float x){return x<0?0:x>1?1:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float mix(float a,float b,float t){return a+(b-a)*t;}
static inline V mixv(V a,V b,float t){return v(mix(a.x,b.x,t),mix(a.y,b.y,t),mix(a.z,b.z,t));}
#define T 9.0f
#define TON 2.55f
#define TOFF 7.55f
typedef struct{float t,x,y,a;}Drop; Drop D[64];int nd;
static V F,R,U,Mo,Mu,Mv; static float foc=2050,camz=6; static float swx,swy;
static float amb[30][4],AX[32],AY[32],AP[32],AA[32],AR[32];
static V ray(float px,float py){return norm(add(F,add(mul(R,(px-540)/foc),mul(U,(960-py)/foc))));}
static float knob(float t){ // 0..1 with a soft settle
  float a=cl((t-TON)/.55f),b=cl((t-TOFF)/.5f);
  float e=1-powf(1-a,3.2f),g=1-powf(1-b,3.2f);return e-g;}
static float gt; static Drop A[64];static int na;
static void prep(float t){gt=t;na=0;for(int i=0;i<30;i++){AX[i]=amb[i][0];AY[i]=amb[i][1];AP[i]=amb[i][2]*t;AA[i]=amb[i][3];AR[i]=i<9?.06f:.003f;}for(int i=0;i<nd;i++){float age=t-D[i].t;if(age<0)age+=T;if(age>3.4f)continue;A[na]=D[i];A[na].t=age;na++;}}
static inline float hsh(int x,int y){unsigned h=x*374761393u+y*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffff)/65535.f;}
static float vn(float x,float y){int i=floorf(x),j=floorf(y);float u=x-i,w=y-j;u=u*u*(3-2*u);w=w*w*(3-2*w);return mix(mix(hsh(i,j),hsh(i+1,j),u),mix(hsh(i,j+1),hsh(i+1,j+1),u),w);}
static float fbm(float x,float y){return .5f*vn(x,y)+.27f*vn(x*2.1f+7,y*2.1f+3)+.15f*vn(x*4.3f+1,y*4.3f+9)+.08f*vn(x*8.9f,y*8.9f);}
static float ST[40][4];
static V sky(V d){
  float e=cl(d.z); // elevation
  V hor=v(.105f,.205f,.250f),mid=v(.014f,.046f,.066f),zen=v(.0015f,.0065f,.0115f);
  V c=mixv(hor,mid,ss(.30f,.68f,e));c=mixv(c,zen,ss(.62f,.98f,e));
  float md=dot(d,Mo);if(md<=0)return c;
  float x=dot(d,Mu)/md,y=dot(d,Mv)/md; // radians-ish
  float r=.082f; float px=1.f/foc;
  float d1=sqrtf(x*x+y*y)-r; float x2=x-r*.50f,y2=y-r*.34f; float d2=sqrtf(x2*x2+y2*y2)-r*.96f;
  float in=1-ss(-px,px,d1),cut=ss(-px,px*2,d2);
  float m=in*cut; float dist=fmaxf(fmaxf(d1,-d2),0);
  float len=sqrtf(x*x+y*y)+1e-5f; float dir=.5f+.5f*(-.82f*x+.57f*y)/(len+.03f); 
  float g=(.36f*expf(-dist/.020f))*dir*dir;
  float tex=1; if(m>0){float f=fbm(x*52+20,y*52+11);tex=mix(.74f,1.06f,ss(.30f,.62f,f))*(.97f+.06f*vn(x*420,y*420))*mix(.42f,1.f,ss(0,r*.42f,d2))*mix(.80f,1.f,ss(0,r*.30f,-d1));}
  c=add(c,mul(v(1,.80f,.56f),g*.40f)); c=add(c,mul(v(.075f,.095f,.085f),expf(-len*len/(.026f))*(.45f+.55f*dir)));
  float sv=ss(TON+1.7f,TON+3.0f,gt)*(1-ss(TOFF+.1f,TOFF+.45f,gt)); if(m<=0&&sv>0)for(int i=0;i<34;i++){float a=x-ST[i][0],b=y-ST[i][1],q=(a*a+b*b)/(px*px*ST[i][3]);if(q<9)c=add(c,mul(v(.85f,.95f,1.f),sv*ST[i][2]*expf(-q)));}
  return mixv(c,mul(v(1.75f,1.50f,1.13f),tex),m);
}
static V water(float px,float py){
  V d=ray(px,py); float s=camz/-d.z; float x=d.x*s,y=d.y*s; float hx=0,hy=0;
  float rs=sqrtf((x-swx)*(x-swx)+(y-swy)*(y-swy));
  float calm=1; if(gt>TON&&gt<TOFF+.25f)calm=1-ss(0,1.25f,gt-TON-.12f-rs/4.2f);
  float am=gt<TOFF?calm:ss(TOFF+.2f,T,gt); 
  for(int i=0;i<32;i++){float c=cosf(AX[i]*x+AY[i]*y+AP[i])*AA[i]*(am+(1-am)*AR[i]);hx+=c*AX[i];hy+=c*AY[i];}
  for(int i=0;i<na;i++){float dx=x-A[i].x,dy=y-A[i].y,r=sqrtf(dx*dx+dy*dy)+1e-4f,a=A[i].t; float c=1.25f,q=r-c*a; float w=.16f+.10f*a; if(fabsf(q)>3*w)continue;
    float k=21-3.2f*a; float env=expf(-q*q/(w*w)); float amp=A[i].a*expf(-a*.85f)*ss(0,.10f,a)/sqrtf(.35f+r);
    float born=D[0].t; (void)born; float m=(gt<TOFF)?calm:1; if(gt-a>TOFF)m=1;
    float dh=amp*m*env*(-k*sinf(k*q)-2*q/(w*w)*cosf(k*q)); hx+=dh*dx/r; hy+=dh*dy/r;}
  V n=norm(v(-hx,-hy,1)); float dn=dot(d,n); V rf=add(d,mul(n,-2*dn)); if(rf.z<.02f)rf.z=.02f; rf=norm(rf);
  float fr=.30f+.70f*powf(1-cl(-dn),3.0f);
  V c=sky(rf); float hi=c.x>.6f?1:fr/.62f; // the moon keeps its strength
  c=mul(c,mix(fr/.55f,1,hi>1?1:cl(c.x*1.2f)));
  c=add(c,v(.0012f,.0060f,.0085f)); return c;
}
static float pill(float x,float y,float hw,float r){float a=fabsf(x)-(hw-r);if(a<0)a=0;return sqrtf(a*a+y*y)-r;}
#define SX 540.f
#define SY 1180.f
#define HW 236.f
#define PR 116.f
static float on_;
static inline float spec(float nx,float ny,float nz,float lx,float ly,float lz,float p){float q=nx*lx+ny*ly+nz*lz;return q>0?powf(q,p):0;}
static V scene(float px,float py){
  float x=px-SX,y=py-SY,d=pill(x,y,HW,PR),on=on_;
  float tap=fmaxf(ss(TON-.22f,TON-.04f,gt)*(1-ss(TON,TON+.35f,gt)),ss(TOFF-.22f,TOFF-.04f,gt)*(1-ss(TOFF,TOFF+.3f,gt)));
  float kcx=mix(-(HW-PR),HW-PR,on),kr=94-5*tap,lit=ss(.2f,1,on);
  V warm=v(.86f,.89f,.70f);
  if(d>1.f){V c=water(px,py);float sh=.50f*expf(-fmaxf(pill(x,y-34,HW-6,PR-6),0)/46.f);c=mul(c,1-sh);
    float kd=sqrtf((x-kcx)*(x-kcx)+(y-10)*(y-10));c=add(c,mul(warm,lit*.050f*expf(-fmaxf(kd-kr,0)/85.f)));
    c=add(c,mul(warm,lit*.045f*expf(-powf((x-kcx)/95,2)-powf((y-PR-22)/13,2))));
    return c;}
  float e=1,gx=pill(x+e,y,HW,PR)-pill(x-e,y,HW,PR),gy=pill(x,y+e,HW,PR)-pill(x,y-e,HW,PR),gl=sqrtf(gx*gx+gy*gy)+1e-5f;gx/=gl;gy/=gl;
  float t=cl(-d/40.f),til=powf(1-t,1.7f)*.93f,nz=sqrtf(1-til*til),nx=gx*til,ny=gy*til; // rounded edge of thick glass
  float bend=til*til*88; V g;
  if(bend>.5f){V a=water(px-gx*bend*.93f,py-gy*bend*.93f),b=water(px-gx*bend,py-gy*bend),c=water(px-gx*bend*1.08f,py-gy*bend*1.08f);g=v(a.x,b.y,c.z);}else g=water(px,py);
  g=mul(g,.70f); g=add(g,mul(v(.010f,.021f,.027f),1+.9f*cl(-y/PR)));
  g=mul(g,1-.34f*expf(-fmaxf(-pill(x,y-13,HW,PR),0)/15.f)*cl(-gy*1.2f+.25f));             // inner shadow under the top lip
  float fr=powf(1-nz,2.2f); g=add(g,mul(v(.16f,.22f,.25f),fr*(.35f+.65f*cl(-ny*.9f+.35f))));    // sky caught by the edge
  float k1=spec(nx,ny,nz,-.40f,-.72f,.565f,26),k2=spec(nx,ny,nz,.42f,.66f,.622f,34),k3=spec(nx,ny,nz,.05f,-.86f,.507f,60);
  g=add(g,mul(v(1.f,.94f,.84f),.62f*k1+.30f*k3)); g=add(g,mul(v(1.f,.92f,.80f),.34f*k2));
  float rim=expf(-powf((d+1.6f)/1.2f,2)); g=add(g,mul(v(.95f,.92f,.86f),rim*(.05f+.40f*powf(cl(-(gx*.45f+gy*.89f)),2)+.14f*powf(cl(gx*.45f+gy*.89f),2))));
  float il=expf(-powf((d+15.f)/1.5f,2)); g=add(g,mul(v(.9f,.95f,1.f),il*(.05f*cl(-gy)+.10f*cl(gy*.8f+gx*.4f))));
  // knob: a polished moonstone
  float st=1+.10f*sinf(3.14159f*on)*(on>0&&on<1),kx=(x-kcx)/st,ky=y,kl=sqrtf(kx*kx+ky*ky),kd=kl-kr;
  g=mul(g,1-.62f*expf(-fmaxf(sqrtf(kx*kx+(ky-16)*(ky-16))-kr+4,0)/15.f));
  g=add(g,mul(warm,lit*(.16f*expf(-fmaxf(kd,0)/26.f)+.05f*expf(-fmaxf(kd,0)/90.f))));
  float ka=1-ss(-.8f,.8f,kd);
  if(ka>0){float q=cl(kl/kr),tl=powf(q,2.6f)*.96f,z=sqrtf(1-tl*tl),ux=kl>0?kx/kl*tl:0,uy=kl>0?ky/kl*tl:0;
    float df=cl(.70f*z-.62f*uy-.30f*ux); float vein=fbm(kx/46+9,ky/46+(kx/80)+4);
    V cold=v(.095f,.150f,.178f),hot=v(.90f,.74f,.52f); V k=mul(mixv(cold,hot,lit),.34f+.78f*df);
    k=mul(k,mix(.87f,1.10f,ss(.25f,.72f,vein)));
    k=add(k,mul(v(1.f,.92f,.80f),lit*.42f*expf(-q*q*2.1f)));                       // light from inside
    k=add(k,mul(mixv(v(.20f,.32f,.38f),v(.95f,.62f,.32f),lit),.38f*powf(q,5)*cl(.35f+uy)));  // bounce on the lower edge
    float f=powf(1-z,2.5f);k=add(k,mul(v(.55f,.66f,.70f),f*cl(-uy+.2f)*.55f));
    float hx=(kx+kr*.26f)/(kr*.40f),hy=(ky+kr*.60f)/(kr*.17f);float hh=1-ss(.45f,1.25f,sqrtf(hx*hx+hy*hy));k=add(k,mul(v(1,.97f,.92f),hh*mix(.17f,.42f,lit)));
    k=add(k,mul(v(1,.95f,.88f),.55f*spec(ux,uy,z,.36f,.70f,.617f,70)*mix(.35f,1,lit)));
    g=mixv(g,k,ka);}
  float a=1-ss(-.8f,.8f,d); if(a<1){V c=mul(water(px,py),.55f);return mixv(c,g,a);} return g;
}
static float FD[64][3];static int nf;
static float fall(float x,float y){float a=0;for(int i=0;i<nf;i++){float dx=x-FD[i][0],y1=FD[i][1],y0=y1-FD[i][2];if(fabsf(dx)>6||y<y0||y>y1)continue;float u=(y-y0)/(y1-y0);a+=.55f*u*u*expf(-dx*dx/2.6f);}return a;}
static float tm(float x){x=x<0?0:x; x=x<.55f?x:.55f+.45f*(1-expf(-(x-.55f)/.45f)); return powf(x,1/2.2f);}
int main(int c,char**a){
  int scale=atoi(a[1]); int spp=atoi(a[2]); int n=c-3; float*ts;float mode=atof(a[3]);
  if(mode<0){n=(int)(T*30);ts=malloc(n*4);for(int i=0;i<n;i++)ts[i]=i/30.f;}else{ts=malloc(n*4);for(int i=0;i<n;i++)ts[i]=atof(a[3+i]);}
  float pitch=50*M_PI/180;F=v(0,cosf(pitch),-sinf(pitch));R=v(1,0,0);U=cross(R,F);
  V q=ray(540,610);Mo=norm(v(q.x,q.y,-q.z)); Mu=norm(cross(Mo,v(0,0,1)));Mv=cross(Mu,Mo); // picture right, picture up is mirrored
  Mv=mul(Mv,1); V s=ray(SX,SY);float k=camz/-s.z;swx=s.x*k;swy=s.y*k;
  srand(7);for(int i=0;i<30;i++){float an=rand()/(float)RAND_MAX*6.283f,kk=2.2f*powf(1.085f,i)*(1+.2f*(rand()/(float)RAND_MAX));amb[i][0]=kk*cosf(an);amb[i][1]=kk*sinf(an);amb[i][2]=roundf(sqrtf(9.8f*kk)*.55f*T/6.2832f)*6.2832f/T;amb[i][3]=.034f/(kk*sqrtf(30));}
  float P[][4]={{7.80,540,600,1.25},{8.12,215,960,.9},{8.42,840,760,1.},{8.75,420,330,1.1},{0.10,700,1500,.9},{0.40,250,620,1.1},{0.75,620,470,1.2},{1.10,900,1120,.9},{1.38,380,760,1.1},{1.70,760,300,1.2},{1.98,560,650,1.2},{2.2,180,1450,.8}};
  nd=12;for(int i=0;i<nd;i++){V d=ray(P[i][1],P[i][2]);float z=camz/-d.z;D[i].t=P[i][0];D[i].x=d.x*z;D[i].y=d.y*z;D[i].a=P[i][3]*.0125f;}
  unsigned char*tx[3];char*nm[]={"title.raw","off.raw","on.raw"};for(int i=0;i<3;i++){tx[i]=malloc(W*H);FILE*f=fopen(nm[i],"rb");if(fread(tx[i],1,W*H,f)!=W*H)return 1;fclose(f);}
  int w=W/scale,h=H/scale;float*B=malloc(w*h*12);int bw=w/4,bh=h/4;float*G=malloc(bw*bh*12),*G2=malloc(bw*bh*12);unsigned int seed=11;for(int i=0;i<34;i++){float u=(rand()/(float)RAND_MAX-.5f)*.50f,w_=rand()/(float)RAND_MAX*.36f-.13f;ST[i][0]=u;ST[i][1]=w_;ST[i][2]=.10f+.34f*powf(rand()/(float)RAND_MAX,3);ST[i][3]=1.1f+1.4f*(rand()/(float)RAND_MAX);if(u*u+w_*w_<.016f)ST[i][2]=0;}(void)seed;unsigned char*o=malloc(w*h*3);
  for(int fi=0;fi<n;fi++){prep(ts[fi]);float t=ts[fi];on_=knob(t);nf=0;for(int i=0;i<nd;i++){float ag=t-D[i].t;if(ag>1)ag-=T;if(ag<0&&ag>-.17f){float up=-ag*3000;FD[nf][0]=P[i][1];FD[nf][1]=P[i][2]-up;FD[nf][2]=95;nf++;}}float toOn=ss(TON+.25f,TON+.7f,t)*(1-ss(TOFF+.05f,TOFF+.4f,t));float offA=cl(1-2*toOn),onA=cl(2*toOn-1);
   #pragma omp parallel for schedule(dynamic,8)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float r=0,g=0,b=0;for(int s=0;s<spp*spp;s++){float X_=(i+((s%spp)+.5f)/spp)*scale,Y_=(j+((s/spp)+.5f)/spp)*scale;V q=scene(X_,Y_);if(nf){float a_=fall(X_,Y_);q=add(q,mul(v(.8f,.9f,.92f),a_));}r+=fminf(q.x,2.2f);g+=fminf(q.y,2.2f);b+=fminf(q.z,2.2f);}
     float N=spp*spp;float*q=B+(j*w+i)*3;q[0]=r/N;q[1]=g/N;q[2]=b/N;}
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int c=0;c<3;c++){float a=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)a+=fmaxf(B[((j*4+y)*w+i*4+x)*3+c]-.75f,0);G[(j*bw+i)*3+c]=a/16;}
   for(int p=0;p<3;p++){int R_=(p==2?22:7)/scale;if(R_<1)R_=1;
     #pragma omp parallel for
     for(int j=0;j<bh;j++)for(int c=0;c<3;c++){float a=0;for(int i=-R_;i<=R_;i++)a+=G[(j*bw+(i<0?0:i))*3+c];for(int i=0;i<bw;i++){G2[(j*bw+i)*3+c]=a/(2*R_+1);int u=i+R_+1,o_=i-R_;a+=G[(j*bw+(u>=bw?bw-1:u))*3+c]-G[(j*bw+(o_<0?0:o_))*3+c];}}
     #pragma omp parallel for
     for(int i=0;i<bw;i++)for(int c=0;c<3;c++){float a=0;for(int j=-R_;j<=R_;j++)a+=G2[((j<0?0:j)*bw+i)*3+c];for(int j=0;j<bh;j++){G[(j*bw+i)*3+c]=a/(2*R_+1);int u=j+R_+1,o_=j-R_;a+=G2[((u>=bh?bh-1:u)*bw+i)*3+c]-G2[((o_<0?0:o_)*bw+i)*3+c];}}}
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float*q=B+(j*w+i)*3;float fx=(i+.5f)/4-.5f,fy=(j+.5f)/4-.5f;fx=fx<0?0:fx>bw-1.001f?bw-1.001f:fx;fy=fy<0?0:fy>bh-1.001f?bh-1.001f:fy;int ix=fx,iy=fy;fx-=ix;fy-=iy;float bl[3];for(int c=0;c<3;c++){float*Z=G+(iy*bw+ix)*3+c;bl[c]=(Z[0]*(1-fx)+Z[3]*fx)*(1-fy)+(Z[bw*3]*(1-fx)+Z[bw*3+3]*fx)*fy;}
     float X=(i*scale-540.f)/540,Y=(j*scale-900.f)/960,vg=1-.26f*ss(.55f,1.45f,sqrtf(X*X*.8f+Y*Y));
     float r=tm((q[0]+.75f*bl[0])*vg),g=tm((q[1]+.72f*bl[1])*vg),b=tm((q[2]+.66f*bl[2])*vg);
     int I=j*scale*W+i*scale;float ta=tx[0][I]/255.f*.96f+0,sa=(tx[1][I]*offA+tx[2][I]*onA)/255.f*.72f;ta=cl(ta+sa);r=mix(r,.97f,ta);g=mix(g,.95f,ta);b=mix(b,.90f,ta);
     unsigned hs=(i*73856093u)^(j*19349663u)^(fi*83492791u);hs=(hs^(hs>>13))*1274126177u;float nz=((hs>>16)&255)/255.f-.5f;
     unsigned char*p=o+(j*w+i)*3;p[0]=cl(r+nz/170)*255+.5f;p[1]=cl(g+nz/170)*255+.5f;p[2]=cl(b+nz/170)*255+.5f;}
   fwrite(o,1,w*h*3,stdout);}
}
