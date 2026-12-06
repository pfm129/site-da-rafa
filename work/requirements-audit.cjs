const { chromium } = require('./browser/node_modules/playwright')
;(async () => {
  const browser = await chromium.launch({ channel: 'chrome', headless: true })
  const page = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true })
  const errors = []
  page.on('pageerror', e => errors.push(e.message))
  await page.goto('http://127.0.0.1:5173/presente/', { waitUntil: 'domcontentloaded' })
  const initial = await page.evaluate(() => ({
    qr: Boolean(document.querySelector('#qrIntro')),
    story: Boolean(document.querySelector('#storyReply')),
    cinema: Boolean(document.querySelector('.cinema-story')),
    sticky: getComputedStyle(document.querySelector('.cinema-pin')).position === 'sticky',
    room: Boolean(document.querySelector('.room-art')),
    draggableFurniture: document.querySelectorAll('.room-furniture').length,
    music: Boolean(document.querySelector('#musicas')),
    album: Boolean(document.querySelector('#albumDetails')),
    letter: Boolean(document.querySelector('#carta')),
    mobileNav: document.querySelectorAll('.bottom-dock .dock-link').length,
    editableConfig: document.body.innerHTML.includes('Músicas pra gente'),
  }))
  await page.locator('#qrIntroSkip').tap()
  await page.locator('#secretButton').tap()
  await page.locator('#storySend').tap()
  await page.waitForFunction(() => document.querySelector('#sentReply').textContent.includes('turururu Max Verstappen'))
  const story = await page.locator('#sentReply').textContent()
  console.log(JSON.stringify({ initial, storyOk: story.includes('turururu Max Verstappen'), errors }))
  await browser.close()
})().catch(error => { console.error(error); process.exit(1) })
