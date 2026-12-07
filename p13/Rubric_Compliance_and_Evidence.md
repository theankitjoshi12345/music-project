# P13 rubric compliance and evidence

**Product:** Score Companion

**Team:** 08 — Ankit Joshi, Jonathan Dempsey, Logan Broussard, Matthew Pisani

**Submission:** `Team 08 - Score Companion.pptx` (eight slides)

**Internal review status:** Deck and script prepared; the three first-person reflections require member approval. The production app and API health endpoint loaded, but an authenticated production walkthrough was not tested.

## Requirement and rubric matrix

| Requirement or reviewer criterion | Deck | Script | Evidence and verification | Open issue |
| --- | --- | --- | --- | --- |
| Eight minutes plus two minutes of questions; sharp cutoff | 1–8 | Timed at 7:20; Q&A separate | Assignment `instruction.md`; external reviewer instructions | Rehearse aloud to validate timing |
| Title with Team 08, product and all full names; each introduces self | 1 | Slide 1 | `README.md`; `p11/team-contributions.md` | None |
| Three idea lines in order: customer, problem, how | 2 | Slide 2 | P4 Interview 7; P6 reactive annotator segment; current practice flow | None |
| Product walkthrough with 3–5 real screenshots in task order | 3 | Slide 3 | Four current-app screenshots embedded; local Playwright capture script and isolated demo | The MusicXML staff is illustrative, as labeled by the app |
| User testing change marked on screenshot | 3 | Slide 3 | `p8/P8_User_Testing_Report.pdf`, pp. 2–4 and Appendix B; current `MeasureMarker.jsx` label | New first-use comprehension test remains a next step |
| One customer moment with truthful quotation | 4 | Slide 4 | `p4/customer-discovery-interview-report.pdf`, Interview 7, pp. 8–9 | Small interview sample |
| One honest rough count, basis, reason it may be wrong | 4 | Slide 4 | NEA 2022 SPPA, 3.0% group instrument playing; Census 2022 population and under-18 share; calculation below | Score-reading and willingness-to-use share unknown |
| Small data model, architecture, stack and public access link | 5 | Slide 5 | `backend/scoreapi/models.py`; `architecture.md`; `README.md`; `firebase.json` | Authenticated production journey not retested for this deck |
| Speak about one product-specific system choice | 5 | Slide 5 | Verified Google subject owner key and owner checks in `architecture.md`, `backend/scoreapi/access.py`; isolation tests | None |
| Three labeled course experiences with distinct members | 6 | Slide 6 | P8 session; P9 marker; P10 integration; P11 contributions | **Ankit, Logan, Matthew must approve first-person wording** |
| AI helped, human correction/ownership, next step | 7 | Slide 7 | `p10/P10_INTEGRATED_MVP_REPORT.md`, AI usage; P8 next-test decision | None |
| Last slide is Questions; product URL | 8 | Slide 8 | Assignment Format section specifies URL; later slide text and reviewer instructions say Questions alone | Explicit Format requirement chosen; see interpretation below |
| No live browser demonstration | 3 | Slide 3 | Embedded screenshots of local app | None |
| Deck PDF/PPTX naming; launched build reachable | Files | N/A | Filename follows assignment convention; Chrome rendered the welcome page and API health returned 200 | Signed-in production task not verified |
| Professional delivery and direct Q&A | 1–8 | All plus Q&A | Rehearsal script and preview | Human rehearsal needed |

The five scored reviewer rows are covered as follows: **Customer and market** (slides 2 and 4); **Walkthrough and usability** (slide 3); **The system** (slide 5); **Learning and AI** (slides 6 and 7); and **Delivery** (the timed eight-slide deck, script, and Questions close). These rows use a 1–5 scale. The deck aims for the highest rubric description through specificity and evidence, but no score is claimed before review.

## Evidence inventory and interpretation

### Customer and product

- **Primary customer:** an ensemble musician who uses a score to remember a rehearsal correction and returns to that measure during individual practice. This combines the P6 Reactive Score Annotator segment with the P7/P10 integrated golden path. It is a chosen initial segment, not a claim that all musicians need this tool.
- **Customer moment:** P4 Interview 7, a marching band saxophone section leader, said: “Often we don’t have enough time to pick up our pencils, write it down, and get ready to play again.” P4 interview report, Interview 7, Key Quotes (Verbatim), PDF p. 8. The same interview records fast director feedback and physical copies as context.
- **Counterevidence:** P4 Interview 3 reported a reliable tablet note-taking app and no significant recent rehearsal failure. The broad need is therefore uneven.
- **Original assumption:** a quick digital mark could preserve useful feedback without interrupting rehearsal (P7 `task4.md`). P8 testing challenged the assumption that a star icon and save/review transition would be understood without explicit labels.
- **Observed usability issue:** Participant 3 did not understand the corner star, returned to the library after saving, and found “after rehearsal” too narrow. P8 report Appendix B; `p8/LOGAN_GITLAB_SESSION.md`. Participants 1 and 2 also struggled with the marker/review mental model (P8 pp. 2–3).
- **Implemented change shown:** current `frontend/src/MeasureMarker.jsx` has a visible “Save for practice” button and optional note field; `PracticeReview.jsx` and the top navigation expose the review destination. The slide outlines the button in a real screenshot. The P8 decision called for a labeled action and explicit next step; current implementation satisfies the label but has not been retested with a new participant.
- **Golden path:** upload score, open measure, save optional note, review, mark practiced, reopen if needed. Current UI was exercised with a local four-measure MusicXML demonstration score. The app labels the MusicXML graphic “Illustrative notation.” PDF uploads use original page images and optional Audiveris recognition.

### Market estimate

The [National Endowment for the Arts 2022 SPPA highlights](https://www.arts.gov/sites/default/files/2022-SPPA-final.pdf) reports **3.0%** of U.S. adults played an instrument with one or more partners, a band, orchestra, or other music group in 2022 (Figure 7, p. 12 of the report). The [U.S. Census Bureau 2022 population estimate](https://www2.census.gov/about/training-workshops/2024/2024-12-16-methodology-updates-presentation.pdf) gives 333,287,557 residents and 22.2% under age 18. Estimated adults: 333,287,557 × 0.778 ≈ 259.3 million. Estimated adult group instrument players: 259.3 million × 0.030 ≈ **7.8 million**, rounded to **about eight million** on the slide.

This is a broad contextual pool. It omits school-age players and does not measure ensemble score reading, the particular rehearsal correction problem, digital access, purchase authority, or willingness to adopt. Those unknowns could reduce the relevant audience substantially. No revenue or conversion claim is made.

### System, Git, tests, deployment

- **Data:** `backend/scoreapi/models.py` defines `Score` (owner, source, digest), `Passage` (score, section, measure, page), and `PracticeMark` (owner, passage, note, resolution). Production also has usage counters; they are omitted from the small slide model because they do not explain the core user action.
- **Architecture:** `architecture.md`, `README.md`, `firebase.json`, `.gitlab-ci.yml`, and `backend/config/settings.py` establish Firebase Hosting, React/Vite, Django/Cloud Run, Firestore Datastore mode, private GCS, Google auth, and protected-main CI. Local SQLite/filesystem services are excluded from the production diagram.
- **Selected technical story:** verified Google ID token subject is hashed as owner key; score and child queries check ownership. `backend/scoreapi/access.py`, `backend/scoreapi/test_private_library.py`, and `architecture.md` support the choice. The signed direct-recognition ticket is mentioned only as context for the long Cloud Run request.
- **Git evidence:** P10 issues #30–34 and merge requests !8–!11 document integrated handoffs (`p10/P10_INTEGRATED_MVP_REPORT.md`). P11 member work is recorded in `p11/team-contributions.md`; P11 launch MRs !30–!32 are attributed only to Ankit there. These were reviewed for contribution context; the deck selects the ownership decision rather than a Git story.
- **Tests:** `TEST-RESULTS.md` records 79 backend tests, 27 frontend tests, 87% backend branch-aware coverage, 100% frontend core-logic lines, and a passing Playwright golden path. Protected-main pipeline [3105142911](https://gitlab.com/ull-gitlab/453/fa26/fa26-team-08/music-project/-/pipelines/3105142911) is the recorded P12 evidence. These are recorded results, not a fresh rerun for this presentation.
- **Production:** `https://music-companion-513717.web.app` is in `README.md` and `architecture.md`. On December 6, 2026, an HTTP GET returned the Score Companion HTML and `source/verify-production.mjs` loaded the actual welcome screen in Chrome at that URL. The same script received HTTP 200 and `{"status":"ok","service":"score-companion-api"}` from `/api/health/`. This verifies a rendered public frontend and live health endpoint, not Google sign-in, an authenticated task, or uninterrupted future availability.

### Team learning and AI

- **Ankit's proposed learning:** P11 contributions and architecture/release records support the ability to trace production identity, data, and launch. The first-person statement still requires Ankit's approval.
- **Logan's proposed broken assumption:** the P8 session record documents a participant's wrong turn after the star, and P11 documents Logan's library-to-viewer work. The statement attributes a personal assumption to Logan only as a suggestion; Logan must approve it.
- **Matthew's proposed drop:** P9 `MEASURE_MARKER.md` identifies browser-local marks that did not feed Practice Review; P10 report and P11 contributions document the API handoff. The preference to drop that approach is a suggested reflection and requires Matthew's approval.
- **AI example:** the P10 integrated report explicitly records AI assistance in planning, implementation drafts, and identifying API gaps. It also records the correction of a Django uniqueness error to the intended `passage_id` validation response plus a two-user isolation test. The deck does not claim that AI caused the error; it shows where human verification took ownership of generated work.
- **Next step:** P8 report calls for another test of first-use comprehension of marking and review. The current interface has not independently proved that change effective.

## Screenshot method and visual verification

`source/capture-walkthrough.mjs` drove the current React/Django app with Playwright and Chrome at 1440 × 900. Django used explicit demo auth and an isolated temporary SQLite/media directory; Vite proxied the API. The script uploaded a self-authored four-measure MusicXML score, visited library, reader, marker, and review, saved a note, marked the measure practiced, captured five 2160 × 1350 screenshots, and deleted the score. Four cropped versions are embedded on slide 3. Crops and originals remain under `assets/screenshots/`. No production customer data or credentials were used.

The sample PlateCount PPTX was rendered and visually inspected for slide order and screenshot density. The new deck follows its eight-slide storytelling shape without adopting its colors or content. The final PPTX was rendered to PDF and eight PNGs with LibreOffice/Poppler. All eight slides were inspected on the contact sheet at reduced size; slides 3 and 5 were also inspected individually. A reduced-contrast, brighter contact sheet was inspected to approximate washed-out projection. No clipping or overlapping slide elements were found. The deck uses editable text and native PowerPoint shapes for the data/architecture diagram. Four screenshots are embedded. The PDF was generated from the same PPTX. The nine-page script PDF was rendered and visually inspected as a contact sheet, with the walkthrough and Q&A pages checked individually. It showed no clipping or overlap.

## Requirement interpretation and limitations

The assignment Format table explicitly says the final slide contains “The word Questions and URL of your product site, and nothing else.” Its later closing-slide wording and the examiner instructions say “Questions” alone. The Format table is more explicit about the URL, so slide 8 contains only **Questions** and the verified URL. The reviewer rubric asks that a listener know how to try the product, which also supports a visible link.

The pasted expanded brief suggests up to 90 seconds on learning, while the assignment gives about 60 seconds and allows redistribution of unused time. The 7:20 script allocates 1:30 there, leaves a 40-second cutoff buffer, and keeps all eight slides in the required order. Rehearse with the actual speakers; the time is an estimate rather than a measured delivery.

No original P1–P3 proposal or Opportunity Machine/Vetting Engine submissions were found in the local repository. Their facts are not claimed. The current README and code were preferred over early prototype descriptions when they disagreed. Production authentication and end-to-end PDF recognition were not rerun for this deck. The walkthrough uses the current app's MusicXML path, and the limits are disclosed in the script and Q&A.
