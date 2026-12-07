import { chromium } from '../../frontend/node_modules/playwright/index.mjs'

const browser = await chromium.launch({ channel: 'chrome', headless: true })
try {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } })
  const response = await page.goto('https://music-companion-513717.web.app', { waitUntil: 'networkidle' })
  const heading = await page.locator('h1').allTextContents()
  const title = await page.title()
  const health = await page.request.get('https://music-companion-513717.web.app/api/health/')
  console.log(JSON.stringify({ status: response.status(), url: page.url(), title, headings: heading,
    healthStatus: health.status(), health: await health.json() }))
} finally {
  await browser.close()
}
