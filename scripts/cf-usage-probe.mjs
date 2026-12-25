const T=process.env.CLOUDFLARE_API_TOKEN,API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+T,'Content-Type':'application/json'};
const A=(await(await fetch(API+'/accounts',{headers:H})).json()).result[0].id;
const g=async q=>(await(await fetch(API+'/graphql',{method:'POST',headers:H,body:JSON.stringify({query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`})})).json());
const d=new Date().toISOString().slice(0,10);
const a=await g(`d1AnalyticsAdaptiveGroups(limit:100,filter:{datetimeHour_geq:"${d}T00:00:00Z"},orderBy:[datetimeHour_ASC]){dimensions{datetimeHour}sum{rowsRead rowsWritten}}`);
const b=await g(`d1QueriesAdaptiveGroups(limit:12,filter:{date_geq:"${d}"},orderBy:[sum_rowsWritten_DESC]){dimensions{query}count sum{rowsRead rowsWritten}}`);
const c=await g(`d1QueriesAdaptiveGroups(limit:12,filter:{date_geq:"${d}"},orderBy:[sum_rowsRead_DESC]){dimensions{query}count sum{rowsRead rowsWritten}}`);
console.log('USAGE w.json '+Buffer.from(JSON.stringify({a,b,c}).padEnd(400)).toString('base64'));
