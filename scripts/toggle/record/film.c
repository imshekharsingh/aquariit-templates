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

static float PG=0,LV=1,TAPA=0,GM=0,PA=0;static float*B,*C2;static int w,h,sc;static const float BR=262,CX=540,CY=700,S_=.86f,RR=640;static V HOT,PAL;
static V tap(float*S,float x,float y){x=x/sc-.5f;y=y/sc-.5f;x=fminf(fmaxf(x,0),w-1.01f);y=fminf(fmaxf(y,0),h-1.01f);int i=x,j=y;x-=i;y-=j;float*a=S+(j*w+i)*3,*b=a+w*3;V r;r.x=mix(mix(a[0],a[3],x),mix(b[0],b[3],x),y);r.y=mix(mix(a[1],a[4],x),mix(b[1],b[4],x),y);r.z=mix(mix(a[2],a[5],x),mix(b[2],b[5],x),y);return r;}
static float bar(float x,float y,float hw,float hh,float r){float a=fabsf(x)-hw+r,b=fabsf(y)-hh+r;return sqrtf(fmaxf(a,0)*fmaxf(a,0)+fmaxf(b,0)*fmaxf(b,0))+fminf(fmaxf(a,b),0)-r;}
static float tri(float x,float y){x-=6;float s=58,k=1.7320508f;float px=y,py=x; px=fabsf(px)-s;py=-(py)+0;py=py+0;float q;py=-py;/* points right */ py=-(x)+0; py=-py; {float X_=fabsf(y)-s,Y_=-x+0; Y_=Y_+s/k;Y_=-Y_;Y_=Y_*1;X_=fabsf(y)-s;Y_=x+s/k;if(X_+k*Y_>0){float a=(X_-k*Y_)*.5f,b=(-k*X_-Y_)*.5f;X_=a;Y_=b;}X_-=fminf(fmaxf(X_,-2*s),0);q=-sqrtf(X_*X_+Y_*Y_)*(Y_<0?-1:1);}(void)px;(void)py;return q-15;}
static float glyph(float x,float y){if(GM<.5f){float k=.80f*(1-.55f*ss(0,.5f,GM));x/=k;y/=k;return fminf(bar(x+33,y,17,62,10),bar(x-33,y,17,62,10))*k;}float k=.36f+.44f*ss(.5f,1,GM)+.05f*sinf(3.14159f*ss(.5f,1,GM));return tri(x/k,y/k)*k;}
static void button(float prog){memcpy(C2,B,w*h*12);float L=LV;
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<h;j++)for(int i=0;i<w;i++){float X=(i+.5f)*sc,Y=(j+.5f)*sc,x=(X-CX)/S_/(1-.075f*TAPA),y=(Y-CY)/S_/(1-.075f*TAPA),r=sqrtf(x*x+y*y);float*q=B+(j*w+i)*3;V c=v(q[0],q[1],q[2]);if(r>BR+90)continue;float d=r-BR,gx=x/(r+1e-4f),gy=y/(r+1e-4f);
   float cov=1-ss(-.8f*sc,.8f*sc,d);if(d>0){c=mul(c,1-.35f*expf(-d/30));}
   if(cov>0){float tt=cl(-d/58.f),til=powf(1-tt,1.8f)*.95f,nz=sqrtf(1-til*til),nx=gx*til,ny=gy*til;float bend=150*til*til+r*.10f;V a=tap(C2,X-gx*S_*bend*.94f,Y-gy*S_*bend*.94f),b=tap(C2,X-gx*S_*bend,Y-gy*S_*bend),e=tap(C2,X-gx*S_*bend*1.06f,Y-gy*S_*bend*1.06f);V g=v(a.x,b.y,e.z);g=mul(g,.80f);
     g=add(g,mul(PAL,.010f*(1+1.3f*cl(-y/BR))));float fr=powf(1-nz,2.f);g=add(g,mul(PAL,fr*(.03f+.26f*powf(cl(-ny*.8f-nx*.45f+.1f),2))));g=add(g,mul(HOT,L*fr*.40f*powf(cl(ny*.8f+nx*.3f+.35f),2)));
     float k1=nx*-.46f+ny*-.70f+nz*.546f;g=add(g,mul(PAL,1.1f*powf(cl(k1),46)));float k2=nx*.44f+ny*.70f+nz*.56f;g=add(g,mul(HOT,L*.9f*powf(cl(k2),40)));
     float rim=expf(-powf((d+1.8f)/1.3f,2));g=add(g,mul(PAL,rim*(.05f+.85f*powf(cl(-(gx*.5f+gy*.87f)),2)+.30f*powf(cl(gx*.5f+gy*.87f),3))));
     float il=expf(-powf((d+20)/1.4f,2));g=add(g,mul(PAL,il*(.10f*cl(gy*.8f+gx*.4f)+.04f)));
     // progress ring let into the glass
     float rr=BR-44,rd=fabsf(r-rr),an=atan2f(x,-y)/6.28318f;if(an<0)an+=1;float gr=1-ss(3.f,4.4f,rd);g=mul(g,1-.45f*gr);g=add(g,mul(PAL,.05f*gr*cl(gy+.3f)));
     float ex=sinf(prog*6.28318f)*rr,ey=-cosf(prog*6.28318f)*rr,cap=sqrtf((x-ex)*(x-ex)+(y-ey)*(y-ey)),cp0=sqrtf(x*x+(y+rr)*(y+rr));float dd=an<prog?rd:fminf(cap,cp0);float on=1-ss(2.8f,4.2f,dd);g=add(g,mul(HOT,L*(2.2f*on+.20f*expf(-dd/13.f)+.05f*expf(-dd/46.f))));
     float kb=1-ss(9,10.4f,cap);g=mixv(g,v(1.f,.99f,1.06f),kb);
     float G=glyph(x,y);float in=1-ss(-1.f,1.f,G);g=add(g,mul(HOT,L*(.20f*expf(-fmaxf(G,0)/20.f)+.085f*expf(-fmaxf(G,0)/75.f))));V lit=mixv(v(.96f,.95f,1.f),v(.80f,.74f,1.f),cl(.5f+y/130)*.6f);lit=mul(lit,mix(.62f,.92f,cl(LV)));g=mixv(g,lit,in);
     c=mixv(c,g,cov);}
   q[0]=c.x;q[1]=c.y;q[2]=c.z;}}
static float tm(float x){x=x<0?0:x;x=x<.55f?x:.55f+.45f*(1-expf(-(x-.55f)/.45f));return powf(x,1/2.2f);}
static const float RN=478;static float RT,SP,FR_,AR,LAND; // turn, speed 0..1, how far the light has spread, arm 0 parked .. 1 playing
static float*ST,ENV=0,TNOW=0;
#define NN 13
static const float NT0=1.20f,NST=.27f;static const float NS[NN]={0,1,2,3,4,5,6,7,8,9,10,11,12},NA[NN]={.95f,.35f,.80f,.32f,1.f,.35f,.70f,.62f,.95f,.35f,.72f,.60f,.85f},NP[NN]={.1f,.3f,.8f,.4f,1.f,.3f,.9f,.8f,.05f,.3f,.6f,.5f,.7f};
// every note is a ring of light that runs out from the button, through the grooves and on into the room
static V rings(float r,float sp,float wd){V o=v(0,0,0);for(int i=0;i<NN;i++){float u=TNOW-(NT0+NS[i]*NST);if(u<0||u>2.f)continue;float f=BR*S_-20+sp*powf(u,.82f),d=(r-f)/(wd*(1+1.5f*u)),b=d>0?expf(-d*d*7):expf(-d*d*.55f);float a=NA[i]*b*expf(-u*1.9f)*ss(0,.05f,u);V c=mixv(v(.42f,.20f,1.f),v(1.f,.30f,.62f),NP[i]*.85f);o=add(o,mul(c,a));}return mul(o,LV);}
static float grv(float r){return .55f*hsh((int)(r*.5f),3)+.45f*hsh((int)(r*.14f),5);}
static V rec(float X,float Y){float x=X-CX,y=Y-CY,r=sqrtf(x*x+y*y),a=atan2f(y,x);
  V c=mul(v(.0105f,.0110f,.0135f),1.5f-1.15f*ss(0,1900,Y));{int i=((int)(X*.9f)+200)&1023,j=((int)(Y*.9f)+90)&1023;float tx=1+(ST[j*1024+i]-1)*1.3f;V g=rings(r,760,150);float fo=expf(-fmaxf(r-RR,0)/520);c=add(c,mul(g,.115f*fo));c=add(c,mul(v(.42f,.22f,1.f),ENV*.040f*expf(-fmaxf(r-RR,0)/300)));c=mul(c,tx);}c=add(c,mul(PAL,.011f*expf(-powf((X-150-.25f*Y)/360,2))*ss(1500,-100,Y)));
  c=add(c,mul(HOT,LV*FR_*(.040f*expf(-fmaxf(r-RR,0)/90)+.012f*expf(-fmaxf(r-RR,0)/380))));
  float e=1-ss(-.9f*sc,.9f*sc,r-RR);{float sx=x-10,sy=y-34;float q=sqrtf(sx*sx+sy*sy);c=mul(c,1-.75f*(1-ss(RR-20,RR+70,q)));}
  if(e<=0)return c;
  float g=grv(r),lab=BR*S_;V k=v(.0024f,.0025f,.0029f);
  // three quiet gaps between songs, and the smooth edge
  float gap=0;const float G_[4]={300,408,530,RR};for(int i=0;i<4;i++)gap=fmaxf(gap,1-ss(i==3?9:3.2f,i==3?14:6.f,fabsf(r-G_[i])));gap=fmaxf(gap,1-ss(lab+34,lab+42,r));
  float gg=mix(g,.10f,gap);
  // fixed room light: two soft fans across the grooves
  float s1=powf(fabsf(cosf(a+2.20f+.05f*(g-.5f))),mix(20,54,g)),s2=powf(fabsf(cosf(a-.42f)),60);
  k=add(k,mul(PAL,(.62f+.38f*(y<0?1:.55f))*((.010f+.19f*gg)*mix(1,.72f,FR_)*s1+.050f*gg*s2)+.010f*gg));
  // the song itself: fine threads of light lying in the grooves, turning with the record
  float th=(a-RT)/6.28318f,nr=fabsf(r-RN),fr=FR_*420,on=FR_>0?1-ss(fr-110,fr,nr):0,edge=expf(-powf((nr-fr+45)/7,2))*ss(0,.15f,FR_)*(1-ss(.55f,.95f,FR_)),th_=0;
  for(int L=0;L<2;L++){float W_=L?11.f:6.5f;int k0=(int)(r/W_);float d=fabsf(r-(k0+.5f)*W_);float q=hsh(k0,11+L*7),p=hsh(k0,23+L*5),u=th*(L?1:2)+p;u-=floorf(u);if(hsh(k0,41+L)<.5f)continue;float len=mix(.10f,.42f,hsh(k0,31+L));float br=(L?1.f:.55f)*powf(q,3.f)*1.5f;
    float I=u<len?powf(u/len,2.2f)*(1-ss(.985f,1.f,u/len)):0;float wd=L?1.25f:.9f;th_+=br*I*(expf(-powf(d/wd,2))+.10f*expf(-d/3.f));}
  float fall=.35f+.65f*expf(-(r-lab)/330);th_*=on*(1-gap);
  k=add(k,mul(HOT,LV*(on*gg*(.028f+.12f*expf(-(r-lab)/100))*fall+2.3f*th_*fall)));k=add(k,mul(PAL,LV*.35f*th_*th_));
  k=add(k,mul(HOT,LV*edge*(.02f+.42f*gg)*(.35f+.65f*ss(60,160,fr))*(.35f+.65f*s1+.4f*s2)));
  k=add(k,mul(mixv(HOT,PAL,.35f),LV*on*.10f*gg*(s1+.5f*s2)));{V g=rings(r,760,95);float q=(.035f+.95f*gg*gg)*(1-.75f*gap)*(.62f+.38f*(s1+s2));k=add(k,mul(g,q*.95f));}
  // the record gives a little under the thumb
  k=mul(k,1-.55f*TAPA*expf(-fmaxf(r-lab,0)/70));k=add(k,mul(PAL,.09f*TAPA*expf(-powf((r-lab-46-30*TAPA)/16,2))*powf(cl(-(x*.5f+y*.86f)/r),2)));
  // under the glass: a plain dark label, lit from below
  float in_=1-ss(lab-2,lab+4,r);k=mixv(k,add(mul(PAL,.006f),mul(HOT,LV*mix(.012f,.08f,PA)*expf(-r/95))),in_);
  // bevel of the outer edge
  float b=expf(-powf((r-RR+3)/1.7f,2)),b2=expf(-powf((r-RR+13)/1.5f,2)),ln=powf(cl(-(x*.5f+y*.86f)/r),2);k=add(k,mul(PAL,b*(.05f+.75f*ln)+b2*.10f*ln));k=add(k,mul(HOT,LV*FR_*b*.20f));
  return mixv(c,k,e);}
// polished metal seen from above: n runs across the tube, -1 lit side .. 1 shaded side
static V metal(float n,float o,float g){float z=sqrtf(fmaxf(0,1-n*n));float k=.030f+.10f*ss(-1,-.2f,n)*(1-ss(-.1f,.5f,n));k+=1.05f*expf(-powf((n+.42f)/.13f,2))*mix(.55f,1.f,ss(.1f,.75f,o))+.20f*expf(-powf((n-.55f)/.12f,2));k*=1-.75f*expf(-powf((n-.12f)/.16f,2));k+=.10f*powf(1-z,3);
  V c=mul(PAL,k);return add(c,mul(HOT,g*(.55f*expf(-powf((n-.80f)/.16f,2))+.03f)*ss(.25f,1.f,o)));}
static void arm(){const float PX=1210,PY=110,L=900;float an=mix(1.33f,1.888f,AR)+.0018f*sinf(RT)*SP,lift=1-LAND,ca=cosf(an),sa=sinf(an),ex=PX+ca*L,ey=PY+sa*L,hx=cosf(an+.38f),hy=sinf(an+.38f),GL_=LV*FR_;
  for(int pass=0;pass<2;pass++){float ox=pass?0:-(16+20*lift),oy=pass?0:(26+34*lift);
  #pragma omp parallel for schedule(dynamic,8)
  for(int j=0;j<h;j++)for(int i=0;i<w;i++){V acc=v(0,0,0);float*q=B+(j*w+i)*3;V c=v(q[0],q[1],q[2]);int S=pass?4:1;{float X=(i+.5f)*sc-ox,Y=(j+.5f)*sc-oy,dx=X-PX,dy=Y-PY,al=dx*ca+dy*sa,s=-dx*sa+dy*ca;if(al<-60||fabsf(s)>170||al>L+190)continue;}
   for(int q_=0;q_<S;q_++){float X=(i+(S>1?.25f+.5f*(q_&1):.5f))*sc-ox,Y=(j+(S>1?.25f+.5f*(q_>>1):.5f))*sc-oy,dx=X-PX,dy=Y-PY,al=dx*ca+dy*sa,s=-dx*sa+dy*ca,o=cl(al/L);V p=c;
    const float R=12.5f;float tb=al>L?sqrtf((al-L)*(al-L)+s*s)-R:fabsf(s)-R;
    float qx=X-ex,qy=Y-ey,ha=qx*hx+qy*hy,hs=-qx*hy+qy*hx,tp=mix(25,20,cl(ha/110)),hd=bar(ha-52,hs,66,tp,11),co=bar(al-(L-34),s,22,17,4),fl=bar(ha-66,hs+38,5,24,5);
    if(!pass){float d=fminf(fminf(tb,hd),fminf(co,fl)),bl=9+22*lift;p=mul(p,1-.80f*(1-ss(-bl*.5f,bl*1.4f,d))*(1-.35f*lift));}
    else{float A=1-ss(-.7f*sc,.7f*sc,tb);if(A>0)p=mixv(p,metal(s/R,o,GL_),A);
      A=1-ss(-.7f,.7f,fl);if(A>0)p=mixv(p,metal((ha-66)/5,1,GL_*.4f),A);
      A=1-ss(-.7f*sc,.7f*sc,hd);if(A>0){V k=mul(PAL,.020f+.030f*ss(24,-24,hs)+.020f*expf(-powf((ha-30)/26,2)));float e1=expf(-powf((hd+1.5f)/1.2f,2)),bv=ss(-9,-2,hd);k=add(k,mul(PAL,bv*(.015f+.10f*cl(-hs/22))+e1*(.10f+.80f*cl(-hs/22+.25f*cl(-ha/20)))));k=add(k,mul(HOT,GL_*(e1*.6f+bv*.05f)*cl(hs/22)));
        for(int m=0;m<2;m++){float ld=sqrtf((ha-22-m*30)*(ha-22-m*30)+hs*hs);k=mul(k,1-.6f*(1-ss(5.5f,7,ld)));k=add(k,mul(PAL,.22f*expf(-powf((ld-6)/1,2))*cl(.4f-hs/9)));}
        float ld=sqrtf((ha-98)*(ha-98)+hs*hs);k=add(k,mul(HOT,LAND*(1.8f*(1-ss(2.6f,3.8f,ld))+.30f*expf(-ld/6))));p=mixv(p,k,A);}
      A=1-ss(-.7f*sc,.7f*sc,co);if(A>0){V k=metal(s/17,o,GL_);float rg=fabsf(fmodf(al-L+60,9)-4.5f);k=mul(k,.55f+.45f*ss(.8f,2,rg));p=mixv(p,k,A);}}
    acc=add(acc,p);}
   c=mul(acc,1.f/S);q[0]=c.x;q[1]=c.y;q[2]=c.z;}}}
#define T 6.8f
#define TP .42f
#define TD (TP+.72f)
#define TR 4.75f
static float speed(float t){return ss(TP+.02f,TP+.70f,t)*(1-ss(TR+.02f,TR+1.05f,t));}
static float turned(float t){float a=0;int n=600;for(int i=0;i<n;i++)a+=speed((i+.5f)/n*t)*t/n;return a;}
int main(int c,char**a){sc=atoi(a[1]);w=W/sc;h=H/sc;int n=c-2;float*ts=malloc(4*400);if(atof(a[2])<0){n=(int)(T*30);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  B=malloc(w*h*12);C2=malloc(w*h*12);unsigned char*o=malloc(w*h*3),*tx[2];char*nm[2]={"ta.raw","tb.raw"};for(int i=0;i<2;i++){tx[i]=malloc(W*H);FILE*f=fopen(nm[i],"rb");if(!f||fread(tx[i],1,W*H,f)<1)return 1;}
  ST=malloc(4<<20);{FILE*f=fopen("stone.raw","rb");if(!f||fread(ST,4,1<<20,f)<1)return 1;}HOT=v(.42f,.23f,1.f);PAL=v(.93f,.96f,1.f);int bw=w/4,bh=h/4;float*G=calloc(bw*bh,12),*G2=calloc(bw*bh,12);float ALL=turned(T);
  for(int fi=0;fi<n;fi++){float t=ts[fi];SP=speed(t);RT=turned(t)/ALL*6.28318f*3;
   TAPA=fmaxf(ss(TP-.16f,TP-.02f,t)*(1-ss(TP+.02f,TP+.34f,t)),ss(TR-.16f,TR-.02f,t)*(1-ss(TR+.02f,TR+.34f,t)));
   PA=ss(TP,TP+.3f,t)*(1-ss(TR,TR+.35f,t));GM=ss(TP-.01f,TP+.20f,t)*(1-ss(TR-.01f,TR+.20f,t));
   FR_=(t<TD?0:1-powf(1-cl((t-TD)/1.6f),1.7f))*(1-ss(TR+.02f,TR+.82f,t));AR=ss(TP-.02f,TP+.60f,t)*(1-ss(TR+.74f,TR+1.45f,t));LAND=ss(TP+.56f,TD,t)*(1-ss(TR+.60f,TR+.76f,t));TNOW=t;PG=.10f+.62f*(cl((t-TD)/(TR+.55f-TD)))*(1-ss(TR+.55f,TR+1.55f,t));ENV=0;for(int i=0;i<NN;i++){float u=t-(NT0+NS[i]*NST);if(u>0)ENV+=NA[i]*expf(-u*2.2f)*ss(0,.06f,u);}ENV*=1-ss(TR+.1f,TR+.9f,t);
   LV=(.9f+.08f*sinf(RT*2))*(1-.4f*TAPA);if(t>TP)LV+=.35f*ss(TD,TD+.07f,t)*expf(-fmaxf(t-TD-.07f,0)*3);if(getenv("HC"))sscanf(getenv("HC"),"%f,%f,%f",&HOT.x,&HOT.y,&HOT.z);
   #pragma omp parallel for schedule(dynamic,4)
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){V q=rec((i+.5f)*sc,(j+.5f)*sc);float*p=B+(j*w+i)*3;p[0]=q.x;p[1]=q.y;p[2]=q.z;}
   {float k=LV;LV=mix(.30f,1.f,PA)*k;GM=1-GM;button(PG);GM=1-GM;LV=k;}
   if(AR>.001f)arm();
   #pragma omp parallel for
   for(int j=0;j<bh;j++)for(int i=0;i<bw;i++)for(int k=0;k<3;k++){float s=0;for(int y=0;y<4;y++)for(int x=0;x<4;x++)s+=fmaxf(B[((j*4+y)*w+i*4+x)*3+k]-.6f,0);G[(j*bw+i)*3+k]=s/16;}
   float sg=22.f/sc*.5f;int R=sg*3;for(int ps=0;ps<2;ps++){float*s=ps?G2:G,*d=ps?G:G2;
    #pragma omp parallel for
    for(int j=0;j<bh;j++)for(int i=0;i<bw;i++){float q[3]={0},ww=0;for(int k=-R;k<=R;k++){int x=ps?i:i+k,y=ps?j+k:j;if(x<0||y<0||x>=bw||y>=bh)continue;float g=expf(-k*k/(2*sg*sg));ww+=g;for(int l=0;l<3;l++)q[l]+=g*s[(y*bw+x)*3+l];}for(int l=0;l<3;l++)d[(j*bw+i)*3+l]=q[l]/ww;}}
   float A=cl(1-2*GM),Q=cl(2*GM-1);
   #pragma omp parallel for
   for(int j=0;j<h;j++)for(int i=0;i<w;i++){float x=(i+.5f)/4-.5f,y=(j+.5f)/4-.5f;x=fminf(fmaxf(x,0),bw-1.01f);y=fminf(fmaxf(y,0),bh-1.01f);int I=x,J=y;x-=I;y-=J;int ti=j*sc*W+i*sc;float al=(j*sc<1475?tx[0][ti]:tx[0][ti]*A+tx[1][ti]*Q)/255.f;for(int k=0;k<3;k++){float*g=G+(J*bw+I)*3+k;float b=mix(mix(g[0],g[3],x),mix(g[bw*3],g[bw*3+3],x),y);float z=tm(B[(j*w+i)*3+k]+.55f*b);z=mix(z,(k==0?.97f:k==1?.95f:.94f),al);z+=(hsh(i+k*7+fi*13,j)-.5f)/130;o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
   fwrite(o,1,w*h*3,stdout);}
}
