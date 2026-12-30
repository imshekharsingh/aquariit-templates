const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const j=async(p,b)=>{for(let i=0;i<3;i++){const r=await fetch(API+p,b?{method:'POST',headers:H,body:JSON.stringify(b)}:{headers:H});const t=await r.text();try{return JSON.parse(t)}catch{if(i==2)return{raw:t.slice(0,3000)};await new Promise(s=>setTimeout(s,3000))}}};
const A=(await j('/accounts')).result[0].id,g=q=>j('/graphql',{query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`}),out={now:new Date().toISOString()};
out.s=await g(`workersInvocationsScheduled(limit:3000,filter:{datetime_geq:"2026-12-29T00:00:00Z"}){scriptName status cpuTimeUs datetime}`);
out.h=await g(`d1QueriesAdaptiveGroups(limit:3000,filter:{datetimeHour_geq:"2026-12-29T00:00:00Z"},orderBy:[sum_rowsRead_DESC]){count dimensions{query datetimeHour}sum{rowsRead}}`);
out.d=await g(`d1AnalyticsAdaptiveGroups(limit:20,filter:{date_geq:"2026-12-27"},orderBy:[date_ASC]){dimensions{date}sum{rowsRead rowsWritten}}`);
out.r2=await g(`r2OperationsAdaptiveGroups(limit:1000,filter:{datetime_geq:"2026-12-29T00:00:00Z"}){dimensions{actionType datetimeHour}sum{requests}}`);
out.m=await g(`r2OperationsAdaptiveGroups(limit:1000,filter:{date_geq:"2026-12-01"}){dimensions{actionType date}sum{requests}}`);
out.st=await g(`r2StorageAdaptiveGroups(limit:40,filter:{date_geq:"2026-12-25"},orderBy:[date_ASC]){dimensions{date bucketName}max{payloadSize objectCount}}`);
out.w=await g(`workersInvocationsAdaptive(limit:200,filter:{date_geq:"2026-12-23"}){dimensions{scriptName date}sum{requests errors}}`);
const sc=await j(`/accounts/${A}/workers/scripts`);out.sc=(sc.result||[]).map(x=>[x.id,x.created_on,x.modified_on,x.has_assets,x.usage_model]);out.code={};
for(const n of ['httpbin-proxy','aquariit-lookup','aquariit-origin-worker']){const c=await j(`/accounts/${A}/workers/scripts/${n}`),s=await j(`/accounts/${A}/workers/scripts/${n}/settings`),d=await j(`/accounts/${A}/workers/scripts/${n}/subdomain`);out.code[n]={src:c.raw||JSON.stringify(c).slice(0,500),bind:(s.result?.bindings||[]).map(b=>[b.type,b.name]),sub:d.result}}
console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).replaceAll(A,'x').padEnd(400)).toString('base64'));
