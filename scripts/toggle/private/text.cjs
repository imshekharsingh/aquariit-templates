const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:130}});const F=w=>fs.readFileSync(`/tmp/w/node_modules/@fontsource/inter/files/inter-latin-${w}-normal.woff2`).toString('base64');
const st=`<style>${[400,500,600].map(w=>`@font-face{font-family:I;font-weight:${w};src:url(data:font/woff2;base64,${F(w)})}`).join('')}body{margin:0;background:#000;color:#fff;font-family:I}div{position:absolute}</style>`;
await p.setContent(st+`<div style="width:1080px;text-align:center;top:10px;line-height:110px;font-size:84px;font-weight:600;letter-spacing:-2px">Private</div>`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'tx.png'});
await b.close()})()
