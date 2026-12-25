const T=process.env.CLOUDFLARE_API_TOKEN,API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+T,'Content-Type':'application/json'};
const A=(await(await fetch(API+'/accounts',{headers:H})).json()).result[0].id;
const g=async q=>(await(await fetch(API+'/graphql',{method:'POST',headers:H,body:JSON.stringify({query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`})})).json());
const d=new Date().toISOString().slice(0,10);
const out={};
for (const dim of ['datetimeMinute','datetimeFiveMinutes','datetimeFifteenMinutes']) out[dim]=await g(`d1AnalyticsAdaptiveGroups(limit:1000,filter:{datetimeHour_geq:"${d}T03:00:00Z"},orderBy:[${dim}_ASC]){dimensions{${dim}}sum{rowsRead rowsWritten}}`);
for (const dim of ['datetimeHour','datetimeMinute']) out['q'+dim]=await g(`d1QueriesAdaptiveGroups(limit:3000,filter:{datetimeHour_geq:"${d}T00:00:00Z"},orderBy:[sum_rowsRead_DESC]){dimensions{query ${dim}}count sum{rowsRead rowsWritten}}`);
console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).padEnd(400)).toString('base64'));
