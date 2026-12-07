# Score Companion — final presentation script

**Team 08 · CMPS 453 · December 8, 2026**

**Planned speech:** 7 minutes 20 seconds, leaving about 40 seconds before the sharp eight-minute cutoff.
**Rehearsal note:** First-person learning statements on slide 6 are evidence-based proposals. Ankit, Logan, and Matthew must approve their own wording before presenting.

Spoken words appear in quotation marks below. Directions in brackets are cues, not spoken text. Speaker assignments are suggested; every member introduces themselves on the title slide.

## Slide 1 — Title

**Speakers:** Ankit, Jonathan, Logan, Matthew · **Target:** 0:30 · **Elapsed:** 0:30

[Show the title. Each person says their own name; keep the opening brief.]

**Ankit:** “We are Team 08, and this is Score Companion. I’m Ankit Joshi.”

**Jonathan:** “I’m Jonathan Dempsey.”

**Logan:** “I’m Logan Broussard.”

**Matthew:** “And I’m Matthew Pisani. We’ll show the problem we found, the product we built, and what changed along the way.”

[Jonathan advances to the idea.]

## Slide 2 — The idea

**Speaker:** Jonathan · **Target:** 0:45 · **Elapsed:** 1:15

[Point to each of the three lines in order.]

“Our starting customer is an ensemble musician preparing after rehearsal. A director calls out a correction, the group restarts, and there may be no time to write a full note or even find the right spot again later. Score Companion keeps a short practice note attached to the measure, then brings that measure back in a focused review list. We chose that narrow task because it connects a real interruption during rehearsal to the next practice session. Here is the path a musician takes.”

[Matthew takes the walkthrough.]

## Slide 3 — The product

**Speaker:** Matthew · **Target:** 1:15 · **Elapsed:** 2:30

[Follow the numbered screenshots clockwise: upper left, upper right, lower left, lower right.]

“These are screenshots of the current application, running locally with a separate demonstration score. First, I add a score to the library. The app accepts PDF or MusicXML, so the musician starts from the music they already have. Next, I open the score and choose a measure. In this MusicXML example, the staff is illustrative; a PDF upload displays the original pages. Then I save measure one with a short cue: ‘Slow the entrance, then raise the tempo.’ The saved item appears in Practice Review with the score, page, measure, and note. After working on it, I mark it practiced. The item remains available if I need to practice it again or open the exact measure.

“Our first prototype used a corner star for marking. A tester did not understand it and returned to the library after saving. The action is now labeled ‘Save for practice,’ highlighted here. The sequence makes the next step clearer.”

[Jonathan advances to customer evidence.]

## Slide 4 — How we know, and how many

**Speaker:** Jonathan · **Target:** 1:05 · **Elapsed:** 3:35

[Point first to the quote, then to the estimate and its qualification.]

“In our customer interviews, a marching band section leader described the time pressure directly: ‘Often we don’t have enough time to pick up our pencils, write it down, and get ready to play again.’ That does not mean every musician needs our product. Several interviewees already had workarounds, and one tablet user reported little urgency. It does tell us that capturing a correction quickly can matter for a specific rehearsal workflow.

“For scale, the National Endowment for the Arts found that three percent of U.S. adults played an instrument with other people in 2022. Applied to roughly 259 million adults from Census population data, that is about eight million people. This is a broad pool, not eight million likely customers. We still need to learn how many use written scores, face this correction problem, and would switch tools.”

[Ankit takes the system slide.]

## Slide 5 — The system

**Speaker: Ankit** · **Target:** 1:20 · **Elapsed:** 4:55

[Trace the top row from browser to private data, then point to the three records below.]

“A musician signs in through Google and uses the React interface served by Firebase Hosting. A normal API request reaches Django on Cloud Run through Firebase’s same-origin rewrite. The backend checks the owner and writes score and practice metadata to Firestore in Datastore mode. Original PDFs and derived images live in a private Cloud Storage bucket. The data picture below is deliberately small: a Score has Passages, and a PracticeMark links an owner to one Passage, with the note and practiced state. That link is what lets review return to the exact spot.

“One decision we would defend is ownership by a stable, verified Google subject, hashed before storage. The email is display data, not the access key. Every score query and child route checks the owner. We added isolation tests because a practice list is only useful if another user cannot read it. For long PDF recognition, the app uses a short-lived, score-bound ticket to call Cloud Run directly, because Firebase’s rewrite has a shorter request limit. The public address is written on the slide.”

[Ankit hands to Logan for learning statements.]

## Slide 6 — What we learned

**Speakers:** Ankit, Logan, Matthew · **Target:** 1:30 · **Elapsed:** 6:25

**Ankit:** [Point to the first line.] “What was new for me was getting a complete public release across identity, private storage, and CI. I can now trace a request from sign-in to a protected score record and verify the deployed site, rather than treating deployment as a final upload.”

**Logan:** [Point to the second line.] “My assumption that broke was that finishing the prototype task meant people understood the path. In our test, one participant missed the star marker and went back to the library. Completion hid a real navigation problem.”

**Matthew:** [Point to the third line.] “I would drop the browser-only marker handoff we used early in implementation. It let one screen appear to work, but Practice Review could not share that state reliably. Moving the mark through the API gave us a real cross-screen workflow.”

[Ankit returns for AI. Each speaker should confirm that the suggested first-person statement accurately reflects their experience before the presentation.]

## Slide 7 — How we used AI

**Speaker: Ankit** · **Target:** 0:55 · **Elapsed:** 7:20

[Point to the two evidence lines and then the next step.]

“AI helped us organize our P10 integration plan and spot gaps between screen handoffs and the API. But generated code did not get the final say. One implementation returned a raw uniqueness error where our contract called for a clear `passage_id` validation response. We corrected it and added a two-user isolation test. We still own the customer interpretation, security boundaries, and final verification. Our next step is another first-use test with musicians who have not seen the product, focused on marking and finding the saved measure. Thank you.”

[Advance immediately to Questions. Stop speaking.]

## Slide 8 — Questions

**Speaker:** Any team member · **Target:** 0:00 · **Elapsed:** 7:20

[Leave this slide visible for the two-minute question period. The URL is clickable.]

## Q&A preparation — outside the eight-minute script

**How much customer validation is there?** Eight P4 interviews explored score access, annotation, and rehearsal practice. Three P8 prototype participants completed the core flow, but confusion remained. The sample is formative, not proof of demand or willingness to pay.

**Does the eight-million estimate mean buyers?** No. It is approximately 3.0% of about 259 million U.S. adults, representing adults who played an instrument with others in 2022. It does not measure score reading, this pain point, purchase intent, or the student population.

**What changed after testing?** The P8 test documented confusion around the corner star and the route into Practice Review. The current interface has an explicit Save for practice action and a visible Practice Review navigation item. A new test should verify comprehension with first-time users.

**Is the displayed MusicXML notation exact?** No. The MusicXML viewer labels its staff as illustrative notation. PDF uploads display the original PDF pages; measure extraction uses Audiveris and can require human checking.

**How are user files isolated?** The production login verifies a Google ID token, hashes its stable subject into an owner key, scopes database queries, and serves private files through owner-checked Django routes. The public bucket does not expose files directly.

**What runs in production?** React/Vite assets on Firebase Hosting; Django and Audiveris on Cloud Run; metadata in Firestore Datastore mode; private files in Cloud Storage. GitLab protected-main CI deploys and verifies the release.

**What tests are in place?** The P12 record lists 79 backend tests, 27 frontend unit/component tests, and a passing browser golden path. That golden path uploads MusicXML, saves a measure, marks it practiced, returns to the measure, and cleans up.

**What did AI get wrong?** It assisted with planning and implementation drafts, but the team corrected a validation error and checked user isolation through tests. AI did not validate customer demand or replace release verification.

**What remains limited?** First-use comprehension has not been retested with a larger independent sample. MusicXML notation is illustrative, PDF recognition is fallible, and the market estimate is a broad population bound.
