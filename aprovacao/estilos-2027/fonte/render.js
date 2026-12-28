const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const h=path.join(__dirname,'html'),o=path.join(__dirname,'..','png');fs.mkdirSync(o,{recursive:true});
for(const f of fs.readdirSync(h).filter(f=>/^\d/.test(f)&&(!process.argv[2]||f.includes(process.argv[2])))){await p.goto('file://'+path.join(h,f));await p.waitForSelector('body[data-ok]');
await p.waitForTimeout(100);
const bad=await p.evaluate(()=>{const r=[];const w=document.createTreeWalker(document.querySelector('.s'),4);while(w.nextNode()){const n=w.currentNode;if(!n.textContent.trim()||n.parentElement.closest('style'))continue;
if(n.parentElement.closest('[style*=rotate]'))continue;const g=document.createRange();g.selectNodeContents(n);const c=g.getBoundingClientRect(),z=parseFloat(getComputedStyle(n.parentElement).fontSize);
if(c.left<40||c.right>1040||c.top<20||c.bottom>1330||z<28)r.push(n.textContent.trim().slice(0,30)+' '+[c.left,c.top,c.right,c.bottom,z].map(Math.round))}
document.querySelectorAll('img').forEach(i=>{if(!i.naturalWidth)r.push('IMG '+i.src)});return r});
await p.screenshot({path:path.join(o,f.replace('.html','.png'))});console.log(f,bad.length?bad:'ok')}
await b.close()})()
