# Work 758 — Smooth weighted relation-chart charter

Status: complete. Date: 2026-09-02.

The campaign contract is frozen in
[smooth-weighted-relation-chart.md](smooth-weighted-relation-chart.md).  Its
executable charter is
[apoly/smooth_weighted_chart_charter.py](apoly/smooth_weighted_chart_charter.py),
with evidence
[evidence/smooth-weighted-chart-charter-v1.json](evidence/smooth-weighted-chart-charter-v1.json).

## Governing separation

The proposed structure has three distinct layers:

\[
\text{discrete typed chart}
+\text{ smooth realization plots}
+\text{ topological/homological shadow}.
\]

The harmonic-Catalan paper supplies an exact weighted-convolution and
parameter-derivative fixture.  It is not treated as a theorem about
associahedral geometry.  The diffeological-sheaf paper supplies a structural
stimulus for finite plot and sheaf adapters.  Its general adjunction theorem is
not imported as an unverified dependency.

## Frozen discipline

Six differential objects have separate requirements.  In particular, a
differential is not a gradient without a metric, a second jet is not a
covariant Hessian without connection data, and a Jacobian determinant is not
available across unmatched dimensions.  Infinitesimal kernel containment is
not promoted to global fold descent.

Seven falsifiable targets, twelve adversarial controls, and the complete Work
758–776 map are fixed before experimentation.  Reflective and homological
scores may rank candidates but cannot certify or ingest them.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import smooth_weighted_chart_charter as m; print(m.self_check())'
```

All 16 charter checks pass.  Archive SHA-256:
`712582fc7f4babb72d61401c1dcd9a626ab964f671833de7e917ee6fdcf13e97`.
Report digest:
`0bc5ffc45c0c57fef9ff5f67809f497add60fbf3d328dc7dd7215a62a36c5897`.

> **Freeze evidence, not ontology.**
