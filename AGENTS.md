# Instructions for coding agents — विभक्ति-अभ्यासः

Read `EDITORIAL_GUIDE.md` before editing lessons, exercises or interface copy. Its Sanskrit, pedagogy and visual rules apply to every page, including games, generated questions and feedback.

## Scope and workflow
- This is a static GitHub Pages site for Sanskrit learners, particularly Samskrita Bharati Level 1 students. Keep it lightweight and usable on phones and offline from `index.html`; do not introduce a backend, accounts, a framework or external paid services without explicit approval.
- Preserve existing question IDs, browser progress key, game behavior and URLs (`index.html`, `basics.html`, `slot.html`). Do not replace unrelated features. Before changing files, inspect the current repository and `git status`; never discard the owner's edits.
- Use `data/build_bank.py` and `data/build_basics.py` as the editable content sources. Regenerate JSON and JS together. Treat teacher review and approved corrections as authoritative. Never mark generated Sanskrit as teacher-approved without the teacher's explicit approval. Preserve review decisions separately with revision hashes.
- Add original examples, not copied workbook exercises. The teacher's scans and transcriptions are private curriculum references; do not commit or publish them, or personal/student information. Do not add external images or corpora without verifying redistribution rights and documenting provenance.
- Keep examples within the taught scope. No dual forms in instructions or beginner exercises. No विषयाधारः in the current सप्तमी practice. Default noun exercise filter: अ, आ, ई; other familiar endings only by explicit selection. Never generate combinations by free random mixing without validating meaning and grammar.
- Keep Sanskrit primary and English available in collapsed help. Prefer simple independent words over compounds except necessary technical terms. Do not replace Sanskrit grammatical terms with misleading approximations.
- Follow the paper-and-ink design in `paper.css`; do not revert to a generic rounded-card dashboard. Use consistent colors for grammatical roles and make meaning clear without color alone.

## Before handing off
1. Run `python data/build_basics.py`, then `python data/qc.py` when changing data; the QC script rebuilds the main bank. Review changes in the generated TSVs. `python data/qc.py --release` is the explicit teacher-approval gate, not a substitute for linguistic review.
2. Check JS syntax and test actual browser behavior: home, basics, lessons, main modes, mixed filter, hint/reveal/retry, progress and slot game; test phone width and keyboard interaction. State what was not tested.
3. Preserve data IDs and avoid changes to scoring semantics without explicit approval. Update README/QC with changes and limitations. Do not push or deploy without the user's request.
