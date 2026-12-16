const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('C:/Users/Legion 9i 2025/AppData/Local/npm-cache/_npx/9833c18b2d85bc59/node_modules/playwright');

(async () => {
  const browser = await chromium.launch({headless:true, executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});
  try {
    const page = await browser.newPage({viewport:{width:1120,height:900},deviceScaleFactor:2});
    await page.route(/^https?:/, route => route.abort());
    const files = (await fs.readdir(__dirname)).filter(name => name.endsWith('.html')).sort();
    const results = [];
    for (const name of files) {
      await page.goto(pathToFileURL(path.join(__dirname,name)).href, {waitUntil:'load'});
      await page.evaluate(() => document.fonts.ready);
      const layout = await page.evaluate(() => ({
        title: document.title,
        width: document.documentElement.scrollWidth,
        height: document.documentElement.scrollHeight,
        overflow: Array.from(document.querySelectorAll('td,.field,.message,.cap,.ctl')).filter(el => el.scrollWidth > el.clientWidth + 1).map(el => el.textContent.trim())
      }));
      if (layout.width !== 1120 || layout.overflow.length) throw new Error(name + ' layout overflow: ' + JSON.stringify(layout));
      const output = path.join(__dirname,name.replace('.html','.png'));
      await page.locator('.sheet').screenshot({path:output,animations:'disabled'});
      results.push({name:name.replace('.html','.png'),...layout,bytes:(await fs.stat(output)).size});
    }
    await fs.writeFile(path.join(__dirname,'render-results.json'),JSON.stringify(results,null,2)+'\n');
    console.log(JSON.stringify(results,null,2));
  } finally { await browser.close(); }
})().catch(error=>{ console.error(error); process.exitCode=1; });
