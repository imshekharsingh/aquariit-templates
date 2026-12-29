#include "base.h"
// Like: a flat, pale heart fills with air until it is a tight, glossy balloon
static F PU;static F K;/* 0 flat .. 1 full */
/* the classic smooth heart surface, squeezed flat when empty */
static F heart(V p,F g,F sq){V q=v(p.x/g,(p.y+.10f)/g,p.z/(g*sq));F r=ln(q);F b=q.x*q.x+.10f*q.z*q.z+.0025f,cb=cbrtf(b),k=q.y/(3*cb*cb);F f=q.x*q.x+2.1f*q.z*q.z+q.y*q.y-1-cb*q.y;V G=v(2*q.x-2*q.x*k,2*q.y-cb,(4.2f*q.z-.20f*q.z*k)/sq);F d=f/(ln(G)+.12f);d*=.80f;F far=(r-1.7f)*fminf(sq,1);return mx(d,far,ss(1.7f,2.7f,r))*g;}
static F map(V p,int*m){*m=0;F o=p.z+.34f;F sq=mx(.20f,1.02f,K),g=mx(.92f,1.13f,K)*(1+PU);F d=heart(p,g,sq);if(d<o){o=d;*m=1;}return o;}
static F shadow2(V p,V l,F k){F s=1;int m;F j=hs(p.x*9000,p.y*9000);for(int i=0;i<90;i++){F t=.02f+(i+j)*.026f;F h=map(ad(p,mu(l,t)),&m);if(m==0&&p.z+l.z*t>1.f)break;s=fminf(s,.5f+.5f*h/(k*t+.004f));if(s<=0)return 0;}s=cl(s,0,1);return s*s*(3-2*s);}
static const V KEY={-.50f,.66f,.80f};
static V env(V d){F h=cl(d.y*.5f+.5f,0,1);V c=mu(mv(v(.75f,.10f,.13f),v(1.f,.86f,.82f),h),.42f);V a=nr(v(-.60f,.62f,.52f));F q=soft(d,a,nr(v(.72f,.69f,0)),.62f,.13f,.10f);c=ad(c,mu(v(1,.98f,.96f),6.5f*q));V b=nr(v(.86f,-.42f,.30f));F k=soft(d,b,nr(v(.40f,.90f,.0f)),.75f,.05f,.05f);return ad(c,mu(v(1.f,.75f,.65f),3.5f*k));}
static V shade(V p,V n,V d,int m,F t){V L=nr(KEY);F l=fmaxf(dt(n,L),0),a=ao(p,n,m?.35f:.30f),sh=shadow2(ad(p,mu(n,.006f)),L,.20f);V R=su(d,mu(n,2*dt(d,n)));F co=fmaxf(-dt(d,n),0);F c1=ss(.10f,.75f,K);
 if(m==1){V al=mv(v(.90f,.52f,.47f),v(.86f,.018f,.040f),c1);F wl=cl((dt(n,L)+.35f)/1.35f,0,1);V c=ml(al,ad(mu(v(1.f,.86f,.86f),.40f*(.3f+.7f*a)),mu(v(1,.96f,.93f),.85f*wl*mx(.5f,1,sh))));c=ad(c,mu(v(1.f,.10f,.06f),.16f*c1*powf(1-co,1.5f)));F f=mx(.02f,.07f,c1)+.80f*powf(1-co,5);return ad(c,mu(env(R),f*(.4f+.6f*a)*mx(.5f,1,c1)));}
 V al=mv(v(.93f,.80f,.74f),v(1.f,.42f,.34f),c1);V c=ml(al,ad(mu(v(1.f,.92f,.92f),.42f*(.15f+.85f*a)),mu(v(1,.96f,.92f),.74f*l*sh)));c=ad(c,mu(v(.75f,.05f,.05f),.26f*c1*(1-sh)*(.3f+.7f*a)));F r2=p.x*p.x*.04f+(p.y-.4f)*(p.y-.4f)*.022f;return mu(c,1.08f*expf(-r2));}
#include "smart.h"
static F th(F x){return x<=0?0:ss(0,.11f,x)*expf(-fmaxf(x-.11f,0)*5.2f);}
static void set(F t){PU=(.036f*th(t-2.72f)+.022f*th(t-3.02f)+.036f*th(t-3.86f)+.022f*th(t-4.16f))*(1-ss(4.7f,5.1f,t));/* one long breath in, a rest, one long breath out */F a=ease((t-.12f)/2.5f),w=0,b=ease((t-5.0f)/2.5f);K=a*(1-b)+w;cam(v(0,-.9f,9.f),v(0,0,.15f),2700);CY=880;}
static V ink(void){return mv(v(.36f,.10f,.09f),v(.32f,.01f,.02f),K);}
int main(int c,char**g){T=8;sheet("like.raw");if(c>3&&atof(g[1])<-1){unsigned char*o=malloc(W*H*3);for(int i=atoi(g[2]);i<atoi(g[3]);i++){set(i/30.f);smart();out(o,i,ink());fwrite(o,1,W*H*3,stdout);}return 0;}return run(c,g,ink);}
