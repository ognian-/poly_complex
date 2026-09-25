# Theory271 — preserved pre-review evidence

`theory271-geometry.json` is the first exact polynomial receipt. Its Mellin
proof hash addresses the pre-review text now preserved at
`evidence/theory271-mellin-before-normalization.md`. Independent review asked
that the inherited 1/(2 pi i) normalization be explicit. The current proof
and `theory271-geometry-v2.json` contain that clarification; no residue formula
or convergence conclusion changed. The old receipt is not silently overwritten.

`theory271-retrieval-run.json` and its freeze use the original
`apoly/theory271_live_search.py`, which remains byte-frozen. Independent review
found selected unknown-source freshness and early API-budget guard issues.
The maintained `theory271_live_search_current.py` facade adds those checks;
its regression receipt is distinct. The original selected source cards were
independently checked against44 source-file hashes, so the review does not
retroactively call stale data a measured outcome.

One preliminary direct unittest invocation failed because the glibc wrapper
changes cwd to `/`; the absolute-path rerun passed all11 operator tests.
No mathematical or implementation patch was needed for that invocation error.
