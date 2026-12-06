const {chromium,webkit}=require('./browser/node_modules/playwright');
const fs=require('node:fs');
(async()=>{
const browser=process.env.SITE_WEBKIT ? await webkit.launch({headless:true}) : await chromium.launch({channel:'chrome',headless:true});
for(const [w,h,scale] of [[360,803,3],[320,568,1],[390,844,1],[430,932,1],[768,1024,1],[1366,768,1],[1920,1080,1]]){
const page=await browser.newPage({viewport:{width:w,height:h},deviceScaleFactor:scale,isMobile:w<700,hasTouch:w<700,reducedMotion:'reduce'});
const bad=new Set();
page.on('response',r=>{if(r.status()>=400)bad.add(r.status()+' '+r.url());});
page.on('pageerror',e=>bad.add(e.message));
await page.goto(process.env.SITE_AUDIT_URL||'http://127.0.0.1:5173/presente/',{waitUntil:'domcontentloaded'});
await page.locator('main').waitFor(); page.setDefaultTimeout(6500);
const info=await page.evaluate(()=>({w:innerWidth,doc:document.documentElement.scrollWidth,sections:[...document.querySelectorAll('main section')].map(s=>[s.id||s.classList[0],Math.round(s.getBoundingClientRect().height)]),dock:document.querySelector('.bottom-dock').getBoundingClientRect().toJSON(),tiny:[...document.querySelectorAll('button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&Math.min(r.width,r.height)<44}).map(e=>e.getAttribute('aria-label')||e.textContent.trim()).slice(0,25)}));
if(process.argv.includes('--shots')&&[360,1366].includes(w)){
let i=0;
for(const section of await page.locator('main section').all()){
await section.evaluate(el=>window.scrollTo(0, window.scrollY+el.getBoundingClientRect().top));
await page.waitForTimeout(90);
const box=await section.boundingBox();
await page.screenshot({path:'work/audit-'+w+'-'+i+'.jpg',scale:'css',type:'jpeg',quality:65,clip:{x:0,y:0,width:w,height:Math.min(h,Math.max(1,Math.round(box.height)))}});
i++;
}
}
const story=page.locator('#secretButton'); const act=async locator=>w<700?locator.tap():locator.click();
await act(story); const storyLabel=await story.textContent();
const send=page.locator('#storySend'); if(await send.count()) await act(send);
await act(page.locator('#albumDetails > summary')); const gallery=page.locator('button.gallery-item').first(); await act(gallery);
const dialog=page.locator('#lightbox');
await page.waitForFunction(()=>document.querySelector('#lightboxImage').complete);
const dialogOK=await dialog.evaluate(el=>el.open&&el.querySelector('img').naturalWidth>0); await act(dialog.locator('.lightbox-close'));
const bed=page.locator('[data-furniture=bed]'); await act(bed); const removed=await bed.getAttribute('aria-pressed') === 'false'; await act(bed);
const bedOK=await page.locator('.room-art').evaluate(e=>e.classList.contains('has-furniture-bed'));
await act(page.locator('[data-wall=blue]')); await act(page.locator('[data-floor=rose]'));
await act(page.locator('[data-wall=pink]')); const colors=await page.locator('.room-art').evaluate(e=>e.classList.contains('wall-pink')&&e.classList.contains('floor-rose'));
await act(page.locator('#roomDone')); if(!(await page.locator('#roomNote').isVisible())) throw new Error('room completion'); await page.reload({waitUntil:'domcontentloaded'});
const persisted=await page.locator('.room-art').evaluate(e=>e.classList.contains('has-furniture-bed')&&e.classList.contains('floor-rose'));
const images=await page.evaluate(async()=>{const imgs=[...document.images].filter(x=>x.getAttribute('src'));imgs.forEach(i=>i.loading='eager');await Promise.all(imgs.map(i=>i.decode().catch(()=>{})));return imgs.filter(i=>!i.naturalWidth).map(i=>i.getAttribute('src'));});
console.log(JSON.stringify({w,noOverflow:info.doc===w,sections:info.sections,dockMid:(info.dock.left+info.dock.right)/2,tiny:info.tiny,storyLabel,removed,dialogOK,bedOK,colors,persisted,images,bad:[...bad]}));
if(!dialogOK || !bedOK || !colors || !persisted || !removed || images.length || bad.size || info.doc!==w) throw new Error('audit assertion failed'); await page.close();
}
await browser.close();
})().catch(e=>{console.error(e);process.exit(1);});