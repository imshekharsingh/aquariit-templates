// One day: the sun is the handle of a ring. Drag it and the hour, the sky, the sea and the rock follow; at night the lighthouse comes on.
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
static inline V mulv(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float cl(float x){return x<0?0:x>1?1:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float mix(float a,float b,float t){return a+(b-a)*t;}
static inline V mixv(V a,V b,float t){return v(mix(a.x,b.x,t),mix(a.y,b.y,t),mix(a.z,b.z,t));}
static inline V scr(V a,V b){return v(1-(1-cl(a.x))*(1-cl(b.x)),1-(1-cl(a.y))*(1-cl(b.y)),1-(1-cl(a.z))*(1-cl(b.z)));}
static inline V hex(int h){return v((h>>16)/255.f,(h>>8&255)/255.f,(h&255)/255.f);}
static inline float hsh(int x,int y){unsigned h=x*374761393u+y*668265263u;h=(h^(h>>13))*1274126177u;return((h^(h>>16))&0xffff)/65535.f;}
static float vn(float x,float y){int i=floorf(x),j=floorf(y);float u=x-i,w=y-j;u=u*u*(3-2*u);w=w*w*(3-2*w);return mix(mix(hsh(i,j),hsh(i+1,j),u),mix(hsh(i,j+1),hsh(i+1,j+1),u),w);}
#define PI 3.14159265f
#define T 13.4f
static const float CX=540,CY=873,R=400,KR=84,HZ=872,SY=60,LX=540,LY=1022; // ring, handle, horizon, how far the photo is moved up, the lamp
// where the handle is: one unit is once round the ring. 0 left, .25 top, .5 right, .75 under water; the sun's round, then the moon's
static const float KT[]={-.4f,.12f,1.3f,2.7f,3.75f,4.45f,5.15f,5.85f,6.75f,8.75f,9.75f,10.55f,11.45f,12.3f,13.0f,13.8f};
static const float KU[]={.335f,.335f,.385f,.452f,.505f,.62f,.90f,1.045f,1.185f,1.20f,1.50f,1.90f,2.045f,2.20f,2.335f,2.335f};
#define NK 16
static float U(float t){float d[NK],m[NK];for(int i=0;i<NK-1;i++)d[i]=(KU[i+1]-KU[i])/(KT[i+1]-KT[i]);m[0]=m[NK-1]=0;
  for(int i=1;i<NK-1;i++){float a=KT[i]-KT[i-1],b=KT[i+1]-KT[i];m[i]=d[i-1]*d[i]<=0?0:3*(a+b)/((2*b+a)/d[i-1]+(b+2*a)/d[i]);}
  int i=0;while(i<NK-2&&t>KT[i+1])i++;float h=KT[i+1]-KT[i],s=cl((t-KT[i])/h),s2=s*s,s3=s2*s;return (2*s3-3*s2+1)*KU[i]+(s3-2*s2+s)*h*m[i]+(-2*s3+3*s2)*KU[i+1]+(s3-s2)*h*m[i+1];}
static float hour(float u){static const float a[]={0,.335f,.43f,.51f,1,1.5f,2,2.12f,2.25f,2.335f,2.4f},b[]={6,16.2f,17.35f,18.2f,20.6f,28.2f,30.2f,33.f,36.4f,40.2f,41.f};int i=0;while(i<9&&u>a[i+1])i++;return mix(b[i],b[i+1],(u-a[i])/(a[i+1]-a[i]));}
// the light of each part of the day, top of the sky to the horizon, then horizon to the near water
#define NP 12
static const struct{float u;int c[8];}P[NP]={
 {0.00f,{0x34489a,0x7d78bf,0xe597b0,0xffb08e,0xffc39a, 0xc98a9c,0x6e6ca6,0x263a78}},
 {0.12f,{0x4d82cc,0x90b8ea,0xd5dcf0,0xf9ead9,0xfff0da, 0xb9c4d6,0x6f97c6,0x346099}},
 {0.24f,{0x3f86da,0x86bdf2,0xc4def8,0xecf2f8,0xf6f6f2, 0x9fc4e0,0x5c94c8,0x2c62a0}},
 {0.335f,{0x3a62b8,0x8493d8,0xefb09c,0xffc583,0xffdba0, 0xd9a288,0x7f7fb4,0x30488e}},
 {0.43f,{0x26357e,0x6a5aa8,0xd8799a,0xff9f62,0xffc07a, 0xb8697a,0x5c4b86,0x1b2558}},
 {0.51f,{0x1b2468,0x51408f,0xb9527e,0xf4704c,0xff9450, 0x934c70,0x413570,0x121a4a}},
 {0.62f,{0x0a1040,0x1d2466,0x45408a,0x754a8c,0x93588c, 0x40356e,0x1c2258,0x080e34}},
 {0.85f,{0x060a2a,0x0c164a,0x1c2c6c,0x25387c,0x27397c, 0x12204f,0x0a133a,0x040820}},
 {1.10f,{0x060b2c,0x0e1a52,0x22357e,0x2b418c,0x2d448f, 0x142258,0x0c1640,0x050a24}},
 {1.50f,{0x060b2c,0x0d184c,0x1e3076,0x283c86,0x2c4088, 0x132055,0x0b143c,0x050a24}},
 {1.82f,{0x0e1748,0x28387f,0x6a5a9f,0xb5769b,0xd38b96, 0x5c4b80,0x2a326c,0x0d153c}},
 {2.00f,{0x34489a,0x7d78bf,0xe597b0,0xffb08e,0xffc39a, 0xc98a9c,0x6e6ca6,0x263a78}}};
static V G[8];
static void light(float u){u=fmodf(u,2);int i=0;while(i<NP-2&&u>P[i+1].u)i++;float h=P[i+1].u-P[i].u,s=(u-P[i].u)/h;
  int a=i?i-1:NP-2,d=i<NP-2?i+2:1;float ha=i?P[i].u-P[a].u:2-P[NP-2].u,hd=i<NP-2?P[d].u-P[i+1].u:P[1].u;
  for(int k=0;k<8;k++){V q[4]={hex(P[a].c[k]),hex(P[i].c[k]),hex(P[i+1].c[k]),hex(P[d].c[k])};float*o=&G[k].x;for(int c=0;c<3;c++){float p0=(&q[0].x)[c],p1=(&q[1].x)[c],p2=(&q[2].x)[c],p3=(&q[3].x)[c];
    float m1=(p2-p0)/(h+ha)*h,m2=(p3-p1)/(h+hd)*h,s2=s*s,s3=s2*s;if((p2-p1)*(p1-p0)<=0)m1=0;if((p3-p2)*(p2-p1)<=0)m2=0;m1=fabsf(m1)>3*fabsf(p2-p1)?copysignf(3*fabsf(p2-p1),m1):m1;m2=fabsf(m2)>3*fabsf(p2-p1)?copysignf(3*fabsf(p2-p1),m2):m2;
    o[c]=(2*s3-3*s2+1)*p1+(s3-2*s2+s)*m1+(-2*s3+3*s2)*p2+(s3-s2)*m2;}}}
static V grad(float y,int sky){static const float a[]={0,.41f,.745f,.95f,1};if(sky){float s=cl(y/HZ);int i=0;while(i<3&&s>a[i+1])i++;float f=(s-a[i])/(a[i+1]-a[i]);f=mix(f,f*f*(3-2*f),.6f);return mixv(G[i],G[i+1],f);}
  float s=cl((y-HZ)/(H-HZ));return s<.36f?mixv(G[5],G[6],s/.36f):mixv(G[6],G[7],ss(0,1,(s-.36f)/.64f)*.6f+(s-.36f)/.64f*.4f);}
static unsigned char*SEA,*RK,*MK,*MB,*TX;
static V pic(unsigned char*S,int w,float x,float y){x=fminf(fmaxf(x,0),w-1.01f);y=y>H-1.01f?2*(H-1.01f)-y:y;y=fmaxf(y,0);int i=x,j=y;x-=i;y-=j;unsigned char*a=S+(j*w+i)*3,*b=a+w*3;float o[3];for(int k=0;k<3;k++)o[k]=mix(mix(a[k],a[k+3],x),mix(b[k],b[k+3],x),y)/255.f;return v(o[0],o[1],o[2]);}
static float g1(unsigned char*S,float x,float y){if(x<0||y<0||x>W-1.01f||y>H-1.01f)return 0;int i=x,j=y;x-=i;y-=j;unsigned char*a=S+j*W+i;return mix(mix(a[0],a[1],x),mix(a[W],a[W+1],x),y)/255.f;}
static V con(V a){return v(cl((a.x-.5f)*1.15f+.5f),cl((a.y-.5f)*1.15f+.5f),cl((a.z-.5f)*1.15f+.5f));}

static float TT,UU,DAY,MOON,LAMP,BEAM,KX,KY,ALT,OFA,OFB,OFW,LW;static V KC,GC;
static float glint(float X,float d,float t){float z=26+110*(1-expf(-d/330));float a=vn((X-540)/z*1.15f+3*sinf(t*.6f)*.2f,18*logf(1+d/46)*1.55f-t*2.0f),b=vn((X-540)/z*2.3f+40+t*.5f,18*logf(1+d/46)*2.9f+t*1.5f);float c=vn((X-540)/z*3.1f-t*.4f,18*logf(1+d/46)*5.2f-t*2.4f);return a*.44f+b*.32f+c*.24f;}
static V scene(float X,float Y){V c;float t=TT;
  if(Y<HZ){V a=con(pic(SEA,1680,X+300+OFA,Y+SY)),b=con(pic(SEA,1680,X+300+OFB,Y+SY));a=mixv(a,b,OFW);c=mulv(a,grad(Y,1));
    if(LW>.01f){int gx=floorf(X/46),gy=floorf(Y/46);float st=0;for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){float h=hsh(gx+i+91,gy+j+17);if(h<.80f)continue;float sx=(gx+i+.15f+.7f*hsh(gx+i,gy+j+5))*46,sy=(gy+j+.15f+.7f*hsh(gx+i+8,gy+j))*46,e=hsh(gx+i+3,gy+j+77);float r2=(X-sx)*(X-sx)+(Y-sy)*(Y-sy);st+=(.25f+.75f*e*e)*expf(-r2/(1.1f+1.3f*e))*(.8f+.2f*sinf(2*PI*t/T*(4+floorf(e*5))+e*40));}
      c=add(c,mul(v(.80f,.88f,1.f),st*LW*(1-ss(HZ*.45f,HZ*.86f,Y))*.75f));}
  }else{float d=Y-HZ,am=ss(0,60,d)*(1-.85f*g1(MB,X,Y+SY));am*=mix(.6f,3.2f,cl(d/900));
    float k=2*PI/T;float dx=am*(sinf(d*.11f+X*.012f+k*9*t)+.6f*sinf(d*.23f-X*.021f-k*13*t)),dy=am*.55f*(sinf(X*.016f+d*.05f+k*11*t)+.5f*sinf(X*.037f-d*.09f-k*7*t));
    c=mulv(con(pic(SEA,1680,X+300+dx,Y+SY+dy)),grad(Y,0));}
  // light round the handle, wide along the horizon when it is low
  float dx=X-KX,dy=Y-KY;{float r=sqrtf(dx*dx*mix(1.f,.55f,ss(.35f,0,fabsf(ALT)))+dy*dy);float up=ss(-.30f,.12f,ALT);float g=(.62f*expf(-r/105)+.40f*expf(-r/330))*up;if(Y>HZ)g*=.42f*expf(-(Y-HZ)/420);c=scr(c,mul(GC,g));
    float lo=ss(.62f,.02f,fabsf(ALT))*ss(-.34f,-.02f,ALT)*DAY;c=scr(c,mul(v(1.f,.50f,.22f),lo*.55f*expf(-fabsf(Y-HZ)/(Y<HZ?70:34))*expf(-dx*dx/(420.f*420)))); }
  // its path on the water
  if(Y>HZ){float d=Y-HZ,up=ss(-.10f,.10f,ALT),w=26+30*cl(1-ALT)+d*.20f;float col=expf(-dx*dx/(w*w*1.15f));float w1=ss(T-1.2f,T-.1f,t);float n=glint(X,d,t);if(w1>0)n=mix(n,glint(X,d,t-T),w1);
    float sp=ss(.49f,.74f,n);float s=col*up*(mix(.72f,.34f,ss(.1f,.9f,ALT)))*(.34f+1.05f*sp)*expf(-d/400)*(1-.75f*ss(380,820,d))*ss(0,5,d)*mix(.62f,1.f,DAY);c=scr(c,mul(mixv(GC,v(1,.97f,.9f),.25f*DAY),s));
    float wd=expf(-dx*dx/(w*w*9));c=scr(c,mul(GC,wd*sp*up*.16f*expf(-d/500)*ss(10,60,d)));}
  // the ring
  float px=X-CX,py=Y-CY,r=sqrtf(px*px+py*py),e=fabsf(r-R);if(e<40){float wet=ss(HZ-3,HZ+3,Y),gone=1-ss(1236,1284,Y),fd=(1-.45f*wet)*gone;float band=1-ss(20.2f,21.8f,e),ln=expf(-powf((r-R-21.5f)/1.1f,2))+.5f*expf(-powf((r-R+21.5f)/1.1f,2));
    float shd=ss(38,20,e)*.10f;c=mul(c,1-shd*fd);V tc=mixv(v(1,1,1),v(.74f,.70f,1.f),wet);c=mixv(c,tc,band*mix(.24f,.13f,wet)*gone);c=mixv(c,v(1,1,1),ln*(.34f+.26f*cl(-py/R))*fd);
    // the light the handle leaves behind it on the ring
    float a=atan2f(-py,-px)/(2*PI);if(a<0)a+=1;float be=UU-floorf(UU)-a;if(be<0)be+=1;float tr=powf(cl(1-be/.52f),1.35f);tr*=1-ss(12.2f,13.6f,e);c=mixv(c,mixv(v(1,.99f,.96f),GC,.55f),tr*.86f*mix(1,.42f,wet)*gone);}
  // the handle
  {float d=sqrtf(dx*dx+dy*dy);float wet=ss(HZ-1.5f,HZ+1.5f,Y),dp=wet*(3+22*cl((Y-HZ)/240));float cov=1-ss(KR-1.1f-dp,KR+1.1f+dp,d);
    if(cov>0){float q=cl(d/KR),hx=(dx+17)/KR,hy=(dy+27)/KR,hh=sqrtf(hx*hx+hy*hy);
      V s=mixv(v(1,.996f,.955f),v(1,.895f,.645f),ss(0,.62f,hh));s=mixv(s,v(1,.69f,.31f),ss(.55f,1.35f,hh));{V hi=mixv(v(1,1,.98f),v(1,.955f,.80f),ss(.1f,1.2f,hh));s=mixv(s,hi,ss(.35f,1.f,ALT)*.75f);}
      V m=mixv(v(1,1,1),v(.885f,.912f,.985f),ss(0,.7f,hh));m=mixv(m,v(.66f,.71f,.88f),ss(.55f,1.35f,hh));{float cr=vn(dx/34+5,dy/34+9)*.6f+vn(dx/15+2,dy/15)*.4f;m=mul(m,1-.07f*ss(.35f,.72f,cr)*(1-q*q));}
      V k=mixv(s,m,MOON);float rim=expf(-powf((d-KR+2.2f)/1.4f,2));k=mixv(k,v(1,1,1),rim*.75f*cl(.25f-dy/KR));
      c=mixv(c,k,cov*mix(1,.13f+.10f*expf(-(Y-HZ)/50),wet));}
    else if(wet<.5f){float sh=expf(-(d-KR)/16);c=scr(c,mul(GC,sh*.30f));}}
  // the rock, lit from wherever the handle is
  {float a=g1(MK,X,Y+SY);if(a>0){V p=con(pic(RK,W,X,Y+SY));V am=mixv(grad(HZ*.55f,1),grad(HZ+150,0),.55f);am=mixv(am,v(1,1,1),.10f*DAY);
      float ex=(g1(MB,X-7,Y+SY)-g1(MB,X+7,Y+SY)),ey=(g1(MB,X,Y+SY-7)-g1(MB,X,Y+SY+7));float lx=KX-540,ly=KY-1150,ll=sqrtf(lx*lx+ly*ly);lx/=ll;ly/=ll;float up=ss(-.12f,.12f,ALT);
      float side=(X-540)/230*lx,rimm=cl(-(ex*lx+ey*ly)*-1.f);float dif=up*(.42f+.50f*side);V l=add(am,mul(GC,cl(dif)*mix(.42f,.75f,DAY)));V q=mulv(p,l);q=add(q,mul(GC,up*rimm*.55f*(.35f+(p.x+p.y+p.z)/2)*mix(.45f,1.f,DAY)));
      if(LAMP>0){float lx2=X-LX,ly2=Y-LY,rr=sqrtf(lx2*lx2+ly2*ly2);q=add(q,mulv(p,mul(v(1.f,.70f,.36f),LAMP*1.0f*expf(-rr/62)*ss(4,26,ly2))));}
      c=mixv(c,q,a);}}
  // the lamp and its beam, turning
  if(LAMP>0){float x=X-LX,y=Y-LY,rr=sqrtf(x*x+y*y);V w=v(1.f,.83f,.54f);
    for(int k=0;k<2;k++){float ph=BEAM+k*PI,kw=k?.16f:1.f,co=cosf(ph),si=sinf(ph),ac=fabsf(co)+.02f;float al=x*(co>0?1:-1);if(al<=0)continue;float yc=-al*(.085f+.05f*si),hw=2.5f+al*(.058f+.05f*cl(si))/powf(ac,.6f);float f=(y-yc)/hw;float b=expf(-f*f*1.6f)*expf(-al/(620*ac))*(.42f+.34f*cl(.5f+.5f*si))*ss(0,10,al)*powf(ac,.35f);c=scr(c,mul(w,b*LAMP*kw*1.12f));}
    float fl=powf(cl(sinf(BEAM)),18);c=scr(c,mul(w,LAMP*(expf(-rr*rr/90)*1.3f+(.75f+.5f*fl)*expf(-rr/(17+22*fl))+(.18f+.42f*fl)*expf(-rr/(95+110*fl)))));c=mixv(c,v(1,.985f,.93f),LAMP*(1-ss(6.5f,9.5f,rr)));
    if(Y>HZ){float g=vn(X/30,(Y-HZ)/4-t*2);c=scr(c,mul(w,LAMP*.20f*ss(.5f,.8f,g)*expf(-x*x/(90.f*90))*ss(1290,1330,Y)*expf(-(Y-1320)/120)));}}
  return c;}
static float glyph(float x,float y,int ox,int oy,int w,int h){if(x<0||y<0||x>=w-1||y>=h-1)return 0;int i=x,j=y;x-=i;y-=j;unsigned char*a=TX+(oy+j)*1100+ox+i;return mix(mix(a[0],a[1],x),mix(a[1100],a[1101],x),y)/255.f;}
int main(int c,char**a){int sc=atoi(a[1]),w=W/sc,h=H/sc,n=c-2;float*ts=malloc(4*600);int all=atof(a[2])<0;if(all){n=(int)(T*30+.5f);for(int i=0;i<n;i++)ts[i]=i/30.f;}else for(int i=0;i<n;i++)ts[i]=atof(a[2+i]);
  struct{char*n;unsigned char**p;int s;}F[]={{"sea.raw",&SEA,1680*H*3},{"rock.raw",&RK,W*H*3},{"mask.raw",&MK,W*H},{"maskb.raw",&MB,W*H},{"tx.raw",&TX,1100*640}};
  for(int i=0;i<5;i++){*F[i].p=malloc(F[i].s);FILE*f=fopen(F[i].n,"rb");if(!f||fread(*F[i].p,1,F[i].s,f)<F[i].s)return 1;fclose(f);}
  unsigned char*o=malloc(w*h*3);
  for(int fi=0;fi<n;fi++){float t=ts[fi];TT=t;UU=U(t);light(UU);float an=PI*(1-2*UU);KX=CX+R*cosf(an);KY=CY-R*sinf(an);ALT=(HZ-KY)/R;
    MOON=ss(.62f,.86f,UU)*(1-ss(1.62f,1.88f,UU));DAY=1-MOON;V sg=mixv(v(1.f,.60f,.30f),v(1.f,.90f,.68f),ss(.15f,.95f,ALT));GC=mixv(sg,v(.56f,.67f,1.f),MOON);
    LW=ss(.66f,1.05f,UU)*(1-ss(1.60f,1.85f,UU));float el=t-6.95f;LAMP=ss(0,.10f,el)*.55f+ss(.16f,.55f,el)*.45f;LAMP*=1-ss(1.70f,1.92f,UU);if(el<0)LAMP=0;BEAM=-.75f+1.80f*(el<0?0:el);
    OFA=(UU-.335f)*150;OFB=(UU-2.335f)*150;OFW=ss(.75f,1.35f,UU);
    float hr=hour(UU);int mn=(int)floorf(hr*60+.5f)%1440,D[5]={mn/600,mn/60%10,10,mn%60/10,mn%10};
    float lab[6];lab[0]=ss(1.80f,1.88f,UU)*(1-ss(2.055f,2.075f,UU));lab[1]=ss(2.075f,2.095f,UU)*(1-ss(2.19f,2.21f,UU));lab[2]=ss(2.21f,2.23f,UU)*(1-ss(2.275f,2.29f,UU));lab[3]=UU<1?1-ss(.392f,.400f,UU):ss(2.29f,2.305f,UU);lab[4]=ss(.400f,.408f,UU)*(1-ss(.60f,.68f,UU));lab[5]=ss(.68f,.80f,UU)*(1-ss(1.72f,1.80f,UU));
    #pragma omp parallel for schedule(dynamic,8)
    for(int j=0;j<h;j++)for(int i=0;i<w;i++){float X=(i+.5f)*sc,Y=(j+.5f)*sc;V q=scene(X,Y);
      float al=0;if(Y>1396&&Y<1546){static const float ox[5]={-190,-111,-50,11,90};for(int k=0;k<5;k++)al=fmaxf(al,glyph(X-540-ox[k],Y-1396,D[k]*100,0,100,150));}
      if(Y>1532&&Y<1592){for(int k=0;k<6;k++)if(lab[k]>0)al=fmaxf(al,.84f*lab[k]*glyph(X-340,Y-1532,0,150+k*60,400,60));}
      {float sx=(X-540)/300,sy=(Y-1490)/110;q=mul(q,1-.16f*DAY*expf(-sx*sx-sy*sy));}
      q=mixv(q,v(1,1,1),al);float*p=&q.x;for(int k=0;k<3;k++){float z=p[k]+(hsh(i+k*7+fi*13,j)+hsh(j+fi*29,i+k*3+5)-1)/210;o[(j*w+i)*3+k]=cl(z)*255+.5f;}}
    fwrite(o,1,w*h*3,stdout);}
}
