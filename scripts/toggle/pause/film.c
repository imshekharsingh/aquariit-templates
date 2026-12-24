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
static inline float hsh(int x,int y){unsigned h=x*374761393u+y*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffff)/65535.f;}
static float vn(float x,float y){int i=floorf(x),j=floorf(y);float u=x-i,w=y-j;u=u*u*(3-2*u);w=w*w*(3-2*w);return mix(mix(hsh(i,j),hsh(i+1,j),u),mix(hsh(i,j+1),hsh(i+1,j+1),u),w);}
static float fbm(float x,float y){return .5f*vn(x,y)+.27f*vn(x*2.1f+7,y*2.1f+3)+.15f*vn(x*4.3f+1,y*4.3f+9)+.08f*vn(x*8.9f,y*8.9f);}

static float LV=1,TAPA=0,GM=0;static float*B,*C2,*GL;static int w,h,sc;static float PA;static int MODE; // PA 0 playing .. 1 paused
static const float BX=540,BY=800,BR=262;
static V HOT,PAL,DK; 
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static V bg(float x,float y){float dx=x-BX,dy=y-BY,r=sqrtf(dx*dx+dy*dy);float L=LV;V c=mixv(mul(DK,1.6f),mul(DK,.25f),ss(100,1700,y+.25f*fabsf(dx)));
  c=add(c,mul(HOT,L*(.085f*expf(-r/190.f)+.005f*expf(-r/600.f))));
  c=add(c,mul(PAL,.026f*ss(1300,-200,y)*expf(-powf((x-220-.22f*y)/330,2))));return c;}
// light a drop can see: the wall behind, the button, two tall soft lights and a sky panel
static V env(V p,V d){V c=v(0,0,0);float L=LV;
  if(d.z<-.02f){float t=(-620-p.z)/d.z;float x=p.x+d.x*t,y=p.y+d.y*t;c=bg(x,y);if(p.z>0){t=-p.z/d.z;x=p.x+d.x*t-BX;y=p.y+d.y*t-BY;float r=sqrtf(x*x+y*y);if(r<BR+16)c=mul(HOT,L*(.10f+1.9f*expf(-powf((r-BR)/20,2))+.65f*expf(-r*r/9000.f)));}}
  float a=atan2f(d.x,-d.z),e=d.y;c=add(c,mul(PAL,.75f*(ss(.62f,.72f,a)-ss(.98f,1.10f,a))*(ss(-.85f,-.6f,e)-ss(.25f,.6f,e))));c=add(c,mul(mixv(PAL,HOT,.6f),.30f*(ss(-1.30f,-1.15f,a)-ss(-.95f,-.85f,a))*(ss(-.5f,-.3f,e)-ss(.4f,.7f,e))));
  c=add(c,mul(PAL,.95f*powf(ss(.05f,1.f,-d.y),1.5f)));{float q=(p.x-BX)*(p.x-BX)+(p.y-BY)*(p.y-BY);V tb=norm(v(BX-p.x,BY-p.y,-p.z-60));c=add(c,mul(HOT,L*1.5f*expf(-sqrtf(q)/420)*powf(cl(.5f+.5f*dot(d,tb)),7)));}return c;}
static V refr(V d,V n,float eta){float c=-dot(n,d),k=1-eta*eta*(1-c*c);if(k<0)return add(d,mul(n,2*c));return norm(add(mul(d,eta),mul(n,eta*c-sqrtf(k))));}
static V drop(V p,float x,float y){float z=sqrtf(fmaxf(0,1-x*x-y*y));V n=v(x,y,z),d=v(0,0,-1);V i=refr(d,n,1/1.33f);float t=-2*dot(i,n);V q=add(n,mul(i,t));V o=refr(i,mul(q,-1),1.33f);V c=env(p,o);
  float F=.02f+.45f*powf(1-z,5);V rf=add(d,mul(n,2*z));V e=env(p,rf);c=add(mul(c,(1-F)*mix(.45f,1.1f,z)),mul(e,F));
  float s=dot(n,norm(v(-.38f,-.60f,.70f)));c=add(c,mul(v(1.f,.80f,.66f),2.4f*ss(.978f,.990f,s)));return c;}
typedef struct{float x,y,z,r,b,len,a,e;}Dr;typedef struct{float x,y,z,r,b,v,ph;int ex;}Fl;static Fl FR[2000];static int nf;static Dr D[3000];static int nd;
static float U(){return rand()/(float)RAND_MAX;}
static void paint(Dr*k){float X=k->x/sc,Y=k->y/sc,R=k->r/sc,b=k->b/sc,L=k->len/sc*.5f;int S=b>1.2f?(L>8?36:b*b*3.14f>160?160:b*b*3.14f<40?40:(int)(b*b*3.14f)):9;float E=R+b+1.5f;int y0=fmaxf(0,Y-E*1.3f-L),y1=fminf(h-1,Y+E*1.3f+L),x0=fmaxf(0,X-E*1.3f),x1=fminf(w-1,X+E*1.3f);V p=v(k->x,k->y,k->z);
  #pragma omp parallel for schedule(dynamic,2)
  for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++){V c=v(0,0,0);float a=0;for(int s=0;s<S;s++){float rr=sqrtf((s+.5f)/S)*fmaxf(b,.7f),an=s*2.39996f+hsh(i,j)*0;float dx=(i+.5f+rr*cosf(an)-X)/R,dy=j+.5f+rr*sinf(an)-Y;float m=1;if(L>0){float u_=cl(.5f+.5f*dy/(R+L));dy*=R/(R+L);m=ss(0,.75f,u_)*(1-ss(.93f,1.f,u_));m*=m*1.6f;m=mix(1,m,ss(R*1.5f,R*7.f,L));}dy/=R;dy*=k->e;dx/=k->e;if(dx*dx+dy*dy>=1)continue;V e=drop(p,dx,dy);c=add(c,mul(v(fminf(e.x,3),fminf(e.y,3),fminf(e.z,3)),m));a+=m;}
    if(a<=1e-4f)continue;float A=fminf(1,a/S)*k->a;c=mul(c,1/a);float*q=B+(j*w+i)*3;q[0]=mix(q[0],c.x,A);q[1]=mix(q[1],c.y,A);q[2]=mix(q[2],c.z,A);}}
static V tap(float*S,float x,float y){x=x/sc-.5f;y=y/sc-.5f;x=fminf(fmaxf(x,0),w-1.01f);y=fminf(fmaxf(y,0),h-1.01f);int i=x,j=y;x-=i;y-=j;float*a=S+(j*w+i)*3,*b=a+w*3;V r;r.x=mix(mix(a[0],a[3],x),mix(b[0],b[3],x),y);r.y=mix(mix(a[1],a[4],x),mix(b[1],b[4],x),y);r.z=mix(mix(a[2],a[5],x),mix(b[2],b[5],x),y);return r;}
static float bar(float x,float y,float hw,float hh,float r){float a=fabsf(x)-hw+r,b=fabsf(y)-hh+r;return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
static float tri(float x,float y){x-=6;float s=58,k=1.7320508f;float px=y,py=x; px=fabsf(px)-s;py=-(py)+0;py=py+0;float q;py=-py;/* points right */ py=-(x)+0; py=-py; {float X_=fabsf(y)-s,Y_=-x+0; Y_=Y_+s/k;Y_=-Y_;Y_=Y_*1;X_=fabsf(y)-s;Y_=x+s/k;if(X_+k*Y_>0){float a=(X_-k*Y_)*.5f,b=(-k*X_-Y_)*.5f;X_=a;Y_=b;}X_-=fminf(fmaxf(X_,-2*s),0);q=-sqrtf(X_*X_+Y_*Y_)*(Y_<0?-1:1);}(void)px;(void)py;return q-15;}
static float glyph(float x,float y){if(GM<.5f){float k=.80f*(1-.55f*ss(0,.5f,GM));x/=k;y/=k;return fminf(bar(x+33,y,17,62,10),bar(x-33,y,17,62,10))*k;}float k=.36f+.44f*ss(.5f,1,GM)+.05f*sinf(3.14159f*ss(.5f,1,GM));return tri(x/k,y/k)*k;}
static void button(float prog){memcpy(C2,B,w*h*12);float L=LV;
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<h;j++)for(int i=0;i<w;i++){float X=(i+.5f)*sc,Y=(j+.5f)*sc,x=(X-BX)/(1-.055f*TAPA),y=(Y-BY)/(1-.055f*TAPA),r=sqrtf(x*x+y*y);float*q=B+(j*w+i)*3;V c=v(q[0],q[1],q[2]);if(r>BR+90)continue;float d=r-BR,gx=x/(r+1e-4f),gy=y/(r+1e-4f);
   float cov=1-ss(-.8f*sc,.8f*sc,d);if(d>0){c=mul(c,1-.35f*expf(-d/30));}
   if(cov>0){float tt=cl(-d/58.f),til=powf(1-tt,1.8f)*.95f,nz=sqrtf(1-til*til),nx=gx*til,ny=gy*til;float bend=150*til*til+r*.10f;V a=tap(C2,X-gx*bend*.94f,Y-gy*bend*.94f),b=tap(C2,X-gx*bend,Y-gy*bend),e=tap(C2,X-gx*bend*1.06f,Y-gy*bend*1.06f);V g=v(a.x,b.y,e.z);g=mul(g,.80f);
     g=add(g,mul(PAL,.010f*(1+1.3f*cl(-y/BR))));float fr=powf(1-nz,2.f);g=add(g,mul(PAL,fr*(.03f+.26f*powf(cl(-ny*.8f-nx*.45f+.1f),2))));g=add(g,mul(HOT,L*fr*.40f*powf(cl(ny*.8f+nx*.3f+.35f),2)));
     float k1=nx*-.46f+ny*-.70f+nz*.546f;g=add(g,mul(PAL,1.1f*powf(cl(k1),46)));float k2=nx*.44f+ny*.70f+nz*.56f;g=add(g,mul(HOT,L*.9f*powf(cl(k2),40)));
     float rim=expf(-powf((d+1.8f)/1.3f,2));g=add(g,mul(PAL,rim*(.05f+.85f*powf(cl(-(gx*.5f+gy*.87f)),2)+.30f*powf(cl(gx*.5f+gy*.87f),3))));
     float il=expf(-powf((d+20)/1.4f,2));g=add(g,mul(PAL,il*(.10f*cl(gy*.8f+gx*.4f)+.04f)));
     // progress ring let into the glass
     float rr=BR-44,rd=fabsf(r-rr),an=atan2f(x,-y)/6.28318f;if(an<0)an+=1;float gr=1-ss(3.f,4.4f,rd);g=mul(g,1-.45f*gr);g=add(g,mul(PAL,.05f*gr*cl(gy+.3f)));
     float ex=sinf(prog*6.28318f)*rr,ey=-cosf(prog*6.28318f)*rr,cap=sqrtf((x-ex)*(x-ex)+(y-ey)*(y-ey)),cp0=sqrtf(x*x+(y+rr)*(y+rr));float dd=an<prog?rd:fminf(cap,cp0);float on=1-ss(2.8f,4.2f,dd);g=add(g,mul(HOT,L*(2.2f*on+.20f*expf(-dd/13.f)+.05f*expf(-dd/46.f))));
     float kb=1-ss(9,10.4f,cap);g=mixv(g,v(1.05f,.92f,.84f),kb);
     float G=glyph(x,y);float in=1-ss(-1.f,1.f,G);g=add(g,mul(HOT,L*(.20f*expf(-fmaxf(G,0)/20.f)+.085f*expf(-fmaxf(G,0)/75.f))));V lit=mixv(v(1.f,.86f,.76f),v(1.f,.62f,.45f),cl(.5f+y/130)*.6f);lit=mul(lit,mix(.62f,.92f,cl(LV)));g=mixv(g,lit,in);
     c=mixv(c,g,cov);}
   q[0]=c.x;q[1]=c.y;q[2]=c.z;}}
static float tm(float x){x=x<0?0:x;x=x<.55f?x:.55f+.45f*(1-expf(-(x-.55f)/.45f));return powf(x,1/2.2f);}

#define T 8.f
#define TP 2.60f
#define TR 5.45f
#define PT 5.94f
static float speed(float t){if(t<TP)return 1;if(t<TR+.04f){float u=(t-TP)/.30f;return u<1?powf(1-u,2):0;}float u=(t-TR-.04f)/.42f;return u<1?u*u*(3-2*u):1;}
static float played(float t){float a=0;int n=400;for(int i=0;i<n;i++)a+=speed((i+.5f)/n*t)*t/n;return a;}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*(n>300?n:300));if(atof(a[2])<0){n=(int)(T*30);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);C2=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[2];char*nm[2]={"ta.raw","tb.raw"};for(int i=0;i<2;i++){tx[i]=malloc(W*H);FILE*f=fopen(nm[i],"rb");if(!f||fread(tx[i],1,W*H,f)<1)return 1;}
  HOT=v(1.f,.27f,.13f);PAL=v(.80f,.89f,1.f);DK=v(.0016f,.0030f,.0062f);int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);
  srand(getenv("SEED")?atoi(getenv("SEED")):2);for(int i=0;i<190;i++){Fl k;float z=U();k.z=mix(-560,520,z);float s=1/(1-k.z/1500);k.x=U()*1240-80;k.y=U()*2080-80;k.r=(4.f+19*powf(U(),2.6f))*s*1.25f;if(i<13){k.z=mix(80,140,U());k.r=i<4?46+14*U():20+18*U();}k.b=fabsf(k.z-110)/46.f*(k.z>110?1.2f:1);if(k.b<2.2f)k.b=0;float dx=k.x-BX,dy=k.y-BY;
    if(k.z>0&&sqrtf(dx*dx+dy*dy)<BR*.98f)continue;{float q=sqrtf(dx*dx+dy*dy);if(q<135||(k.r>17&&q<BR+k.r+45))continue;}if(fabsf(dx)<200&&k.y>1150&&k.y<1310)continue;int bad=0;for(int j=0;j<nf;j++){float ex=FR[j].x-k.x,ey=FR[j].y-k.y,rr=FR[j].r+k.r+(FR[j].b+k.b)*.8f+16;if(ex*ex+ey*ey<rr*rr)bad=1;}if(bad)continue;k.v=(5+floorf(3.2f*s-1.6f));k.ph=U()*6.28f;k.ex=0;FR[nf++]=k;}
  for(int i=0;i<560;i++){Fl k;k.z=mix(-620,60,U());float s=1/(1-k.z/1500);k.x=U()*1240-80;k.y=U()*2200-100;if(i<26){k.z=mix(120,480,U());while(fabsf(k.x-BX)<150)k.x=U()*1240-80;s=1/(1-k.z/1500);}k.r=(i<26?13+13*U():4+7*U())*s;k.b=fabsf(k.z-110)/46.f;k.v=5+floorf(3.2f*s-1.6f);k.ph=U()*6.28f;k.ex=1;FR[nf++]=k;}
  for(int i=0;i<nf;i++)for(int j=i+1;j<nf;j++)if(FR[j].z<FR[i].z){Fl t=FR[i];FR[i]=FR[j];FR[j]=t;}
  float PF=played(4),PE=played(T),HC=2300;
  for(int fi=0;fi<n;fi++){float t=ts[fi],sp=speed(t),pl=played(t);
   TAPA=fmaxf(ss(TP-.16f,TP-.02f,t)*(1-ss(TP+.02f,TP+.34f,t)),ss(TR-.16f,TR-.02f,t)*(1-ss(TR+.02f,TR+.34f,t)));
   PA=ss(TP,TP+.35f,t)*(1-ss(TR,TR+.35f,t));GM=ss(TP-.01f,TP+.20f,t)*(1-ss(TR-.01f,TR+.20f,t));
   LV=mix(.46f+.035f*sinf(6.28318f*3*t/T)+.02f*sinf(6.28318f*7*t/T),.95f+.05f*sinf(6.28318f*(t-TP)/2.15f),PA);if(t>TP)LV+=.40f*ss(TP,TP+.07f,t)*expf(-(t-TP-.07f>0?t-TP-.07f:0)*4.2f);
   LV*=1-.55f*TAPA;float hold=cl((t-TP-.25f)/(TR-TP-.25f)),dr=(t>TP+.25f&&t<TR)?sinf(3.14159f*hold):0;dr*=dr;float dx_=dr*26;
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=bg((i+.5f)*sc,(j+.5f)*sc);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   nd=0;for(int i=0;i<nf;i++){Fl*k=&FR[i];float y=k->y+100+k->v*HC/PE*(pl-PF);y=y-floorf(y/HC)*HC-100;Dr d;float par=(k->z-0)/520.f;d.x=k->x+dx_*par;d.y=y+dr*9*par;d.z=k->z;if(k->z>0&&fabsf(k->x-BX)<82+k->r)continue;float V_=k->v*HC/PE;d.len=sp*V_*(k->z>110?.105f:.070f);if(d.len<1)d.len=0;float q=ss(.02f,.55f,sp);d.r=mix(k->r,fminf(k->r*.36f,fabsf(k->x-BX)<160?4.5f:99.f),q);d.b=k->b*mix(1,.5f,q);if(d.b<1.3f)d.b=0;d.a=mix(1,.78f,q);
     float age=t-TP-.22f;d.e=(t<TR&&age>0)?.90f+.05f*sinf(k->ph)+.17f*expf(-age*3.4f)*sinf(age*21+k->ph*.35f):.90f+.05f*sinf(k->ph);if(k->ex){d.a=(k->z>110?.80f:mix(.22f,.60f,(k->z+620)/680))*ss(.10f,.75f,sp);if(d.a<.01f)continue;}if(d.y-d.len>H+80)continue;D[nd++]=d;}
   for(int i=0;i<nd;i++)if(D[i].z<=0)paint(&D[i]);
   button(.38f);
   for(int i=0;i<nd;i++)if(D[i].z>0)paint(&D[i]);
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.6f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   float A=cl(1-2*GM),Q=cl(2*GM-1);
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=(j*sc<1245?tx[0][ti]:tx[0][ti]*A+tx[1][ti]*Q)/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.55f*b);z=mix(z,(k==0?.97f:k==1?.95f:.94f),al);z+=(hsh(i+k*7+fi*13,j)-.5f)/130;o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
