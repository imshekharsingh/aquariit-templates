import { open } from './store-cleanup.mjs'; import { writeFileSync, readFileSync } from 'node:fs'; import { execFileSync } from 'node:child_process';
const API='https://api.cloudflare.com/client/v4',H={Authorization:'Bearer '+process.env.CLOUDFLARE_API_TOKEN,'Content-Type':'application/json'};
const A=(await(await fetch(API+'/accounts',{headers:H})).json()).result[0].id;
const g=async q=>(await(await fetch(API+'/graphql',{method:'POST',headers:H,body:JSON.stringify({query:`{viewer{accounts(filter:{accountTag:"${A}"}){${q}}}}`})})).json());
const S='2026-12-28T03:30:00Z',out={now:new Date().toISOString()};
out.s=await g(`workersInvocationsScheduled(limit:500,filter:{datetime_geq:"${S}"}){scriptName cron status cpuTimeUs datetime}`);
out.w=await g(`workersInvocationsAdaptive(limit:500,filter:{datetime_geq:"${S}"}){dimensions{scriptName status}sum{requests errors}quantiles{cpuTimeP50 cpuTimeP99}}`);
out.q=await g(`d1QueriesAdaptiveGroups(limit:300,filter:{datetimeHour_geq:"2026-12-28T04:00:00Z"},orderBy:[sum_rowsRead_DESC]){count dimensions{query}sum{rowsRead rowsWritten}}`);
const c=await open(),f=await c.list();out.store={n:f.length,gb:f.reduce((s,x)=>s+x.size,0)/1e9};const note=JSON.parse((await c.get('critical/ref-copies.json')).toString());
const done=f.filter(x=>/^refs\/\d+\.(mp4|mov)$/.test(x.key)&&note[/\d+/.exec(x.key)[0]]===x.etag&&x.size<4e7).sort((a,b)=>b.size-a.size);out.done=done.length;out.spare=f.filter(x=>/^c\/ref-copy/.test(x.key)).length;out.ref=[];
for(const x of [done[0],done[(done.length/2)|0],done.at(-1)]){writeFileSync('/tmp/r.mp4',await c.get(x.key));const p=execFileSync('ffprobe',['-v','error','-show_entries','stream=codec_name,width,height,avg_frame_rate:format=duration','-of','json','/tmp/r.mp4'],{encoding:'utf8'});let ok='plays to the end';try{execFileSync('ffmpeg',['-v','error','-xerror','-i','/tmp/r.mp4','-f','null','-'])}catch(e){ok='BROKEN'}
 const d=+JSON.parse(p).format.duration;const fr=[];for(const k of [.2,.7]){execFileSync('ffmpeg',['-y','-v','error','-ss',String(d*k),'-i','/tmp/r.mp4','-frames:v','1','-vf','scale=540:-2','-q:v','5','/tmp/r.jpg']);fr.push(readFileSync('/tmp/r.jpg').toString('base64'))}out.ref.push({mb:x.size/1e6,p:JSON.parse(p),ok,fr})}
console.log('USAGE w.json '+Buffer.from(JSON.stringify(out).replaceAll(A,'x').padEnd(400)).toString('base64'));
