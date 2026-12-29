const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const A=(await(await fetch(API+'/accounts',{headers:H})).json()).result[0].id;
const g=async q=>{for(let i=0;i<5;i++){try{const j=await(await fetch(API+'/graphql',{method:'POST',headers:H,body:JSON.stringify({query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`})})).json();if(j.data)return j;if(i==4)return j}catch{}await new Promise(r=>setTimeout(r,3000))}};
const out={now:new Date().toISOString(),h:[]};
out.r=await g(`workersInvocationsAdaptive(limit:3000,filter:{datetime_geq:"2026-12-27T00:00:00Z"}){dimensions{scriptName datetimeHour}sum{requests}}`);
out.d=await g(`d1AnalyticsAdaptiveGroups(limit:200,filter:{date_geq:"2026-12-27"}){dimensions{datetimeHour}sum{rowsRead readQueries}}`);
for(let t=Date.parse('2026-12-27T00:00:00Z');t<Date.now();t+=36e5){const h=new Date(t).toISOString().slice(0,19)+'Z';out.h.push([h,await g(`d1QueriesAdaptiveGroups(limit:12,filter:{datetimeHour:"${h}"},orderBy:[sum_rowsRead_DESC]){count dimensions{query}sum{rowsRead}}`)])}
console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).replaceAll(A,'x').padEnd(400)).toString('base64'));
