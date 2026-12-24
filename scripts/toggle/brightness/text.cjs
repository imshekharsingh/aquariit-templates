const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const f=w=>fs.readFileSync(`/tmp/w/node_modules/@fontsource/inter/files/inter-latin-${w}-normal.woff2`).toString('base64');
const st=`<style>${[300,400,500].map(w=>`@font-face{font-family:I;font-weight:${w};src:url(data:font/woff2;base64,${f(w)})}`).join('')}body{margin:0;background:#000;color:#fff;font-family:I;text-align:center}div{position:absolute;left:0;width:1080px}</style>`;
const s=async(k,h)=>{await p.setContent(st+h);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:k+'.png'})};
const m=(a,b)=>`<div style="top:1296px;font-size:58px;font-weight:500;letter-spacing:-1.8px">${a}</div><div style="top:1362px;font-size:34px;font-weight:400;letter-spacing:-.3px;opacity:.6">${b}</div>`;
await s('ta',m('Brightness',''));
await b.close();return;let h='';for(let i=0;i<25;i++)h+=`<div style="left:${(i%3)*360}px;top:${Math.floor(i/3)*200}px;width:360px;height:200px;line-height:200px;font-size:160px;font-weight:300;letter-spacing:-8px;font-feature-settings:'tnum'"><span style="position:relative">${i}<span style="position:absolute;left:100%;top:0;font-size:96px;line-height:160px;font-weight:300">°</span></span></div>`;
await p.setViewportSize({width:1080,height:1800});await s('dg',h);await b.close()})()
