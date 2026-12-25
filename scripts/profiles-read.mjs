const b=async(u)=>{const r=await fetch(u);return Buffer.from(await r.arrayBuffer()).toString('base64');};
const j=await (await fetch('https://graph.instagram.com/me?fields=username,profile_picture_url&access_token='+encodeURIComponent(process.env.INSTAGRAM_TOKEN_5))).json();
if(j.profile_picture_url){const x=await b(j.profile_picture_url);console.log('PIC ig '+x);}else console.log('PIC ig none');
const t=await (await fetch('https://www.youtube.com/@re.toggle',{headers:{Cookie:'SOCS=CAI'}})).text();
const o=(t.match(/property="og:image" content="([^"]+)"/)||[])[1];console.log('PIC yt '+(o?await b(o.replace(/=s\d+/,'=s160')):'none'));
const bn=(t.match(/"imageBannerViewModel":\{"image":\{"sources":\[\{"url":"([^"]+)"/)||[])[1];console.log('PIC banner '+(bn?await b(bn.replace(/=w\d+.*/,'=w640')):'none'));
