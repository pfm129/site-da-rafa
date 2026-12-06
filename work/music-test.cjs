const { chromium } = require('./browser/node_modules/playwright')
;(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true })
  const page = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true })
  await page.goto('http://127.0.0.1:5173/presente/#musicas', { waitUntil: 'domcontentloaded' })
  await page.locator('#qrIntroSkip').tap()
  const music = await page.evaluate(() => ({
    section: Boolean(document.querySelector('#musicas')),
    title: document.querySelector('.music-track h3')?.textContent,
    artist: document.querySelector('.music-track p')?.textContent,
    audio: document.querySelector('.music-track audio')?.getAttribute('src'),
    ambientReady: Boolean(document.querySelector('#ambientAudio')),
  }))
  console.log(JSON.stringify(music))
  await browser.close()
})().catch(error => { console.error(error); process.exit(1) })
