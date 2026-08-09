# 2026-08-09 opus-vision run  (current submission)

Hidden-set run producing the committed `submission.json`.

| stage | model | notes |
|-------|-------|-------|
| s0 extract   | docling + easyocr, image crops transcribed by `claude-opus-5` | 306 docs, 918 image transcriptions |
| s1 registry  | `claude-sonnet-5` | reused from the earlier chain run; output verified correct (see below) |
| s2 dossiers  | `claude-opus-5` | all 27 borrowers |
| s3 categorize| `claude-opus-5` | all 27 borrowers |
| s4 agent     | `claude-opus-5` | all 84 cells |

Result: 84/84 cells, 42 BREACH / 42 COMPLIANT, valid strict JSON, no non-finite
or negative `actual`, 31 cells with null evidence.

## Why s1 was not re-run on opus
The registry is the output of deterministic code plus a classification whose
result was independently verified: every account resolves (incl. KC = TELE-4471),
exactly one non-stale credit agreement per account, all 21 audit drafts flagged
stale, and B3's image-only staleness banner caught by both `STALE_RE` and the
`superseded_by_period` rule. Re-rolling 307 classifications risked regressing a
verified artifact for no expected gain.

## Fixes that landed in this run
- s1: English stale banners; deterministic newest-covenant-period rule (recovers
  B3 `ed8c1f75dafe`, whose banner exists only as an image).
- s2: company-name fallback in `docs_for()` recovers 27 documents that print no
  account id (3 of them final audit reports, incl. G2's only one); per-quarter
  covenants must split into `<base>_q1..q4`; multi-limb (AND/OR) verdict rule;
  rule 9 narrowed so a clause-mandated add-back is applied even when the item
  sits outside the subtracted categories (fixes G1 6.1, KC 6.1).
- s3: starved-category guard — a category a formula divides by that has no
  genuine rows is re-checked instead of silently zeroing the denominator.
- s4: non-finite `actual` now fails the cell (previously `-Infinity` reached
  `submission.json` and made it invalid strict JSON).

## Known open item
H4 6.1 omits an add-back its clause appears to mandate; both sonnet and opus
produce the same formula, so it predates these changes and the rule-9 fix did
not catch it.
