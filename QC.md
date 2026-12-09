# Editorial quality control — review build 0.3

This is a local review build, not a teacher-approved release. The public site should not be updated until the new material is reviewed. The classroom workbook informs topics and level; the new sentence templates are authored for this site. Do not publish workbook scans or full transcriptions.

## Content inventory
- 74 द्वितीया, 60 षष्ठी, 60 सप्तमी sentence items; 12 क्त्वा/ल्यप्/तुमुन् items (206 total; 90 added).
- 40 nominal bases, 14 verbal roots, 12 indeclinables, 6 foundation quiz modes (including mixed).
- Introductory seven common vowel classes plus special ओ/औ patterns (गो/नौ); rare classes and consonant endings deferred. Dual appears only in explanation, not drills.
- Beginner filter: अ, आ, ई. सप्तमी practice limited to physical location and time. Mixed pool is intentionally smaller (91 items) due to conservative contextual screening. A case-specific prompt states the required case; mixed rounds should not force a single interpretation when more than one is natural. All nominal distractors now preserve the given number.

## Review checklist (for each record)
1. Check the source and originality. Do not copy the textbook question bank into the public site.
2. Check nominal base, gender, number and stem class; verify the correct inflected form, including णत्व, षत्व and vowel length. Check verbs for person, number, root and construction.
3. Read the entire completed sentence for natural idiom, agreement, correct case government and a plausible situation. Use simple classroom vocabulary. Prefer one concept at a time.
4. Check all alternatives, not just the key. If another answer is natural in context, accept it, constrain the prompt to a specific case/meaning, or omit the item from mixed/error-correction modes. Do not require an artificial interpretation.
5. Check teaching level, explanation, and transliteration/sandhi convention. The site expects standalone forms before external sandhi. Keep unlearned grammatical concepts out of early target questions.
6. Record corrections in the source generator, regenerate, and approve the *exact revision* only after review. Keep original IDs for editorial corrections; assign a new ID for a substantially new question.

## Workflow
From repository directory, with Python 3:
```
python data/build_bank.py
python data/build_basics.py
python data/qc.py
```
Review `data/teacher_review.tsv` and `data/basics_review.tsv` in a spreadsheet. Copy your edited review sheets elsewhere before rerunning the generator, which regenerates those sheets. The optional release gate uses a separate `data/teacher_decisions.tsv` with columns `id`, `revision_hash`, `decision`; use the exported hash, `approved` as decision, and IDs `noun:<base>` or `verb:<root>` for foundational vocabulary. A changed record invalidates its approval. Run `python data/qc.py --release` before pushing. The gate is manual (not a GitHub Actions requirement); it does not certify lesson prose, drawings, or slot combinations. Review those separately.

## What was actually tested
- Structural assertions: unique IDs and prompt keys, exactly one blank, answer/distractor disjointness, same-number distractors, consistency with the authored paradigms, NFC, JSON/JS parity, locative scope, base labels and final-vowel labels. These checks are not proof of grammatical correctness.
- Browser smoke tests in Chromium with assets inlined: home page and foundation link, six foundation modes completing ten reveal-based questions each, mobile width at 390 px, main exercise reveal and next. File URL navigation is blocked in the test environment; deployed site and all possible combinations not tested. Existing slot module unchanged and not reaudited.
- Sanskrit authoring and editorial screening carried out; independent morphology tool validation and teacher review remain pending. All records marked editorial_draft.

## Future independent references
- Pāṇini 1.4.14, 4.1.2, 3.4.78: underlying सुप्/तिङ् categories, not merely visible endings. https://learnsanskrit.org/vyakarana/subanta-1/sup/
- Vidyut morphology generator: https://vidyut.readthedocs.io/en/latest/prakriya.html — useful for independently checking forms and derivations. Not run in this build.
- Sanskrit Heritage morphology/dictionary: https://sanskrit.uohyd.ac.in/SKT/manual.html — useful for independent checking, not a guarantee of sentence meaning. Not run against individual records in this build.

For scaling, maintain a curated lexicon, select compatible subject–object–verb groups, and generate candidate sentences in small batches. Check each resulting sentence or use an explicitly approved constrained template; do not auto-publish arbitrary combinations. Track provenance and teacher approval separately from student history.

## Version 0.4 redesign checks

- The main bank and foundation JSON files are unchanged from v0.3. All 206 sentence/verb IDs preserved. A slot-machine spelling correction: पत्रिकाणाम् → पत्रिकानाम्.
- Structural bank QC passed; JavaScript syntax checks passed.
- Chromium smoke tests on isolated HTML with the original local styles and scripts inlined passed: home, lesson warm-up, ten-item round, hints, reveal, retry, mixed identification, typing, repair, progress display, foundation quiz, slot choice/typing/oral, and 390px-wide layouts with no horizontal page overflow or JS errors.
- Direct file-URL and local HTTP navigation were blocked in the test environment; actual relative-resource loading, browser storage across reloads, cross-page links and live GitHub deployment were not tested. User should test the extracted files in their browser.
- Teacher approval and independent linguistic validation of the full question bank remain pending. Sanskrit instruction simplification is an editorial pass, not a guarantee of official Level 1 certification.

## Version 0.5 — classroom navigation and print

- Added four case/mixed shells, common case navigation, concept filters, selected-case mixed practice, and a print worksheet page. No edits to question data, IDs, stored progress key or grading functions. `make_pages.py` regenerates the four shells.
- Chromium isolated-inline browser tests: all five practice entry pages loaded; selected module remained correct; scoped pages hid the other modules; mixed subset excluded the unchecked case; answer checking and next question worked. All four worksheet presets produced 25 distinct IDs and matching answers; beginner stems and singular/plural were respected; mixed worksheets honored mixed eligibility; an insufficient pool warned and generated fewer items, and no case selection disabled generation. Mobile width 390px showed no horizontal overflow on home, dedicated lesson, mixed, worksheet, basics and slot pages. JS syntax checks passed.
- Chromium print-to-PDF checks: 25 student questions (1 Letter page), matching key (1 page), combined (2 pages), 50 student questions (2 pages). Native print dialog and actual Windows printer output require local testing. Direct file/URL navigation is blocked by the test environment; tests used the actual HTML/JS/CSS in an isolated inline document, not the deployed GitHub Pages site. Previous grammatical review requirements remain; no new sentence content was added. The bank is still draft content for teacher review.
