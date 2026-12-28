const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2700,height:1000}});
await p.goto('file://'+path.join(__dirname,'html/prancha.html'));await p.waitForTimeout(800);await p.screenshot({path:path.join(__dirname,'..','prancha-10-modelos.png'),fullPage:true});await b.close()})()
