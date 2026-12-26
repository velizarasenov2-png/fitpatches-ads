const {chromium}=require('playwright');const p=require('path');(async()=>{const b=await chromium.launch();
const g=await b.newPage({viewport:{width:741,height:268},deviceScaleFactor:6});const u='file://'+p.join(__dirname,'label.html');
for(const [q,o] of [['','../etiket-190x65mm.png'],['?mock','mock-label.png']]){await g.goto(u+q);await g.evaluate(()=>document.fonts.ready);await g.waitForTimeout(300);await g.screenshot({path:p.join(__dirname,o),clip:{x:0,y:0,width:740.7,height:268}});
if(!q){await g.pdf({path:p.join(__dirname,'../etiket-190x65mm-pechat.pdf'),width:'196mm',height:'71mm',printBackground:true});
console.log(await g.evaluate(()=>[...document.querySelectorAll('.p')].map(e=>[e.className,e.scrollHeight,e.clientHeight,[...e.children].reduce((a,c)=>a+c.offsetHeight,0)].join(' ')).join('\n')+'\nname '+(()=>{const r=document.createRange();r.selectNodeContents(document.querySelector('.name'));return r.getBoundingClientRect().width/3.78})()))}}
await b.close()})()
