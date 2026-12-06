const { chromium } = require('./browser/node_modules/playwright')

;(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true })
  const page = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true })
  const errors = []
  page.on('pageerror', error => errors.push(error.message))
  await page.goto('http://127.0.0.1:5173/presente/#historias', { waitUntil: 'domcontentloaded' })
  await page.locator('#qrIntroSkip').tap()
  await page.locator('#secretButton').tap()
  await page.locator('#storySend').tap()
  await page.locator('#storyTyping').waitFor({ state: 'visible' })
  await page.waitForFunction(() => document.querySelector('#sentReply').textContent.includes('turururu Max Verstappen'), null, { timeout: 5000 })
  const state = await page.evaluate(() => ({
    reply: document.querySelector('#sentReply').textContent,
    button: document.querySelector('#storySend').textContent,
    open: !document.querySelector('#storyReply').hidden,
    visible: [...document.querySelectorAll('.reveal')].filter(element => element.classList.contains('is-visible')).length,
  }))
  await page.screenshot({ path: 'work/story-cinematic.png', fullPage: false })
  console.log(JSON.stringify({ state, errors }))
  await browser.close()
})().catch(error => { console.error(error); process.exit(1) })
