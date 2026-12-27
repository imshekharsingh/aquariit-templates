const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const A=(await(await fetch(API+'/accounts',{headers:H})).json()).result[0].id,out={now:new Date().toISOString(),s:[]};
const g=async q=>(await(await fetch(API+'/graphql',{method:'POST',headers:H,body:JSON.stringify({query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`})})).json());
const D=n=>new Date(Date.now()-n*864e5).toISOString().slice(0,10);
for(let n=4;n>=0;n--)out.s.push(await g(`workersInvocationsScheduled(limit:2000,filter:{datetime_geq:"${D(n)}T00:00:00Z",datetime_lt:"${D(n-1)}T00:00:00Z"}){cron status cpuTimeUs datetime}`));
out.e=await g(`workersInvocationsAdaptive(limit:5000,filter:{datetime_geq:"${D(2)}T00:00:00Z"}){dimensions{datetimeMinute status scriptName}sum{requests errors}}`);
console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).padEnd(400)).toString('base64'));
