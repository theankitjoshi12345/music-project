# P14 verification report

**Date:** December 8, 2026

**Scope:** local tests, browser path, configuration, and public availability

| Check | Result |
| --- | --- |
| Django tests | 79 passed; 87% total coverage with branch measurement |
| Frontend Node tests | 27 passed |
| Frontend coverage gate | Passed: 100% lines, 96.67% branches, 90% functions for the selected core modules |
| Frontend lint and production build | Passed; lint reported three existing React Fast Refresh warnings |
| P14 Cypress browser tests | 3 passed against isolated local-account Django/Vite servers |
| Docker Compose configuration | `docker compose config --quiet` passed |
| GitLab CI YAML | Parsed successfully; remote pipeline result must be checked separately |
| Production public checks | Frontend HTTP 200; `/api/health/` returned `status: ok`; session endpoint responded in Google-auth mode |
| Frontend production dependencies | `npm audit --omit=dev --audit-level=high`: 0 vulnerabilities |

The Cypress tests cover a real browser upload → save → mark practiced → reopen
→ delete journey, private score and practice isolation across two accounts,
and rejection of malformed MusicXML. They use generated fixtures and a new
temporary SQLite/media directory. The CI job repeats this path on GitLab
branch and merge-request pipelines.

**Limits:** The local Docker daemon was unavailable, so containers were not
started for this report. A Google-authenticated production workflow was not
exercised with a user account; public checks establish reachability and API
health only. A green protected-main pipeline and deployed status should be
recorded after the P14 commit is pushed.
