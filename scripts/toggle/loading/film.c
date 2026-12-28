#include "base.h"
// Loading: a bead of thick blue paint runs round a groove until its two ends meet
static F S0,EE,RP,TM;static int DG;static unsigned char*NM;
static F groove(F r){return .085f*ss(.262f,.150f,fabsf(r-1.f));}
#define TAU 6.2831853f
static F cap(V p,F an,F R){V c=v(sinf(an),cosf(an),.018f),q=su(p,c);q.z*=1.32f;return (ln(q)-R)*.74f;}
static F map(V p,int*m){F r=sqrtf(p.x*p.x+p.y*p.y);F plate=(p.z+groove(r))*.72f;*m=1;if(fabsf(r-1)>.60f)return plate;F a=atan2f(p.x,p.y)/TAU;F u=a-S0;u-=floorf(u);F L=EE-S0,g=1-L;F R0=.176f+.004f*sinf(a*TAU*3+.6f),op=ss(.0f,.10f,g);
 /* paint has weight: a fat front and a thin tail, which even out once they meet */F fr=.040f*op,ta=-.016f*op;F d;
 if(g<=.0005f){d=cap(p,a*TAU,R0+RP*sinf(a*TAU*2-TM*6)*.5f+RP*expf(-powf((a>.5f?a-1:a)*TAU/.6f,2)));}
 else{F s=u;if(u>L)s=(u-L<1-u)?L:0;F hd=expf(-powf((L-s)*TAU/.42f,2)),tl=expf(-powf(s*TAU/.5f,2));d=cap(p,(s+S0)*TAU,R0+fr*hd+ta*tl);
  if(g<.20f){F k=.20f*ss(.13f,.03f,g)+.0001f;F oth=(s>L*.5f)?S0:EE;if(k>.001f)d=smin(d,cap(p,oth*TAU,R0+(s>L*.5f?ta:fr)),k);}}
 F o=plate;if(d<o+.02f){o=smin(o,d,.02f);if(d<plate)*m=2;}return o;}
static const V KEY={-.52f,.62f,.80f};
static V env(V d){F h=cl(d.z,0,1);V c=mu(mv(v(.60f,.60f,.64f),v(.30f,.36f,.50f),h),.60f);/* a tall window with a bar across it, and a long strip on the far side */
 V a=nr(v(-.62f,.60f,.60f));V u=nr(cr(a,v(0,0,1))),w=cr(a,u);F kk=dt(d,a);if(kk>0){F x=dt(d,u)/kk,y=dt(d,w)/kk;F k=ss(.50f,.46f,fabsf(x))*ss(.36f,.32f,fabsf(y))*(1-ss(.045f,.025f,fabsf(x)));c=ad(c,mu(v(1,.99f,.97f),7.5f*k));}
 V b=nr(v(.80f,-.35f,.42f));F k=soft(d,b,nr(cr(b,v(0,0,1))),.95f,.05f,.02f);return ad(c,mu(v(.90f,.95f,1.f),5.f*k));}
static V shade(V p,V n,V d,int m,F t){V L=nr(KEY);F l=fmaxf(dt(n,L),0),sh=shadow(ad(p,mu(n,.004f)),L,.16f),a=ao(p,n,.30f);V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0);
 if(m==2){V al=v(.004f,.030f,.52f);V c=ml(al,ad(mu(v(.75f,.80f,.95f),.55f*a),mu(v(1,.97f,.92f),1.0f*l*sh)));F th=0;int q;for(int i=1;i<=3;i++)th+=cl(map(ad(p,mu(L,-.0f+.05f*i)),&q)/(.05f*i),0,1)/3;c=ad(c,mu(v(.01f,.09f,.50f),.35f*th));F f=.055f+.80f*powf(1-co,5);V e=env(R);F rs=R.z<0?.35f:1;return ad(c,mu(e,f*rs*(.5f+.5f*a)));}
 V al=v(1.f,.735f,.125f);F r=sqrtf(p.x*p.x+p.y*p.y);
 V am=ad(mu(v(.93f,.96f,1.f),.47f*(.25f+.75f*a)),mu(v(1.f,.965f,.92f),.80f*l*sh));/* blue light spills from the paint */
 F an=atan2f(p.x,p.y)/TAU-S0;an-=floorf(an);F LL=EE-S0;F on=an<LL?1:expf(-fminf(an-LL,1-an)*TAU*7);F sp=expf(-fabsf(r-1.f)/.16f)*on;am=ml(am,mv(v(1,1,1),v(.42f,.62f,1.35f),.60f*sp));
 V c=ml(al,am);if(m==1){c=ad(c,mu(env(R),.022f+.25f*powf(1-co,5)));if(r<.72f){F X=p.x*610+500,Y=-p.y*610+200;int i=X,j=Y;if(i>=0&&j>=0&&i<999&&j<399){F u=X-i,w=Y-j;unsigned char*z=NM+DG*400000L+j*1000+i;F q=mx(mx(z[0],z[1],u),mx(z[1000],z[1001],u),w)/255;c=mv(c,v(.006f,.014f,.085f),q);}}}
 c=mu(c,1.04f*expf(-((p.x-.5f)*(p.x-.5f)*.020f+(p.y-.8f)*(p.y-.8f)*.022f)));return c;}
#include "smart.h"
static void set(F t){/* it runs round, the ends meet and even out, the full ring rests; then its tail runs after its head */
 EE=.24f+.76f*ease((t-.02f)/4.6f);S0=0;F b=ease((t-6.5f)/2.45f);if(t>6.5f){S0=b;EE=1+.24f*ss(.35f,1.f,b);}if(EE-S0>.9985f)EE=S0+1;TM=t;F w=t-3.95f;RP=0;w=t-4.05f;(void)w;F z=t-4.2f;RP=z>0&&t<6.5f?.030f*ss(0,.12f,z)*expf(-z*2.0f)*cosf(z*8.f):0;
 DG=(EE-S0)*100+.5f;if(DG>100)DG=100;cam(v(0,-3.0f,7.9f),v(0,0,0),2920);CY=850;}
static V ink(void){return v(.03f,.05f,.26f);}
int main(int c,char**g){T=9;FILE*f=fopen("num.raw","rb");NM=malloc(101*400000L);if(fread(NM,1,101*400000L,f)<101*400000L)return 1;sheet("loading.raw");return run(c,g,ink);}
