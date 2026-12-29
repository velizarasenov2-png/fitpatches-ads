const {chromium}=require('playwright');const fs=require('fs');const D=require('path').resolve(__dirname,'..')+'/';
(async()=>{const b=await chromium.launch();const only=process.argv.slice(2);
await Promise.all(fs.readdirSync(D+'src').filter(f=>f.endsWith('.html')&&(!only.length||only.some(o=>f.includes(o)))).map(async f=>{const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});await p.goto('file://'+D+'src/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:D+f.replace('.html','.png')});}));await b.close()})()
