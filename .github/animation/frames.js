const { chromium } = require('playwright');
const { mkdir } = require('node:fs/promises');
const { join, resolve } = require('node:path');
const { pathToFileURL } = require('node:url');

async function render() {
  const [html, output, seconds] = process.argv.slice(2);
  const frames = Math.floor(Number(seconds) * 10) + 1;
  if (!html || !output || !Number.isFinite(frames) || frames < 2) {
    throw new Error('Usage: node frames.js <page.html> <frames-directory> <seconds>');
  }

  await mkdir(output, { recursive: true });
  const browser = await chromium.launch({ executablePath: process.env.CHROME });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 640 } });
    page.on('pageerror', error => { throw error; });
    const url = pathToFileURL(resolve(html));
    for (let frame = 0; frame < frames; frame++) {
      url.hash = 't=' + (frame / 10).toFixed(1);
      await page.goto(url.href);
      await page.reload();
      await page.screenshot({ path: join(output, String(frame).padStart(3, '0') + '.png') });
    }
  } finally {
    await browser.close();
  }
}

render().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
