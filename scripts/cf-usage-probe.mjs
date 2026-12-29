import { createHash, randomBytes } from 'node:crypto';
const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const j=async(p,b)=>{for(let i=0;i<3;i++){const r=await fetch(API+p,b?{method:'POST',headers:H,body:JSON.stringify(b)}:{headers:H});const t=await r.text();try{return JSON.parse(t)}catch{if(i==2)return{raw:t.slice(0,200)};await new Promise(s=>setTimeout(s,3000))}}};
const salt=randomBytes(16),hid=(s)=>s?createHash('sha256').update(salt).update(String(s)).digest('hex').slice(0,8):null;   // addresses never leave this machine
const A=(await j('/accounts')).result[0].id,now=Date.now(),out={now:new Date(now).toISOString(),win:[],n:{},src:{},keys:null,zone:[]};
const D={datasets:['cloudflare-workers']};
for(let t=now-7*864e5;t<now;t+=6*36e5){const to=Math.min(now,t+6*36e5);
 const r=await j(`/accounts/${A}/workers/observability/telemetry/query`,{queryId:'l'+t,limit:2000,timeframe:{from:Math.round(t),to:Math.round(to)},view:'events',parameters:{...D,filters:[{key:'$metadata.type',operation:'eq',type:'string',value:'cf-worker-event'},{key:'$metadata.trigger',operation:'includes',type:'string',value:'/login'}]}});
 const l=r.result?.events?.events||[];out.win.push([new Date(t).toISOString(),l.length,r.result?.events?.count,r.errors?.length?r.errors:0]);
 for(const e of l){const q=e.$workers?.event?.request||{},s=e.$workers?.event?.response?.status,h=q.headers||{},cf=q.cf||{};out.keys??=[Object.keys(q),Object.keys(h),Object.keys(cf)];
  const hr=new Date(e.timestamp||0).toISOString().slice(0,13),k=[hr,e.$metadata?.trigger?.split('?')[0],s].join(' ');out.n[k]=(out.n[k]||0)+1;
  const sk=[hid(h['cf-connecting-ip']||h['x-real-ip']),cf.country,(h['user-agent']||'').slice(0,60),q.method,s,!!h.authorization].join('|');const m=(out.src[sk]??=[0,hr,hr]);m[0]++;if(hr<m[1])m[1]=hr;if(hr>m[2])m[2]=hr;}}
const z=(await j('/zones')).result||[];for(const x of z)for(let d=0;d<8;d++){const a=new Date(now-(d+1)*864e5).toISOString(),b=new Date(now-d*864e5).toISOString();
 const r=await j('/graphql',{query:`{viewer{zones(filter:{zoneTag:"${x.id}"}){httpRequestsAdaptiveGroups(limit:200,filter:{datetime_geq:"${a}",datetime_lt:"${b}",clientRequestPath:"/login"},orderBy:[count_DESC]){count dimensions{clientRequestHTTPMethodName edgeResponseStatus clientCountryName}}}}}`});
 out.zone.push([hid(x.id),a,r.data?.viewer?.zones?.[0]?.httpRequestsAdaptiveGroups||(r.errors||[r]).map(e=>String(e.message||e.raw||e).slice(0,160))]);}
console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).replaceAll(A,'x').padEnd(400)).toString('base64'));
