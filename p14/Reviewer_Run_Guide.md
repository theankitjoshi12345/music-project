# P14 reviewer run guide — Score Companion

**Team 08:** Ankit Joshi, Jonathan Dempsey, Logan Broussard, Matthew Pisani

**Deployed app:** https://music-companion-513717.web.app

**Source of record:** GitLab `main` at
https://gitlab.com/ull-gitlab/453/fa26/fa26-team-08/music-project

**GitHub mirror:** https://github.com/theankitjoshi12345/music-project

## Try the core workflow

1. Open the deployed app and sign in with Google.
2. Upload a MusicXML score (or a PDF), then open it from the library.
3. Navigate to a measure. Save it for practice, optionally adding a note.
4. Open **Practice review**, mark the item practiced, and reopen its measure.
5. Delete the score when finished. Deletion also removes its practice items.

Production Google sign-in requires an authorized Google account. MusicXML is
the fastest deterministic demonstration; PDF measure recognition depends on
Audiveris and may take longer. The MusicXML graphic is labeled illustrative;
PDF mode shows original page images.

## Run locally from `main`

The Docker Compose route includes the web app, Django, Poppler, Java, and
Audiveris. On a machine with Docker Desktop or Docker Engine:

```bash
git clone https://gitlab.com/ull-gitlab/453/fa26/fa26-team-08/music-project.git
cd music-project
docker compose up --build -d --wait
```

Open http://localhost:8080, create a local account, and repeat the workflow.
Use a second account in a private window to check that its library is empty.
`docker compose down` stops the services and preserves the local library. A
native Python/Node route and all test commands are in the repository
[README.md](https://gitlab.com/ull-gitlab/453/fa26/fa26-team-08/music-project/-/blob/main/README.md)
and [TESTING.md](https://gitlab.com/ull-gitlab/453/fa26/fa26-team-08/music-project/-/blob/main/TESTING.md).

## Rubric evidence

| Criterion | Score Companion evidence |
| --- | --- |
| Core features and UI | React pages for private library, score viewer and measure marker, and practice review; end-to-end upload → save → review → reopen → delete path. |
| Data model | `backend/scoreapi/models.py`: `Score`, `Passage`, `PracticeMark`, and `LocalAccount`; score ownership, source hash, passage location, and practice state are persisted. |
| Dynamic views | `frontend/src/pages/` and `frontend/src/components/score-companion/` request scores, passages, pages, and practice marks from the Django API. |
| Access control | `backend/scoreapi/access.py`, `backend/scoreapi/views.py`, and `backend/scoreapi/test_private_library.py` enforce private score and practice access. Production uses verified Google identity; local mode uses account sessions. |
| Unit tests | `backend/scoreapi/` Django tests and frontend Node tests. Latest local P14 run: 79 backend tests, 87% backend coverage; 27 frontend tests and enforced frontend core-module coverage. |
| Cypress tests | `frontend/cypress/e2e/final-work.cy.js` checks the complete MusicXML practice path, second-account isolation, and malformed upload. Latest local P14 run: 3 passed. `.gitlab-ci.yml` runs `cypress-e2e` on pushes and merge requests. |
| Security | `backend/config/settings.py` requires a strong injected secret and disables local/demo auth in production. CSRF, owner checks, private file access, and rate limits are implemented; the deployment uses keyless GitLab OIDC. |

## Verification limits

The local P14 browser run used an isolated database and disposable accounts.
The public frontend and API health endpoint were reachable, but that check
does not prove a signed-in production journey. The local host had no running
Docker daemon, so the Compose configuration was validated but its containers
were not started here. Review the current protected-main pipeline before
claiming a fresh CI or deployment pass.

If a live demo is requested, show the deployed app and a local run, then point
to the current `main` pipeline and these test files. Keep a team member
available through the weekend after the December 10 submission.
