const runId = Date.now().toString(36)
const password = 'P14-local-test-only-9274'

function register(name) {
  cy.visit('/')
  cy.contains('button', 'New here? Create an account').click()
  cy.get('input[name="username"]').type(`${name}_${runId}`)
  cy.get('input[name="password"]').type(password)
  cy.contains('button', 'Create account').click()
  cy.contains('h1', 'Your score library').should('be.visible')
}

function uploadScore(title) {
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<score-partwise version="4.0"><part id="P1">
  <measure number="1"/><measure number="2"><print new-page="yes"/></measure>
</part></score-partwise>`
  cy.intercept('POST', '/api/scores/upload/').as('upload')
  cy.get('input[name="score_file"]').selectFile({
    contents: Cypress.Buffer.from(xml),
    fileName: `${title}.musicxml`,
    mimeType: 'application/vnd.recordare.musicxml+xml',
  })
  cy.contains('button', 'Add to library').click()
  return cy.wait('@upload').then(({ response }) => {
    expect(response.statusCode).to.eq(201)
    expect(response.body.passage_count).to.eq(2)
    return response.body.id
  })
}

describe('P14 final work: real browser, API, and private data', () => {
  it('completes upload, practice review, return navigation, and deletion', () => {
    register('p14_flow')
    uploadScore('P14 rehearsal study').then(scoreId => {
      cy.location('hash').should('contain', `score=${scoreId}`)
      cy.contains('h1', 'P14 rehearsal study').should('be.visible')
      cy.contains('button', 'Save for practice').first().click()
      cy.contains('button', 'Remove from practice').first().should('be.visible')
      cy.get('nav[aria-label="Main navigation"]').contains('a', 'Practice review').click()
      cy.get('article[aria-label="Practice measure 1"]').within(() => {
        cy.contains('button', 'Mark practiced').click()
        cy.contains('button', 'Practice again').should('be.visible')
        cy.contains('a', 'Open measure').click()
      })
      cy.location('hash').should('contain', `score=${scoreId}`)
      cy.contains('button', 'Remove from practice').first().should('be.visible')
      cy.get('nav[aria-label="Main navigation"]').contains('a', 'Library').click()
      cy.contains('li', 'P14 rehearsal study').within(() => {
        cy.contains('summary', 'Score options').click()
        cy.contains('button', 'Delete score').click()
      })
      cy.contains('P14 rehearsal study, its file, and its saved practice items were deleted.').should('be.visible')
      cy.request({ url: `/api/scores/${scoreId}/`, failOnStatusCode: false }).its('status').should('eq', 404)
    })
  })

  it('keeps a score and its practice data out of a second account', () => {
    register('p14_owner')
    uploadScore('P14 private score').then(scoreId => {
      cy.contains('button', 'Save for practice').first().click()
      cy.contains('button', 'Remove from practice').first().should('be.visible')
      cy.contains('button', 'Sign out').click()
      cy.contains('h1', 'Welcome back').should('be.visible')
      cy.contains('button', 'New here? Create an account').click()
      cy.get('input[name="username"]').type(`p14_other_${runId}`)
      cy.get('input[name="password"]').type(password)
      cy.contains('button', 'Create account').click()
      cy.get('nav[aria-label="Main navigation"]').contains('a', 'Library').click()
      cy.contains('h3', 'No scores yet').should('be.visible')
      cy.request({ url: `/api/scores/${scoreId}/`, failOnStatusCode: false }).its('status').should('eq', 404)
      cy.get('nav[aria-label="Main navigation"]').contains('a', 'Practice review').click()
      cy.contains('No saved practice measures yet').should('be.visible')
      cy.contains('button', 'Sign out').click()
      cy.contains('h1', 'Welcome back').should('be.visible')
      cy.get('input[name="username"]').type(`p14_owner_${runId}`)
      cy.get('input[name="password"]').type(password)
      cy.contains('button', 'Sign in').click()
      cy.get('nav[aria-label="Main navigation"]').contains('a', 'Library').click()
      cy.contains('li', 'P14 private score').within(() => {
        cy.contains('summary', 'Score options').click()
        cy.contains('button', 'Delete score').click()
      })
      cy.request({ url: `/api/scores/${scoreId}/`, failOnStatusCode: false }).its('status').should('eq', 404)
    })
  })

  it('rejects malformed score data without adding an empty library record', () => {
    register('p14_invalid')
    cy.intercept('POST', '/api/scores/upload/').as('invalidUpload')
    cy.get('input[name="score_file"]').selectFile({
      contents: Cypress.Buffer.from('<score-partwise><broken>'),
      fileName: 'invalid.musicxml',
      mimeType: 'application/vnd.recordare.musicxml+xml',
    })
    cy.contains('button', 'Add to library').click()
    cy.wait('@invalidUpload').its('response.statusCode').should('be.gte', 400)
    cy.get('[role="alert"]').should('be.visible')
    cy.contains('h3', 'No scores yet').should('be.visible')
  })
})
