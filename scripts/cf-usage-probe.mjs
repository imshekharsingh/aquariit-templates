const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const j=async(p,b)=>{const r=await fetch(API+p,b?{method:'POST',headers:H,body:JSON.stringify(b)}:{headers:H});const t=await r.text();try{return JSON.parse(t)}catch{return{raw:t.slice(0,300)}}};
const A=(await j('/accounts')).result[0].id,out={now:new Date().toISOString(),z:[]};
const zs=await j('/zones?per_page=20');out.zones=(zs.result||[]).map(z=>z.name);out.ze=zs.errors;
for(const z of zs.result||[])for(const [a,b] of [['2026-12-28T20:30:00Z','2026-12-28T22:30:00Z'],['2026-12-28T10:00:00Z','2026-12-28T12:00:00Z']])out.z.push([z.name,a,await j('/graphql',{query:`{viewer{zones(filter:{zoneTag:"${z.id}"}){httpRequestsAdaptiveGroups(limit:60,filter:{datetime_geq:"${a}",datetime_lt:"${b}"},orderBy:[count_DESC]){count dimensions{clientRequestPath clientRequestHTTPMethodName userAgent}}}}}`})]);
const now=Date.now();out.obs=await j(`/accounts/${A}/workers/observability/telemetry/query`,{queryId:'x',limit:100,timeframe:{from:now-2*36e5,to:now},view:'calculations',parameters:{datasets:['cloudflare-workers'],calculations:[{operator:'count'}],groupBys:[{type:'string',value:'$metadata.trigger'}]}});
console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).replaceAll(A,'x').padEnd(400)).toString('base64'));
