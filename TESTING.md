# Testing Score Companion

Score Companion uses Django unit/integration tests, Node tests for frontend
logic and rendered components, and two browser suites. P12's Playwright golden
path runs in isolated demo mode. P14's Cypress tests run in isolated local
account mode and cover the full practice path, account isolation, and a bad
upload. Both use MusicXML so the shared browser checks are independent of
Audiveris and production data.

## Prerequisites

- Python 3.12 and a virtual environment with `backend/requirements-docker.txt`.
- Node.js 22 and `npm ci` in `frontend/`.
- Chromium for the E2E command. Install it once with
  `cd frontend && npx playwright install chromium`.
- Cypress for the P14 browser suite: `npm ci` in `frontend/`, then
  `npx cypress install` if package scripts did not download its binary.

Create the virtual environment and development secret before Django commands:

```bash
python3.12 -m venv backend/.venv
export DJANGO_SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(64))')"
```

## Fast local checks

```bash
backend/.venv/bin/pip install -r backend/requirements-docker.txt
backend/.venv/bin/coverage run backend/manage.py test scoreapi --verbosity 1
backend/.venv/bin/coverage report
backend/.venv/bin/coverage html

cd frontend
npm ci
npm run lint
npm test
npm run test:coverage
npm run build
```

Backend coverage is branch-aware and measures production `backend/scoreapi`
code. Migrations, management commands, and test modules are excluded because
they are framework scaffolding or test code rather than application behavior.
The enforced floor is 80%. Frontend coverage targets the deterministic core
data and request modules (`scoreViewerData`, `extractionRequest`,
`extractionTiming`, and `measureNavigation`) at 80% lines/functions and 70%
branches. JSX screen composition is additionally exercised by the
server-rendered component tests and the real-browser test.

The backend writes HTML and Cobertura reports at
`coverage/backend-html/index.html` and `coverage/backend.xml`; GitLab retains
them for 30 days. Node's built-in coverage runner prints the frontend result in
the job log and enforces its thresholds without adding a separate dependency.

## Golden-path E2E

Use an isolated temporary data directory. This command starts Django in explicit
`demo` mode only for test data, runs Vite, then drives the actual UI. It uploads
a generated MusicXML fixture, opens a measure, saves it for practice, marks it
practiced in Practice Review, returns to the measure, and removes the score.

Terminal 1:

```bash
export P12_E2E_DATA_DIR="$(mktemp -d /tmp/score-companion-p12-e2e.XXXXXX)"
DJANGO_SECRET_KEY="$DJANGO_SECRET_KEY" \
  DJANGO_AUTH_MODE=demo \
  DJANGO_DATA_DIR="$P12_E2E_DATA_DIR" \
  backend/.venv/bin/python backend/manage.py migrate --noinput
DJANGO_SECRET_KEY="$DJANGO_SECRET_KEY" \
  DJANGO_AUTH_MODE=demo \
  DJANGO_DATA_DIR="$P12_E2E_DATA_DIR" \
  backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000
```

Terminal 2:

```bash
cd frontend
npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
```

Terminal 3:

```bash
cd frontend
E2E_ORIGIN=http://127.0.0.1:5173 npm run test:e2e:golden
```

The longer `npm run test:e2e` suite remains available for PDF/OMR coverage and
requires an isolated PDF fixture plus the full local Audiveris stack. It is not
the P12 CI gate because its native recognition dependency is intentionally
outside the reliable browser regression path. Never point E2E tests at another
person's library or the public production data store.

## P14 Cypress browser tests

Use a **new isolated** data directory and local-account mode. The Vite origin
must be trusted by Django for account registration and score changes.

Terminal 1:

```bash
export P14_CYPRESS_DATA_DIR="$(mktemp -d /tmp/score-companion-p14-cypress.XXXXXX)"
export DJANGO_SECRET_KEY="$(python3 -c 'import secrets; print(secrets.token_urlsafe(64))')"
export DJANGO_AUTH_MODE=local
export DJANGO_CSRF_TRUSTED_ORIGINS=http://127.0.0.1:5173
export DJANGO_DATA_DIR="$P14_CYPRESS_DATA_DIR"
backend/.venv/bin/python backend/manage.py migrate --noinput
backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000
```

Terminal 2:

```bash
cd frontend
npm ci
npx cypress install
npm run dev -- --host 127.0.0.1 --port 5173 --strictPort
```

Terminal 3:

```bash
cd frontend
CYPRESS_BASE_URL=http://127.0.0.1:5173 env -u ELECTRON_RUN_AS_NODE npm run test:cypress
```

The `env -u` protects this local host, which exports `ELECTRON_RUN_AS_NODE` and
would otherwise prevent Cypress's Electron browser from starting. The tests
register disposable local accounts, use a generated two-measure MusicXML file,
delete valid uploaded scores, and run only against the isolated local server.
They do not modify production. After stopping both servers, the temporary data
directory can be removed when no longer needed.

## CI mapping

| GitLab job | Local equivalent | Trigger |
| --- | --- | --- |
| `backend-tests` | `coverage run backend/manage.py test scoreapi`, then `coverage report/html/xml` | Merge requests and branch pushes |
| `frontend-tests` | `npm run lint && npm test && npm run test:coverage && npm run build` | Merge requests and branch pushes |
| `e2e-golden-path` | Start isolated demo Django + Vite, then `npm run test:e2e:golden` | Merge requests and branch pushes |
| `cypress-e2e` | Start isolated local-account Django + Vite, then `npm run test:cypress` | Merge requests and branch pushes |
| `firestore-integration` | `python backend/manage.py smoke_firestore` with the emulator variables | Merge requests and branch pushes |

Deployment remains protected-main-only; test jobs run before package and
deployment stages. A failed test or coverage threshold fails its job.

## Troubleshooting

**The browser test cannot reach `/api/session/`.** Verify Django is running on
port 8000, Vite is running on port 5173, and start Vite with the exact
`--host 127.0.0.1 --port 5173 --strictPort` flags above. The Vite proxy sends
`/api` to Django. If a stale temporary test run has data, choose a new empty
`DJANGO_DATA_DIR`; the E2E test cleans up its own score but does not delete an
unrelated test directory.
