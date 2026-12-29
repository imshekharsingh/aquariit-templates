const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const F=w=>fs.readFileSync('/usr/share/fonts/opentype/inter/'+w).toString('base64');
const ff=`<style>${[['R','InterDisplay-Regular'],['M','InterDisplay-Medium']].map(([n,f])=>`@font-face{font-family:${n};src:url(data:font/otf;base64,${F(f+'.otf')})}`).join('')}body{margin:0;background:#000;color:#fff}div{position:absolute;white-space:nowrap;text-align:center}</style>`;
const p=await b.newPage({viewport:{width:1080,height:1920}});const go=async(h,f,w,H)=>{await p.setViewportSize({width:w,height:H});await p.setContent(ff+h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:f})};
const CY=960,R=338;let n='';for(let i=1;i<=12;i++){const a=i*Math.PI/6;n+=`<div style="left:${540+R*Math.sin(a)-60}px;top:${CY-R*Math.cos(a)-30}px;width:120px;font:400 40px/60px R">${i}</div>`}
await go(n,'num.png',1080,1920);
await go(`<div style="left:0;width:1080px;top:216px;font:400 64px/78px M;letter-spacing:-1px">Stop it at your time</div><div style="left:0;width:1080px;top:1412px;font:400 40px/54px R">How close can you get?</div>`,'title.png',1080,1920);
/* 144 times, 12 x 12 cells of 520 x 220 */
for(let h=0;h<12;h++){let s='';for(let m=0;m<12;m++)s+=`<div style="left:0;top:${m*260}px;width:760px;height:260px;font:400 262px/260px R;font-feature-settings:'tnum','ss01' 0;letter-spacing:-7px">${h||12}<span style="position:relative;top:-18px">:</span>${String(m*5).padStart(2,'0')}</div>`;await go(s,'t'+h+'.png',760,3120)}
await b.close()})()
