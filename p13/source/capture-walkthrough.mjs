import assert from 'node:assert/strict'
import { chromium } from '../../frontend/node_modules/playwright/index.mjs'

const origin = 'http://127.0.0.1:5173'
const output = new URL('../assets/screenshots/', import.meta.url)
const xml = Buffer.from(`<?xml version="1.0" encoding="UTF-8"?>
<score-partwise version="4.0"><work><work-title>Rehearsal Study</work-title></work>
<movement-title>Rehearsal Study</movement-title><part-list><score-part id="P1">
<part-name>Trumpet</part-name></score-part></part-list><part id="P1">
<measure number="1"><attributes><divisions>1</divisions><key><fifths>0</fifths></key>
<time><beats>4</beats><beat-type>4</beat-type></time><clef><sign>G</sign><line>2</line></clef></attributes>
<note><pitch><step>C</step><octave>5</octave></pitch><duration>4</duration><type>whole</type></note></measure>
<measure number="2"><note><pitch><step>D</step><octave>5</octave></pitch><duration>4</duration><type>whole</type></note></measure>
<measure number="3"><note><pitch><step>E</step><octave>5</octave></pitch><duration>4</duration><type>whole</type></note></measure>
<measure number="4"><note><pitch><step>F</step><octave>5</octave></pitch><duration>4</duration><type>whole</type></note></measure>
</part></score-partwise>`)

const browser = await chromium.launch({ channel: 'chrome', headless: true })
const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1.5 })
const page = await context.newPage()
page.setDefaultTimeout(15000)
let scoreId
try {
  await page.goto(`${origin}/#/score-library`)
  await page.getByRole('heading', { name: 'Your score library' }).waitFor()
  await page.screenshot({ path: new URL('01-library.png', output).pathname })
  await page.getByLabel('Score file', { exact: true }).setInputFiles({
    name: 'Rehearsal Study - Trumpet.musicxml', mimeType: 'application/vnd.recordare.musicxml+xml', buffer: xml,
  })
  const responsePromise = page.waitForResponse(r => r.url().endsWith('/api/scores/upload/') && r.request().method() === 'POST')
  await page.getByRole('button', { name: 'Add to library' }).click()
  const response = await responsePromise
  assert.equal(response.status(), 201)
  scoreId = (await response.json()).id
  await page.getByRole('heading', { name: 'Rehearsal Study - Trumpet', exact: true }).waitFor()
  await page.evaluate(() => window.scrollTo(0, 0))
  await page.screenshot({ path: new URL('02-reader.png', output).pathname })
  await page.goto(`${origin}/#/measure-marker?score=${scoreId}`)
  await page.getByRole('heading', { name: 'Measure 1 · Page 1' }).waitFor()
  await page.getByLabel('Practice note (optional)').fill('Slow the entrance, then raise the tempo.')
  await page.screenshot({ path: new URL('03-marker.png', output).pathname })
  await page.getByRole('button', { name: 'Save for practice' }).click()
  await page.getByRole('button', { name: 'Remove from practice' }).waitFor()
  await page.goto(`${origin}/#/practice-review`)
  const review = page.getByRole('article', { name: 'Practice measure 1' })
  await review.getByText('Slow the entrance, then raise the tempo.').waitFor()
  await page.screenshot({ path: new URL('04-review.png', output).pathname })
  await review.getByRole('button', { name: 'Mark practiced' }).click()
  await review.getByRole('button', { name: 'Practice again' }).waitFor()
  await page.screenshot({ path: new URL('05-practiced.png', output).pathname })
  console.log(JSON.stringify({ origin, scoreId, screenshots: 5, scenario: 'isolated local demo MusicXML upload, mark, note, review, practiced' }))
} finally {
  if (scoreId) await context.request.delete(`${origin}/api/scores/${scoreId}/`, { headers: { 'X-Mock-User': 'alex' } })
  await browser.close()
}
