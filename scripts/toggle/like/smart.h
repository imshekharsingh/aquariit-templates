static F T;static void set(F t);
static unsigned char ED[W*H];
static void smart(void){trace(1);
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){F m=0;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){int a=x+i,b=y+j;if(a<0||b<0||a>=W||b>=H)continue;for(int k=0;k<3;k++)m=fmaxf(m,fabsf(B[(b*W+a)*3+k]-B[(y*W+x)*3+k]));}ED[y*W+x]=m>.016f;}
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++)if(ED[y*W+x]){V s=v(0,0,0);for(int q=0;q<9;q++){V c=ray(x+(q%3+.5f)/3,y+(q/3+.5f)/3);s=ad(s,v(fminf(c.x,2.f),fminf(c.y,2.f),fminf(c.z,2.f)));}F*p=B+(y*W+x)*3;p[0]=s.x/9;p[1]=s.y/9;p[2]=s.z/9;}}
static int run(int c,char**g,V(*ink)(void)){unsigned char*o=malloc(W*H*3);int n=T*30+.5f;if(atof(g[1])<0){for(int i=0;i<n;i++){set(i/30.f);smart();out(o,i,ink());fwrite(o,1,W*H*3,stdout);}}else for(int i=1;i<c;i++){set(atof(g[i]));smart();out(o,i,ink());fwrite(o,1,W*H*3,stdout);}return 0;}
