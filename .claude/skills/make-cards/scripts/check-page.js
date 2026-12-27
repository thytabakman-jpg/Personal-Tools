// Check cards in the real library page: node check-page.js "TAB|SEARCH|EXPECTED TITLE" ...
const {chromium} = require('playwright');
const fs = require('fs'), http = require('http'), path = require('path');
const docs = path.resolve(__dirname, '../../../../docs');
const types = {'.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml'};
const server = http.createServer((req, res) => {
  const file = path.join(docs, decodeURIComponent(new URL(req.url, 'http://localhost').pathname));
  if (!file.startsWith(docs + path.sep) || !fs.existsSync(file) || !fs.statSync(file).isFile()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, {'Content-Type': types[path.extname(file)] || 'application/octet-stream'});
  fs.createReadStream(file).pipe(res);
});
(async () => {
  const checks = process.argv.slice(2).map(item => item.split('|'));
  if (!checks.length || checks.some(c => c.length !== 3)) throw new Error('Usage: check-page.js "TAB|SEARCH|EXPECTED TITLE" ...');
  await new Promise(done => server.listen(0, '127.0.0.1', done));
  const browser = await chromium.launch();
  const page = await browser.newPage({viewport: {width: 1400, height: 1000}});
  page.setDefaultTimeout(10000);
  const errors = [];
  page.on('pageerror', e => errors.push(`Page error: ${e.message}`));
  await page.goto(`http://127.0.0.1:${server.address().port}/index.html`);
  await page.waitForSelector('#q');
  for (const [tab, search, title] of checks) {
    await page.waitForFunction(t => [...document.querySelectorAll('button')].some(b => b.offsetParent && b.textContent.trim().startsWith(t)), tab);
    await page.evaluate(t => [...document.querySelectorAll('button')].find(b => b.offsetParent && b.textContent.trim().startsWith(t)).click(), tab);
    await page.fill('#q', search);
    const shown = await page.waitForFunction(t => [...document.images].some(i => i.offsetParent && i.alt === t && i.naturalWidth > 0), title, {timeout: 8000}).then(() => true, () => false);
    console.log(`${shown ? 'OK  ' : 'FAIL'} ${tab}: ${title}`);
    if (!shown) errors.push(`Not shown: ${title}`);
  }
  await browser.close();
  server.close();
  if (errors.length) { console.error(errors.join('\n')); process.exitCode = 1; }
})().catch(error => { console.error(error.message); process.exit(1); });
