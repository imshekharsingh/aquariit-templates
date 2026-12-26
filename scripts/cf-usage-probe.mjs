const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const A=(await(await fetch(API+'/accounts',{headers:H})).json()).result[0].id,d=new Date().toISOString().slice(0,10),out={now:new Date().toISOString()};
const g=async q=>(await(await fetch(API+'/graphql',{method:'POST',headers:H,body:JSON.stringify({query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`})})).json());
const L=await Promise.all([g(`d1AnalyticsAdaptiveGroups(limit:2000,filter:{datetimeHour_geq:"${d}T00:00:00Z"},orderBy:[datetimeMinute_ASC]){dimensions{datetimeMinute}sum{rowsRead rowsWritten}}`),
 g(`d1QueriesAdaptiveGroups(limit:5000,filter:{datetimeHour_geq:"${d}T00:00:00Z"},orderBy:[sum_rowsRead_DESC]){dimensions{query datetimeMinute}count sum{rowsRead}}`)]);
out.a=L[0];out.q=L[1];console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).padEnd(400)).toString('base64'));
const F=[];let cur='';do{const l=await(await fetch(`${API}/accounts/${A}/r2/buckets/aquarii-reels/objects?per_page=1000${cur?'&cursor='+encodeURIComponent(cur):''}`,{headers:H})).json();F.push(...l.result.map(o=>[o.key,o.size,o.last_modified]));cur=l.result_info?.is_truncated?l.result_info.cursor:''}while(cur);
console.log('FILES r.json '+Buffer.from(JSON.stringify(F).padEnd(400)).toString('base64'));
