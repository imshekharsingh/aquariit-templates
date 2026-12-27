#include "base.h"
// Typing: three glossy beads breathe in the dimples of a soft speech bubble
static F Z[3],PR;
static F ell(V p,V r){F k0=ln(v(p.x/r.x,p.y/r.y,p.z/r.z)),k1=ln(v(p.x/(r.x*r.x),p.y/(r.y*r.y),p.z/(r.z*r.z)));return k0*(k0-1)/(k1+1e-6f);}
static F map(V p,int*m){*m=0;F o=p.z+.42f;if(p.z>1.4f)return fminf(o,p.z-1.2f);{
 V q=v(fabsf(p.x),fabsf(p.y),fabsf(p.z));F b=rbox(p,v(1.52f,.72f,.42f),.40f);/* a pillow, a little fuller in the middle */(void)q;
 V a=v(-1.02f,-.52f,0),c=v(-1.42f,-1.10f,-.06f),pa=su(p,a),ba=su(c,a);F h=cl(dt(pa,ba)/dt(ba,ba),0,1);F tl=ln(su(pa,mu(ba,h)))-mx(.30f,.045f,h);b=smin(b,tl,.42f);
 /* one soft material: each dot swells out of the bubble and sinks back */for(int i=0;i<3;i++){F r=ln(su(p,v(.68f*(i-1),0,Z[i])))-.255f;b=smin(b,r,.14f);}
 if(b<o){o=b;*m=1;}}return o*.88f;}
static const V KEY={-.50f,.66f,.78f};
static V env(V d){F h=cl(d.y*.5f+.5f,0,1);V c=mu(mv(v(.42f,.26f,.70f),v(.95f,.90f,1.f),h),.45f);V a=nr(v(-.55f,.62f,.55f));V u=nr(cr(a,v(0,1,0))),w=cr(a,u);F q=dt(d,a);if(q>0){F x=dt(d,u)/q,y=dt(d,w)/q;c=ad(c,mu(v(1,.99f,.97f),7.f*ss(.34f,.29f,fabsf(x))*ss(.42f,.37f,fabsf(y))));}V b=nr(v(.92f,-.25f,.28f));F k=soft(d,b,v(0,0,1),.7f,.07f,.03f);return ad(c,mu(v(1.f,.80f,.90f),3.2f*k));}
static V shade(V p,V n,V d,int m,F t){V L=nr(KEY);F l=fmaxf(dt(n,L),0),a=ao(p,n,.45f),sh=shadow(ad(p,mu(n,.006f)),L,.17f);V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0),f=.045f+.75f*powf(1-co,5);
 if(m==1){F z0=0;for(int i=0;i<3;i++){F r=hypotf(p.x-.68f*(i-1),p.y);z0=fmaxf(z0,fmaxf(ss(.035f,.0f,ln(su(p,v(.68f*(i-1),0,Z[i])))-.255f)*ss(.12f,.22f,Z[i]),ss(.258f,.246f,r)*ss(.0f,.3f,p.z)*ss(.56f,.44f,Z[i])));}V al=mv(v(.97f,.94f,.96f),v(.20f,.035f,.78f),z0);F wl=cl((dt(n,L)+.35f)/1.35f,0,1);V c=ml(al,ad(mu(v(.84f,.80f,1.f),.42f*(.2f+.8f*a)),mu(v(1,.97f,.94f),.70f*wl*mx(.35f,1,sh))));F q=(.035f+.55f*powf(1-co,5));return ad(c,mu(env(R),q*(.3f+.7f*a)));}
 V al=v(.50f,.36f,.93f);V c=ml(al,ad(mu(v(.90f,.88f,1.f),.42f*(.2f+.8f*a)),mu(v(1,.95f,.93f),.80f*l*sh)));F r2=p.x*p.x*.04f+(p.y-.6f)*(p.y-.6f)*.022f;return mu(c,1.10f*expf(-r2));}
#include "smart.h"
static void set(F t){for(int k=0;k<3;k++){F u=fmodf(t+1.25f-k*.55f+36.f,3.6f);F a=ss(0,1.05f,u)*ss(2.1f,1.05f,u);Z[k]=.13f+.51f*a;}cam(v(0,-1.6f,9.f),v(0,-.05f,.1f),2330);CY=880;}
static V ink(void){return v(1,1,1);}
int main(int c,char**g){T=7.2f;sheet("typing.raw");return run(c,g,ink);}
