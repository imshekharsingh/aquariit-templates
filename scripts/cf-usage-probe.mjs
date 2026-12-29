import { open } from './store-cleanup.mjs'; import { readFileSync } from 'node:fs';
const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const j=async(p,b)=>{for(let i=0;i<3;i++){const r=await fetch(API+p,b?{method:'POST',headers:H,body:JSON.stringify(b)}:{headers:H});const t=await r.text();try{return JSON.parse(t)}catch{if(i==2)return{raw:t.slice(0,200)};await new Promise(s=>setTimeout(s,3000))}}};
const A=(await j('/accounts')).result[0].id,g=q=>j('/graphql',{query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`}),out={now:new Date().toISOString()};
out.s=await g(`workersInvocationsScheduled(limit:500,filter:{datetime_geq:"2026-12-29T04:00:00Z"}){scriptName cron status cpuTimeUs datetime}`);
out.h=await g(`d1QueriesAdaptiveGroups(limit:400,filter:{datetimeHour_geq:"2026-12-28T21:00:00Z"},orderBy:[sum_rowsRead_DESC]){count dimensions{query datetimeHour}sum{rowsRead}}`);
const c=await open();out.beat=await c.q('SELECT * FROM upload_beat');out.log=await c.q('SELECT * FROM upload_log ORDER BY at DESC LIMIT 24');out.pub=await c.q('SELECT reel,ch,state,at,started FROM ig_publish ORDER BY at DESC LIMIT 5');
const ap=await c.q("SELECT reel,state,day,time FROM reel_review WHERE state='approved'"),up=new Set((await c.q('SELECT id FROM reel_uploaded')).map(r=>r.id)),tp=new Set((await c.q("SELECT day FROM ig_trial WHERE state='posted'")).map(r=>'trial:'+r.day));
const keys=new Map();let cur='';do{const r=await j(`/accounts/${A}/r2/buckets/aquarii-reels/objects?per_page=1000${cur?'&cursor='+encodeURIComponent(cur):''}`);for(const o of r.result||[])keys.set(o.key,o.size);cur=r.result_info?.cursor&&r.result_info?.is_truncated!==false?r.result_info.cursor:''}while(cur);
out.r2=await g(`r2OperationsAdaptiveGroups(limit:900,filter:{datetime_geq:"2026-12-29T00:00:00Z"}){dimensions{actionType datetimeHour}sum{requests}}`);
out.r2q=await g(`r2OperationsAdaptiveGroups(limit:900,filter:{datetime_geq:"2026-12-29T06:30:00Z",actionType:"HeadObject"}){dimensions{datetimeFifteenMinutes}sum{requests}}`);
{const S='https://templates.aquariit.com/login',b=(u,p)=>({Authorization:'Basic '+Buffer.from(u+':'+p).toString('base64')}),t=async h=>{const r=await fetch(S,{headers:h,redirect:'manual'}),x=await r.text();return[r.status,r.headers.get('location'),x.length,!!r.headers.get('set-cookie'),r.headers.get('retry-after')]};
out.login={have:!!(process.env.U&&process.env.W),none:await t({}),wrong:await t(b('x-check','not-it')),right:await t(b(process.env.U,process.env.W))}}
out.store={n:keys.size,gb:[...keys.values()].reduce((a,b)=>a+b,0)/1e9};
const caps=JSON.parse(readFileSync('templates/showreels/captions.json','utf8')),plan=JSON.parse(readFileSync('design/trial-plan.json','utf8')),today='2026-12-29',need=new Map();
for(const [k,m] of Object.entries(caps))if(m&&(m.postOn||'')>=today&&!up.has(k)&&!m.sample)need.set(k,m.hidden?'hidden':'planned');
for(const [l,x] of [[plan.queue,''],[plan.reposts,'-r']])for(const q of l||[])if(q?.reel&&q.day>=today&&!tp.has('trial:'+q.day+x))need.set(q.reel,'trial '+q.day);
for(const r of ap){const t=/^trial:(\d{4}-\d\d-\d\d)(-r)?$/.exec(r.reel);const reel=t?((t[2]?plan.reposts:plan.queue)||[]).find(q=>q?.day===t[1])?.reel:r.reel;if(reel&&!up.has(r.reel)&&!tp.has(r.reel))need.set(reel,'approved '+r.day)}
const vk=[...keys.keys()].filter(k=>k.startsWith('v/')&&!k.slice(2).includes('/'));out.vs=vk.slice(0,3);out.need=[...need].map(([k,w])=>[k,w,[`v/${k}.mp4`,`v/${k}`].some(x=>keys.has(x)),[...keys.keys()].some(x=>x.startsWith('c/'+k))]);
console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).replaceAll(A,'x').padEnd(400)).toString('base64'));
