#include "base.h"
// Pairing: two milky drops turn clear only while they touch
#define RR .80f
#define AXX .520f
#define AXY -.854f
#define FL .60f
static F HD,KK,CF2,GL,SQ;static V CA,CB,JJ;static unsigned char*IC;
static F el(V p,V c,F s){V q=su(p,c);/* stretched a little along the way it moves */F a=q.x*AXX+q.y*AXY,b=q.x*AXY-q.y*AXX;V r=v(RR*(1+s),RR*(1-s*.6f),RR*FL);q=v(a,b,q.z);F k0=ln(v(q.x/r.x,q.y/r.y,q.z/r.z)),k1=ln(v(q.x/(r.x*r.x),q.y/(r.y*r.y),q.z/(r.z*r.z)));return k0*(k0-1)/(k1+1e-6f);}
static F map(V p,int*m){*m=1;F o=p.z;if(p.z>.75f)return p.z-.62f;F a=el(p,CA,SQ),b=el(p,CB,SQ);F d=smin(a,b,KK);if(d<o){o=d;*m=2;}return o*.9f;}
static const V KEY={-.52f,.66f,.78f};
static F icon(F x,F y){F s=0;V c[2]={CA,CB};for(int i=0;i<2;i++){F X=(x-c[i].x)*600+250+500*i,Y=-(y-c[i].y+.105f)*600+250;int a=X,b=Y;if(a<i*500||b<0||a>=i*500+499||b>=499)continue;F u=X-a,w=Y-b;unsigned char*z=IC+b*1000+a;s=fmaxf(s,mx(mx(z[0],z[1],u),mx(z[1000],z[1001],u),w)/255);}return s;}
static F mi(F x,F y){/* 1 = milk, 0 = clear: it clears outwards from where they touch */F d=hypotf(x-JJ.x,y-JJ.y);return ss(CF2-.30f,CF2+.30f,d);}
static F glow(F x,F y){F d=hypotf(x-JJ.x,(y-JJ.y));return GL*(.80f*expf(-d*d/(2*.62f*.62f))+.42f*expf(-d*d/(2*1.7f*1.7f)));}
static V surf(F x,F y,F in){F g=glow(x,y);V al=mv(v(.60f,.585f,.86f),v(1.f,.60f,.56f),ss(.0f,.30f,g+.16f*GL));al=mv(al,v(1.f,.40f,.10f),ss(.30f,1.05f,g));return mu(al,1+.10f*GL);}
static V env(V d){F h=cl(d.y*.5f+.5f,0,1);V c=mu(mv(v(.62f,.52f,.72f),v(.95f,.95f,1.f),h),.55f);V a=nr(v(-.56f,.62f,.62f));V u=nr(cr(a,v(0,0,1))),w=cr(a,u);F kk=dt(d,a);if(kk>0){F x=dt(d,u)/kk,y=dt(d,w)/kk;c=ad(c,mu(v(1,.99f,.97f),9.f*ss(.40f,.34f,fabsf(x))*ss(.26f,.21f,fabsf(y))*(1-ss(.035f,.02f,fabsf(x)))));}V b=nr(v(.80f,-.50f,.36f));return ad(c,mu(v(1.f,.94f,.90f),3.4f*soft(d,b,nr(cr(b,v(0,0,1))),.8f,.05f,.03f)));}
static V ground(V p,V n,int inside){V L=nr(KEY);F l=fmaxf(dt(n,L),0),sh=shadow(ad(p,mu(n,.004f)),L,.20f),a=ao(p,n,.34f);V al=surf(p.x,p.y,0);F M=mi(p.x,p.y);
 F tr=mx(.42f,.0f,M);/* clear liquid lets light through its own shadow */F s=mx(sh,1,tr);V c=ml(al,ad(mu(v(.90f,.90f,1.f),.46f*(.25f+.75f*a)),mu(v(1.f,.965f,.93f),.70f*l*s)));c=ad(c,mu(v(1.f,.40f,.10f),.10f*GL*(1-sh)*(1-M)));
 F r=((p.x+.3f)*(p.x+.3f)*.020f+(p.y-.6f)*(p.y-.6f)*.018f);return mu(c,1.06f*expf(-r));}
static V shade(V p,V n,V d,int m,F t){if(m==1)return ground(p,n,0);
 V L=nr(KEY);F M=mi(p.x,p.y);V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0),fr=.035f+.80f*powf(1-co,5);F a=ao(p,n,.30f),wl=cl((dt(n,L)+.45f)/1.45f,0,1);
 /* milk: soft, lit through */V mk=ml(v(.97f,.955f,.965f),ad(mu(mv(v(.62f,.56f,.80f),v(.82f,.82f,.94f),.5f+.5f*n.y),.50f*(.35f+.65f*a)),mu(v(1.f,.97f,.94f),.62f*wl)));mk=ad(mk,mu(v(1.f,.40f,.14f),.55f*glow(p.x,p.y)));
 /* clear: see the surface bent through the liquid */V c;{F e=1/1.33f,k=1-e*e*(1-co*co);V r=ad(mu(d,e),mu(n,e*co-sqrtf(k)));F tt=p.z/fmaxf(-r.z,.15f);F x=p.x+r.x*tt,y=p.y+r.y*tt;V al=surf(x,y,1);F th=p.z;
  /* light gathers on the side away from the window */F far=cl(-(n.x*L.x+n.y*L.y)*1.5f,0,1),near=cl((n.x*L.x+n.y*L.y)*1.4f,0,1);V li=mu(v(1.f,.98f,.95f),.98f+.95f*far*far-.26f*near);c=ml(al,li);
  V ab=v(expf(-th*.05f*GL),expf(-th*(.10f+.75f*GL)*.8f*(glow(x,y)+.05f)),expf(-th*(.10f+1.9f*GL)*.8f*(glow(x,y)+.05f)));c=ml(c,ab);F ik=icon(mx(p.x,x,.10f),mx(p.y,y,.10f));c=mv(c,v(.16f,.030f,.045f),ik*.95f*(1-ss(.1f,.7f,M)));c=mu(c,1-.50f*powf(1-co,2.2f)*(.35f+near));c=ad(c,mu(v(1.f,.90f,.78f),.55f*ss(.30f,.62f,1-co)*ss(1.f,.72f,1-co)*far));}
 c=mv(c,mk,M);{F dj=hypotf(p.x-JJ.x,p.y-JJ.y),w=mx(1,ss(.40f,.66f,dj),ss(.25f,.60f,KK));V e=env(R);e=mv(v(fminf(e.x,.45f),fminf(e.y,.45f),fminf(e.z,.47f)),e,w);return ad(c,mu(e,fr*(.5f+.5f*a)));}}
#include "smart.h"
static void set(F t){/* they drift together, touch, clear; rest; and part again */
 F in=ease((t+.55f)/2.75f),ou=ease((t-5.05f)/2.55f);F q=in*(1-ou);HD=mx(1.06f,.665f,q);
 F v1=(ease((t+.56f)/2.75f)-ease((t+.54f)/2.75f))-(ease((t-5.04f)/2.55f)-ease((t-5.06f)/2.55f));SQ=.55f*v1+0;SQ=cl(fabsf(v1)*4.f,0,.06f);
 F tc=t-1.55f;/* touching */F jo=ss(0,.75f,tc)*(1-ss(6.0f,6.75f,t));KK=mx(.10f,.62f,jo);F wob=tc>0&&t<5.2f?.020f*expf(-tc*1.7f)*sinf(tc*9.f):0;HD+=wob;
 CF2=-.35f+2.65f*ease((tc-.0f)/1.45f)*(1-ease((t-5.0f)/1.75f));GL=ease((tc-.0f)/1.7f)*(1-ease((t-5.1f)/2.0f));
 V C=v(.0f,.24f,0);CA=v(C.x-AXX*HD,C.y-AXY*HD,.10f);CB=v(C.x+AXX*HD,C.y+AXY*HD,.10f);JJ=C;
 cam(v(0,-1.7f,9.f),v(0,0,0),2920);CY=850;}
static V ink(void){return mv(v(.115f,.09f,.27f),v(.24f,.055f,.10f),GL);}
int main(int c,char**g){T=8;FILE*f=fopen("ic.raw","rb");IC=malloc(500000);if(fread(IC,1,500000,f)<500000)return 1;sheet("pairing.raw");return run(c,g,ink);}
