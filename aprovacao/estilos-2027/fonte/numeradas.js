const {chromium}=require('playwright'),path=require('path'),fs=require('fs');(async()=>{const o=path.join(__dirname,'..','numeradas');fs.mkdirSync(o,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:2288,height:800}});
for(let i=1;i<=10;i++){const n=String(i).padStart(2,'0');await p.setViewportSize({width:i<8?2288:1176,height:800});await p.goto('file://'+path.join(__dirname,`html/n${n}.html`));await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(o,`modelo-${n}.png`),fullPage:true})}await b.close()})()
