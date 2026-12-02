import {test,expect} from '@playwright/test';
test.beforeEach(async({page})=>{
  await page.route('**/*',route=>new URL(route.request().url()).origin==='http://127.0.0.1:4174'?route.continue():route.abort());
  await page.goto('/');
  await expect(page.locator('html')).toHaveAttribute('data-lang','pt');
});
test('engineering evidence is bilingual and linked',async({page})=>{
  const section=page.locator('#engineering');
  await expect(page.locator('a[href*="/linkpilot"]')).toHaveCount(0);
  await expect(section.locator('.eng-card')).toHaveCount(9);
  await expect(section.locator('.eng-card a[href$="/docs/engineering-quality.md"]')).toHaveCount(9);
  await expect(section.locator('h2')).toHaveText(/Qualidade de software/);
  await expect(section.locator('h2 span[lang="pt-BR"]')).toBeVisible();
  await page.locator('[data-language=en]').click();
  await expect(page.locator('html')).toHaveAttribute('lang','en');
  await expect(section.locator('h2 span[lang=en]')).toBeVisible();
  await expect(section.locator('h2 span[lang="pt-BR"]')).toBeHidden();
  await page.reload();
  await expect(page.locator('html')).toHaveAttribute('data-lang','en');
});
test('responsive layout, theme and project filters remain usable',async({page})=>{
  await expect(page.locator('html')).toHaveAttribute('data-theme','dark');
  await page.locator('#themeControl').click();
  await expect(page.locator('html')).toHaveAttribute('data-theme','light');
  await page.locator('#experiments > summary').click();
  await expect(page.locator('#experiments')).toHaveAttribute('open','');
  await page.locator('[data-filter=automation]').click();
  await expect(page.locator('[data-filter=automation]')).toHaveAttribute('aria-pressed','true');
  await expect(page.locator('[data-pinned=true]').first()).toBeVisible();
  await page.locator('[data-filter=all]').click();
  await expect(page.locator('[data-filter=all]')).toHaveAttribute('aria-pressed','true');
  await page.locator('#engineering').scrollIntoViewIfNeeded();
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+5)).toBeTruthy();
  await expect(page.locator('#engineering .eng-card').last()).toBeVisible();
  await page.screenshot({path:test.info().outputPath('engineering-section.png'),fullPage:true});
});

test('scroll indicator follows visible sections in both directions',async({page})=>{
 await page.emulateMedia({reducedMotion:'reduce'});
 const ids=await page.locator('.nav a[href^="#"]').evaluateAll(links=>links.map(a=>document.getElementById(a.hash.slice(1))).filter(Boolean).sort((a,b)=>a.getBoundingClientRect().top-b.getBoundingClientRect().top).map(el=>el.id));
 for(const id of [...ids,...ids.slice().reverse()]){
  await page.evaluate(id=>{const el=document.getElementById(id);const header=document.querySelector('header').getBoundingClientRect();window.scrollTo({top:scrollY+el.getBoundingClientRect().top-header.height-10,behavior:'instant'})},id);
  await expect(page.locator('.nav a[aria-current="location"]')).toHaveCount(1);
  await expect(page.locator('.nav a[aria-current="location"]')).toHaveAttribute('href','#'+id);
 }
 await page.evaluate(()=>window.scrollTo({top:0,behavior:'instant'}));
 await expect(page.locator('.nav a[aria-current="location"]')).toHaveCount(0);
});

test('navigation follows document order and the header spans the viewport in both themes',async({page})=>{
 const order=await page.evaluate(()=>{
  const links=[...document.querySelectorAll('.nav a[href^="#"]')].map(a=>a.hash.slice(1));
  const sections=[...document.querySelectorAll('main section[id]')].map(s=>s.id).filter(id=>links.includes(id));
  return {links,sections};
 });
 expect(order.links).toEqual(order.sections);
 expect(order.links).toEqual(['work','cases','about','engineering','contact']);
 for(const theme of ['dark','light']){
  await expect(page.locator('html')).toHaveAttribute('data-theme',theme);
  const background=await page.evaluate(()=>{
   const header=document.querySelector('header'),pseudo=getComputedStyle(header,'::before');
   return {header:getComputedStyle(header).backgroundColor,pseudo:pseudo.backgroundColor,width:parseFloat(pseudo.width),viewport:innerWidth};
  });
  expect(background.pseudo).toBe(background.header);
  expect(background.width).toBeGreaterThanOrEqual(background.viewport-1);
  if(theme==='dark')await page.locator('#themeControl').click();
 }
});
