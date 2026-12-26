const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H] of [[1366,768],[1920,1080],[1280,720]]){
const c=await b.newContext({viewport:{width:W,height:H},offline:true});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto(require('url').pathToFileURL(require('path').join(__dirname,'..','dist','Мозгобойня.html')).href);
const over=[];
for(let t=0;t<7;t++)for(let i=0;i<7;i++)for(const ph of ['q','a']){
 await p.evaluate(([t,i,ph])=>{let s=JSON.parse(localStorage.getItem('mozgoboynya-school-v2')||'null');if(!s){s={teams:[{id:1,n:'Команда 1'},{id:2,n:'Команда 2'},{id:3,n:'Команда 3'}],nid:4,sc:{}}}s.pos={p:ph,t,i};localStorage.setItem('mozgoboynya-school-v2',JSON.stringify(s))},[t,i,ph]);
 await p.reload();await p.waitForTimeout(t===4?250:40);
 // question content (card bottom) visible without scrolling? for q phase check card bottom; for a phase check answer box bottom
 const r=await p.evaluate(ph=>{const el=ph==='q'?document.querySelector('.card'):document.querySelector('.ans');return Math.round(el.getBoundingClientRect().bottom)},ph);
 if(r>H)over.push(`${ph} T${t+1}Q${i+1}:${r}`);
}
console.log(W+'x'+H,'cut off:',over.join(', ')||'none','errs',errs);await c.close()}
await b.close()})();
