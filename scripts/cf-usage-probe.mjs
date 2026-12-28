const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const A=(await(await fetch(API+'/accounts',{headers:H})).json()).result[0].id,D=n=>new Date(Date.now()-n*864e5).toISOString().slice(0,10);
const g=async q=>(await(await fetch(API+'/graphql',{method:'POST',headers:H,body:JSON.stringify({query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`})})).json());
const out={now:new Date().toISOString(),d:await g(`w:workersInvocationsAdaptive(limit:1000,filter:{date_geq:"${D(8)}"}){dimensions{date}sum{requests}} d:d1AnalyticsAdaptiveGroups(limit:1000,filter:{date_geq:"${D(8)}"}){dimensions{date}sum{rowsRead rowsWritten}}`),h:await g(`d1AnalyticsAdaptiveGroups(limit:2000,filter:{datetimeHour_geq:"${D(2)}T00:00:00Z"}){dimensions{datetimeHour}sum{rowsRead}}`)};
for(let n=1;n>=0;n--)(out.s??=[]).push(await g(`workersInvocationsScheduled(limit:2000,filter:{datetime_geq:"${D(n)}T00:00:00Z",datetime_lt:"${D(n-1)}T00:00:00Z"}){cron status cpuTimeUs datetime}`));
console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).replaceAll(A,'x').padEnd(400)).toString('base64'));
