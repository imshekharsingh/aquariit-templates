const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const A=(await(await fetch(API+'/accounts',{headers:H})).json()).result[0].id,d=new Date().toISOString().slice(0,10),out={now:new Date().toISOString()};
const g=async q=>(await(await fetch(API+'/graphql',{method:'POST',headers:H,body:JSON.stringify({query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`})})).json());
const L=await Promise.all([g(`d1AnalyticsAdaptiveGroups(limit:2000,filter:{datetimeHour_geq:"${d}T00:00:00Z"},orderBy:[datetimeMinute_ASC]){dimensions{datetimeMinute}sum{rowsRead rowsWritten}}`),
 g(`d1QueriesAdaptiveGroups(limit:5000,filter:{datetimeHour_geq:"${d}T00:00:00Z"},orderBy:[sum_rowsRead_DESC]){dimensions{query datetimeMinute}count sum{rowsRead}}`)]);
out.a=L[0];out.q=L[1];console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).padEnd(400)).toString('base64'));
