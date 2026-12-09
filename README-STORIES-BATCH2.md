# Story batch 2 (incremental update to Version 0.6)

Extract this ZIP at the root of the existing vibhakti-practice repository. Replace the story files only. It requires the Version 0.6 website; it is not a standalone full-site distribution.

- Ten new stories, 93 new tagged forms; total 16 stories, 148 forms.
- Three comprehension questions with optional model answers for every story (48 total).
- Original six stories and all previous target IDs preserved, plus comprehension metadata.
- Student defaults remain द्वितीया, षष्ठी, सप्तमी; all other cases remain inactive except the existing teacher preview.
- New tales are original simple retellings, and everyday stories are newly written. Teacher review is pending.
- Story-specific inline vector sketches; no external image downloads.
- Source information retained in the data but not displayed in the student interface.
- Existing question bank, navigation and separate विभक्ति pages are not changed.

## Checks
Data integrity and JavaScript syntax passed. Isolated Chromium tests with inlined local resources checked all 16 stories, answer checking with stored forms, reading mode, optional comprehension answers, future-case preview, print content and narrow viewport overflow. Direct file navigation was blocked in the test environment, so test the extracted site locally; native printing and live deployment were not re-tested for this batch.

## Editing
Edit data/story_batch2.py for the new stories; run `python data/build_stories.py` to regenerate the JSON and JavaScript. The established editorial standards still apply. Keep IDs stable, and avoid unnecessary compounds and dual forms in new beginner material.

## Teacher corrections
- अनेके कपोताः; omit हे in direct address throughout the story bank.
- Keep सुदामा only in the nominative in this story; use तस्य पत्नी and मित्रम् instead of consonant-stem forms.
- The two guidance files include these rules. Existing target IDs remain unchanged; krishna-sudama-06 now tests मित्रम् instead.
- This correction was checked for data integrity and JS syntax; browser and native print behavior were not re-tested.
