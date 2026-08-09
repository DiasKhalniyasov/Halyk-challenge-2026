# 2026-08-09 sonnet-vision run

Hidden-set run on `anthropic/claude-sonnet-5` (s2-s4), over extracts produced by
docling + Claude vision image transcription (s0, `claude-opus-5`).

- 84/84 cells, 43 COMPLIANT / 41 BREACH.
- KNOWN DEFECT: J2 6.3 `actual` is `-Infinity` -> `submission.json` is not valid
  strict JSON. Cause: s3 classified TXN-J2-0043 (Irtysh Petroleum Trading JSC,
  +11,391,318.07, spread=1) as a decoy, leaving `cat('revenue')` = 0 and zeroing
  the denominator of all three EBITDA-based J2 covenants. Sonnet reproduced this
  twice with the LLM cache cleared; opus-5 classifies the same row correctly on
  the first pass. Superseded by the opus re-run.
