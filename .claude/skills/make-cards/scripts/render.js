// Contact sheet of SVG cards: node render.js OUT.png CARD.svg ...
const {chromium} = require('playwright');
const fs = require('fs');
(async () => {
  const [out, ...files] = process.argv.slice(2);
  if (!out || !files.length) throw new Error('Usage: render.js OUT.png CARD.svg ...');
  const browser = await chromium.launch();
  const page = await browser.newPage({viewport: {width: 1300, height: 500}});
  const images = files.map(f => `<img width="400" src="data:image/svg+xml;base64,${fs.readFileSync(f).toString('base64')}">`);
  await page.setContent(`<body style="background:#0b1622;margin:10px;display:flex;flex-wrap:wrap;gap:12px">${images.join('')}`);
  const broken = await page.evaluate(() => Promise.all([...document.images].map(i => i.decode().then(() => false, () => true))));
  await page.screenshot({path: out, fullPage: true});
  await browser.close();
  files.filter((_, i) => broken[i]).forEach(f => { console.error(`Does not render: ${f}`); process.exitCode = 1; });
})().catch(error => { console.error(error.message); process.exit(1); });
