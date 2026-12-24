const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:760,height:25*280}});const f=fs.readFileSync('/tmp/w/node_modules/@fontsource/inter/files/inter-latin-300-normal.woff2').toString('base64');
let h=`<style>@font-face{font-family:I;src:url(data:font/woff2;base64,${f})}body{margin:0;background:#000;color:#fff;font:250px/280px I;font-feature-settings:'tnum','ss01'}div{position:absolute;left:0;width:760px;height:280px;text-align:center;letter-spacing:-8px}span{position:relative;top:-16px}</style>`;
for(let i=0;i<25;i++){const m=300+i*5;h+=`<div style="top:${i*280}px">${Math.floor(m/60)}<span>:</span>${String(m%60).padStart(2,'0')}</div>`}
await p.setContent(h);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'dg.png'});await b.close()})()
