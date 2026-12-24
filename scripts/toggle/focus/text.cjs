const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const f=w=>fs.readFileSync(`/tmp/w/node_modules/@fontsource/inter/files/inter-latin-${w}-normal.woff2`).toString('base64');
const st=`<style>${[400,500,600].map(w=>`@font-face{font-family:I;font-weight:${w};src:url(data:font/woff2;base64,${f(w)})}`).join('')}body{margin:0;background:#000;color:#fff;font-family:I;text-align:center}.t{position:absolute;left:0;width:1080px}</style>`;
const s=async(k,h)=>{await p.setContent(st+h);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:k+'.png'})};
await s('ta','<div class="t" style="top:1452px;font-size:58px;font-weight:500;letter-spacing:-1.8px">Focus</div>');
// the scale: numbers engraved round the ring, one 1200 px square, turned by the film
const n=[['0.3',-112],['0.4',-92],['0.5',-73],['0.7',-54],['1',-37],['1.5',-20],['2',-4],['3',14],['5',34],['10',56],['∞',84]];
let h='<svg width="1200" height="1200" style="position:absolute;left:0;top:0" font-family="I" font-weight="500" fill="#fff" text-anchor="middle">';
for(const[t,a]of n)h+=`<text transform="translate(600 600) rotate(${a}) translate(0 -484)" font-size="${t=='∞'?58:38}" dy="${t=='∞'?6:0}" letter-spacing="-.5">${t}</text><rect x="-1.6" y="-462" width="3.2" height="16" transform="translate(600 600) rotate(${a})"/>`;
for(let a=100;a<250;a+=30)h+='';
h+='</svg>';await p.setViewportSize({width:1200,height:1200});await s('dg',h);await b.close()})()
