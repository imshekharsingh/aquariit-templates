// Every movement of the "Spit. Don't rinse." film (Turns Out), worked out once: brush, glass, water, foam, the tooth settling. The approved layout draft, unchanged.
// node tooth_moves.mjs > moves.json   units: 100 = 1 in the scene, y down, 0,0 = middle of the tooth. tooth.py draws it.
const W=720,FPS=24;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),es=x=>{x=cl(x);return x*x*(3-2*x)},seg=(t,a,b)=>es((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k;
let sd=11;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const topY=x=>{const a=Math.abs(x);return -207+14*Math.cos(Math.PI*Math.min(a,100)/100)+(a>130?((a-130)/60)**2*72:0)};
// ---- time plan
const P={b1:[-.3,2.0],g1:[2.35,5.0],b2:[5.3,7.35],g2:[7.7,10.0],end:13.4};
// brush: strokes across the crown
function brush(t){for(const[a,b]of[P.b1,P.b2])if(t>a-.05&&t<b+.6){const u=t-a;const inn=a<0?1:seg(u,0,.4),out=seg(t,b,b+.5);
  const ph=(u-.3)*Math.PI*2*1.35;const x=Math.sin(ph)*112,v=Math.cos(ph)*112*Math.PI*2*1.35*(1-out)*(u>.25||a<0?1:0);
  return{on:inn>=1&&out<=0,x:mix(620,x,inn)+out*620,y:-(1-inn)*120-out*150,v:v*inn,press:inn*(1-out),u}}return null}
const buildP=t=>t<5?cl(.25+.75*t/1.9):0, build2=t=>cl((t-5.75)/1.45);
const washP=t=>cl((t-3.25)/1.15);
// glass: lip position, tilt
function glass(t){let x,y,a=0,lev=1;
 if(t>P.g1[0]&&t<P.g1[1]+.5){const k=seg(t,2.35,2.95),o=seg(t,4.55,5.1);a=mix(0,-1.5,seg(t,2.85,3.3))+1.35*seg(t,4.3,4.75);const gap=1-seg(t,2.85,3.25);x=mix(560,150,k)+o*420+36*gap;y=mix(-440,-352,k)-o*40-26*gap;lev=1-.93*seg(t,3.1,4.35);return{x,y,a,lev,pour:t>3.1&&t<4.4}}
 if(t>P.g2[0]&&t<P.g2[1]+.8){const k=seg(t,7.7,8.4),hes=Math.sin((t-8.7)*7)*.03*seg(t,8.6,8.8)*(1-seg(t,9.3,9.5));const tl=seg(t,8.35,8.95)*(1-seg(t,9.35,9.75));a=-.62*tl+hes;const o=seg(t,9.5,10.75);a+=.14*o;x=mix(560,186,k)+o*420;y=mix(-440,-378,k)-o*55;return{x,y,a,lev:.97,pour:false,near:tl}}
 return null}
// ---- small simulation: foam, drops, tooth spring, water slosh
let S;function reset(){sd=11;S={f:[],d:[],sw:0,swv:0,sq:0,sqv:0,sl:0,slv:0,ga:0,gx:0,pud:0,lag:0,n:0,m:0}}
function edge(u){ // point on the crown outline, u -1..1 : from the left side over the top to the right side
 const a=Math.abs(u),s=Math.sign(u)||1;if(a<.62){const x=u/.62*178;return[x,topY(x)]}const k=(a-.62)/.38;return[s*(190-k*k*30),mix(-130,90,k)]}
function step(t){const dt=1/FPS,b=brush(t),G=glass(t);
 const tx=(b&&b.on?b.v/15000:0)+(G&&G.pour&&t>3.2?Math.sin(t*38)*.012:0)+(G&&G.near?-.075*G.near:0);
 S.swv+=((tx-S.sw)*190-S.swv*13)*dt;S.sw+=S.swv*dt;
 const ps=(b&&b.on?.022+.012*Math.cos(t*17):0)+(G&&G.pour&&t>3.2?.035:0);S.sqv+=((ps-S.sq)*260-S.sqv*12)*dt;S.sq+=S.sqv*dt;
 if(G){const ax=(G.x-(S.gx||G.x))/dt;const ac=(ax-(S.gv||0));S.gv=ax;S.gx=G.x;S.slv+=(-S.sl*120-S.slv*4.5-ac*.035)*dt;S.sl+=S.slv*dt}else{S.gx=0;S.gv=0;S.sl=0;S.slv=0}
 if(b){S.lag+=((b.on?b.v:0)*.045-S.lag)*.45}
 if(b&&b.on&&b.u>.0){for(let i=0;i<3;i++){const x=b.x+(rnd()-.5)*150;if(Math.abs(x)<185&&S.f.length<230)S.f.push({u:x/178*.62,o:rnd()*26,r:0,R:7+rnd()*17,sl:.0,sp:rnd(),id:S.n++,fall:0,x:0,y:0,vx:0,vy:0})}
  if(rnd()<.35)S.d.push({id:S.m++,x:b.x+(rnd()-.5)*120,y:-225,vx:b.v*.35+(rnd()-.5)*220,vy:-160-rnd()*230,r:3+rnd()*6,k:'f'})}
 const wash=G&&G.pour&&t>3.25;const spit=t>9.63&&t<11;if(spit&&!S.sp){S.sp=1;S.swv-=1.5;S.sqv+=1.6}
 for(const f of S.f){f.r+=(f.R-f.r)*.18;if(!f.fall){const s=Math.sign(f.u)||1;
   if(wash&&rnd()<.09+.1*washP(t)){f.fall=1;const e=edge(f.u);f.x=e[0];f.y=e[1]-f.o;f.vx=s*(90+rnd()*260);f.vy=-120*rnd()}
   else if(spit&&t>9.63+(f.u+1)*.05){f.fall=1;const e=edge(f.u);f.x=e[0];f.y=e[1]-f.o;f.vx=-430-f.sp*420;f.vy=-330-rnd()*330}
   else f.u+=s*dt*.012*(Math.abs(f.u)>.3?1:0)}
  else{f.vy+=1500*dt;f.x+=f.vx*dt;f.y+=f.vy*dt;if(f.y>255-f.r*.5){f.y=255-f.r*.5;f.vy=0;f.vx*=.8;f.R*=.9;if(f.R<2)f.dead=1}}}
 S.f=S.f.filter(f=>!f.dead);
 if(wash){for(let i=0;i<7;i++){const s=rnd()<.5?-1:1;S.d.push({id:S.m++,x:(rnd()-.5)*90+20,y:-205,vx:s*(70+rnd()*420),vy:-rnd()*520-60,r:3+rnd()*9,k:'w'})}
  for(let i=0;i<2;i++){const s=rnd()<.5?-1:1;S.d.push({id:S.m++,x:s*(150+rnd()*25),y:100+rnd()*60,vx:s*rnd()*60,vy:80,r:5+rnd()*8,k:rnd()<.45*(1-washP(t))+.1?'c':'w'})}}
 if(t>4.4&&t<5.6&&rnd()<.35){const s=rnd()<.5?-1:1;S.d.push({id:S.m++,x:s*(86+(rnd()-.5)*30),y:255-rnd()*40,vx:s*30,vy:0,r:3+rnd()*5,k:'w'})}
 for(const d of S.d){d.vy+=1700*dt;d.x+=d.vx*dt;d.y+=d.vy*dt;if(d.y>262){d.y=262;if(d.vy>300&&d.r>5&&!d.b){d.vy*=-.22;d.vx*=.5;d.r*=.6;d.b=1}else d.dead=1}}
 S.d=S.d.filter(d=>!d.dead&&d.x<460&&d.x>-460);
 S.pud+=((wash?1:0)*1.1-S.pud*(t>4.6?.75:.1))*dt}

reset();for(let i=Math.round(-.3*FPS);i<0;i++)step(i/FPS);
const r=(x)=>Math.round(x*10)/10,out=[];
for(let n=0;n<Math.round(P.end*FPS);n++){const t=n/FPS;step(t);const b=brush(t),G=glass(t);
 out.push({t,sw:S.sw,sq:S.sq,lag:S.lag,pud:S.pud,bp:t>5.2?build2(t):buildP(t),wp:t>5.2?0:washP(t),two:t>5.2,
  brush:b&&{x:b.x,y:-302+b.y,tilt:b.v/9500-.03,press:b.press,lag:S.lag},glass:G&&{x:G.x,y:G.y,a:G.a,lev:G.lev,sl:cl(S.sl*.02,-.25,.25),pour:!!G.pour},
  stream:[seg(t,3.1,3.27),seg(t,4.28,4.5)],sheet:[seg(t,3.24,3.75),seg(t,4.4,5.05)],
  foam:S.f.map(f=>{if(f.fall)return[f.id,1,r(f.x),r(f.y),r(f.r),0];return[f.id,0,Math.round(f.u*1000)/1000,r(f.o),r(f.r),0]}),
  drops:S.d.map(d=>[d.id,r(d.x),r(d.y),r(d.r),d.k,r(d.vx),r(d.vy)])})}
console.log(JSON.stringify(out));
