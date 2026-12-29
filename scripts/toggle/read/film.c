#include "base.h"
// Mark all as read: nine glossy red blisters, pressed in one after another
static F P[9];
static F map(V p,int*m){*m=0;F o=p.z;/* sheet */ if(p.z>.75f)return p.z-.6f;
 for(int i=0;i<9;i++){F x=(i%3-1)*1.02f,y=(1-i/3)*1.02f;F dx=p.x-x,dy=p.y-y,r=sqrtf(dx*dx+dy*dy);if(r>.62f)continue;F k=P[i];/* a dome that dents, then sits as a shallow dish */
  F u=cl(r/.40f,0,1),dome=.40f*sqrtf(fmaxf(0,1-u*u)),dish=.050f*ss(1.f,.80f,u)-.060f*ss(.95f,.0f,u);F an=atan2f(dy,dx);F wr=(.006f*sinf(an*3+i*1.7f)+.005f*sinf(an*7+i*2.9f+r*9)+.004f*sinf(an*11-i*1.3f))*ss(.15f,.75f,u)*ss(1.f,.88f,u);F h=mx(dome,dish+wr,k);
  F d=(p.z-h)*mx(.52f,.80f,k);F rim=sqrtf(powf(r-.42f,2)+powf(p.z+.012f,2))-.035f;/* welded edge */F b=smin(d,rim,.05f);if(r>.44f)b=rim;if(b<o){o=b;if(r<.415f)*m=1;}}
 return o*.85f;}
static const V KEY={-.52f,.62f,.74f};
static V env(V d){F h=cl(d.y*.5f+.5f,0,1);V c=mu(mv(v(.60f,.45f,.45f),v(1.f,.97f,.95f),h),.45f);V a=nr(v(-.52f,.60f,.62f));V u=nr(cr(a,v(0,1,0))),w=cr(a,u);F q=dt(d,a);if(q>0){F x=dt(d,u)/q,y=dt(d,w)/q;c=ad(c,mu(v(1,.99f,.97f),7.5f*ss(.36f,.30f,fabsf(x))*ss(.40f,.34f,fabsf(y))));}V b=nr(v(.88f,-.30f,.30f));F k=soft(d,b,v(0,0,1),.7f,.06f,.04f);return ad(c,mu(v(1.f,.85f,.80f),3.f*k));}
static V shade(V p,V n,V d,int m,F t){V L=nr(KEY);F l=fmaxf(dt(n,L),0),a=ao(p,n,.30f),sh=shadow(ad(p,mu(n,.006f)),L,.18f);V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0);
 F rd=0;for(int i=0;i<9;i++){F r=hypotf(p.x-(i%3-1)*1.02f,p.y-(1-i/3)*1.02f);if(m==1&&r<.5f)rd=P[i];}
 V al=m==1?mv(v(.90f,.022f,.040f),v(.93f,.90f,.89f),ss(.45f,1.f,rd)):v(.93f,.90f,.89f);F wl=cl((dt(n,L)+.25f)/1.25f,0,1);V c=ml(al,ad(mu(v(1.f,.94f,.94f),.42f*(.2f+.8f*a)),mu(v(1,.97f,.94f),.72f*mx(l,wl,m==1?.6f:0)*mx(m==1?.35f:0,1,sh))));
 if(m==0){F sp=0;for(int i=0;i<9;i++){F r=hypotf(p.x-(i%3-1)*1.02f,p.y-(1-i/3)*1.02f);sp+=expf(-fmaxf(r-.42f,0)/.09f)*(1-ss(.2f,.8f,P[i]));}c=ml(c,mv(v(1,1,1),v(1.f,.66f,.66f),.5f*cl(sp,0,1)));}
 F f=(m==1?.05f:.022f)+(m==1?.75f:.3f)*powf(1-co,5);c=ad(c,mu(env(R),f*(.35f+.65f*a)));F r2=p.x*p.x*.03f+(p.y-.4f)*(p.y-.4f)*.018f;return mu(c,1.05f*expf(-r2));}
#include "smart.h"
static const int OR[9]={0,1,2,5,4,3,6,7,8};
static void set(F t){for(int k=0;k<9;k++){F u=t-(.16f+.42f*k);F a=u<=0?0:u<.10f?ss(0,.10f,u):1+.10f*expf(-(u-.10f)*14)*sinf((u-.10f)*40);F b=ease((t-5.55f-.05f*(k%3))/2.1f);P[OR[k]]=a*(1-b);}cam(v(0,-1.5f,9.f),v(0,0,.1f),2500);CY=800;}
static V ink(void){return v(.20f,.03f,.05f);}
int main(int c,char**g){T=8;sheet("read.raw");return run(c,g,ink);}
