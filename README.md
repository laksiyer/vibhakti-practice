# विभक्ति-अभ्यासः

Version 0.5 — an original Sanskrit sentence practice site for classroom use.

## Version 0.5 — classroom pages and paper practice

- `index.html`: revision hub with links to focused lessons and practice. `dvitiya.html`, `shashthi.html`, `saptami.html`, `mixed.html`: teacher-friendly pages that share the existing bank and browser history; each has its own URL, lesson, forms and practice. The mixed page permits selecting a subset of the three taught cases. New concept filters allow focusing on one usage, such as कर्मपदम्, गमनम्, सम्बन्धः, स्थानम् or कालः. Use `python make_pages.py` after editing `index.html` to regenerate the four case shells.
- `worksheet.html`: choose one or more cases, concept, final vowel level, gender, number, difficulty and 10–50 questions. It samples without duplicates from the existing original nominal bank, balances cases and numbers when possible, and uses only mixed-eligible items when more than one case is chosen. If filters yield too few items, it warns and generates the available number. No new question data added.
- Worksheet print buttons use native browser Print / Save as PDF; choose US Letter or A4, and disable browser headers and footers. Print the student sheet, matching answer key, or both. The set identifier on both pages is derived from ordered question IDs. The selected questions do not change when printing the answer key. Up to 25 items per worksheet section; very long items or browser settings may require an extra printed page. No server, external PDF library, accounts or data upload.
- Each page shares the traditional paper-and-ink theme; printed pages are monochrome. The teacher may review draft Sanskrit before distribution. Existing 206 question IDs and progress key remain unchanged.

## Version 0.4 — paper and ink

This update is based on the v0.3 release, not a live checkout of the owner's repository. It preserves the 206-question bank and foundation vocabulary, existing IDs and scoring. It adds a shared `paper.css` theme and simplifies learner-facing instructions. `AGENTS.md` provides coding-agent instructions; `EDITORIAL_GUIDE.md` defines the Sanskrit, teaching and design rules. One spelling correction in the slot bank: पत्रिकाणाम् → पत्रिकानाम्.

For an existing repository, review local changes or back up edited files before copying this full release into its root. Do not delete `.git`. Commit and push only after checking the local site. No raw workbook scans or master transcriptions are included.

## Open locally

Unzip the folder and open `index.html` in Chrome or Edge. Keep `style.css`, `practice.js` and `data/` beside it. No build tools, accounts, server, or network requests are required. A separately downloadable single-file preview contains the same code and data.

## Publish using GitHub Desktop

1. Make a **public** repository named `vibhakti-practice` in GitHub Desktop (File > New repository). Choose the local parent directory, for example `F:\github`.
2. Copy the contents of this extracted folder into that repository, so that `index.html` is at its root, not in a nested `vibhakti-practice` folder.
3. In GitHub Desktop, commit the files to `main`, then publish the repository. Ensure the repository is public if using free GitHub Pages.
4. On GitHub.com, open the repository > Settings > Pages. Set Source to **Deploy from a branch**, then choose `main` and `/ (root)`, and save.
5. Use the URL displayed by GitHub Pages. For account `laksiyer` and repository `vibhakti-practice`, the expected URL is `https://laksiyer.github.io/vibhakti-practice/` once published.

## Content and modes

- 74 accusative case items, 60 genitive case items, 60 locative case items, and 12 verbal-form items (क्त्वा, ल्यप्, तुमुन्).
- The questions are newly authored from a curriculum informed by the user's textbook exercises, not a reproduction of the pages or the earlier master TSV files. Some short, conventional sentences and expressions naturally resemble familiar teaching examples. No source PDF, page images, or original textbook question bank is shipped.
- Beginner word endings: अ, आ, ई. The all-endings setting adds selected इ, उ, ऋ forms in द्वितीया and षष्ठी. सप्तमी currently focuses on स्थानाधारः with only अ, आ, ई targets, as requested for the current level.
- Multiple choice, typed recall, case detection (mixed only), and correction. Mixed rounds balance cases where the filtered pool permits it. Situation, gender and number filters are available for nominal questions.
- Type a standalone Devanagari form, before external sandhi. Unicode NFC, surrounding whitespace and final danda are normalized; genuine vowel-length and spelling errors are not ignored. Typed practice needs the learner's own Sanskrit keyboard/IME.
- First-try accuracy without hints is distinct from eventual correctness. Revisit questions missed, revealed, or answered with hints. Local progress prioritizes questions not yet consistently answered correctly. This is a simple per-question heuristic, not validated mastery assessment; results across modes are combined.
- No login, analytics, or external data transfer. Browser storage is best-effort and device-specific; clearing site data erases history. File-URL storage support can vary by browser; GitHub Pages is recommended for normal use.

## Files

- `index.html`: page shell and module selector
- `lessons.js`: Sanskrit-first introductory lessons, collapsible English explanations, contrast examples, and a three-question warm-up.
- `style.css`: responsive layout
- `practice.js`: practice engine, filters and scoring
- `data/build_bank.py`: editable paradigms and original sentence templates (requires Python 3 only if regenerating)
- `data/questions.json`: readable generated question bank
- `data/questions.js`: generated bank loaded by the browser; this avoids `fetch()` restrictions when opening locally

To edit the bank, edit `data/build_bank.py` and run `python data/build_bank.py` from the repository directory. Keep question IDs stable after students begin practicing. The generator currently derives IDs from the source order, so append new nominal items at the end of `raw` rather than reordering or inserting before existing items. For a production revision, use explicit stable IDs independent of source order.

For चतुर्थी, पञ्चमी and सम्बोधनम्, expand the paradigms, add new original templates, and extend case labels, module cards, and mixed-group logic in `practice.js`. Do not simply add other valid cases as distractors when a construction permits more than one case (e.g., विना); revise accepted-answer logic or select unambiguous contexts. Keep source transcriptions and teaching question banks distinct. A future version can support teacher-authored sets and per-mode skill tracking.

## Review status

Prototype only. The introduction follows the classroom points supplied earlier (objects of finite and non-finite verbs, motion, governing words, two-object verbs, relationships, location and time). Version 0.3 uses the classroom slides on पदभेदः, प्रकृतिः, प्रत्ययः, अन्त्यवर्णः and the intended meaning of विद्यालय forms. The original Sanskrit examples and options deserve a teacher's review before distribution. Browser interaction checks (using an inline copy of the page in Chromium) covered setup, hints/reveal, retry, typed correct/incorrect, repair, verb mode, progress view, and mobile overflow. Direct file navigation was blocked in the test environment; real GitHub Pages deployment and persistence across browser restarts have not yet been tested. No GitHub repository was created or published by the assistant.

## Version 0.3 — local editorial review build

Adds `basics.html` (मूलपाठाः), visual diagrams and six foundation modes, plus 90 new original sentence items. Existing पदचक्रम् is unchanged. This is a review candidate; do not publish until the Sanskrit content is approved. See `QC.md` for the review workflow, tests, limitations, and optional release gate. For local testing, open `index.html` or `basics.html` in a browser. The generated JS files avoid needing a server. The new bank and review exports are in `data/`.

## Version 0.3 foundations

`basics.html`, `basics.css`, `basics.js` and `data/build_basics.py` (with generated `basics.json` and `basics.js`) add 40 nominal bases and 14 verbal roots. The introductory quiz is generated from these curated entries. All 116 earlier question IDs and their answer/template pairs are retained; 90 original case items are added. Mixed rounds use a conservative subset of contexts. No book scans or verbatim question bank are published. Sanskrit is an editorial draft; review before classroom distribution. The slot module is unchanged.
