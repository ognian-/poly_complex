# Work 865 — Harmonicity is regime-relative

Status: complete. Date: 2026-09-02.

The executable theorem-status adapter is
[apoly/harmonic_metric_regime_controls.py](apoly/harmonic_metric_regime_controls.py),
with canonical evidence in
[evidence/harmonic-metric-regime-controls-v1.json](evidence/harmonic-metric-regime-controls-v1.json).

## Five predicates, one overloaded word

The campaign now distinguishes:

- a King moment-map solution for complex quiver representations;
- semistability of a non-Archimedean associated-graded Core;
- harmonicity inside the non-expansive subcategory;
- vanishing Lozenge curvature `F=0`; and
- one-phase support in the paper's categorical desideratum.

These are five typed predicates, not a definition by analogy.

King's regime has a proved polystable/harmonic equivalence.  The paper's
general non-Archimedean theorem proves only

\[
\boxed{\text{polystable}\Longrightarrow\text{harmonic norm}
\Longrightarrow\text{semistable}}
\]

under its spherically complete hypotheses.  Its `A_2` and `D_4` examples
show that neither converse holds.  The non-expansive subcategory has its own
stronger semistable/harmonic equivalence; it cannot be substituted for the
general theorem.

## Consequence for unification

Ten pairwise regime imports are blocked unless an adapter carries the
underlying metric object and hypotheses.  Five tempting reverse implications
are rejected, including the Work 858 central-curvature false zero

\[
\operatorname{ad}_F=0\not\Longrightarrow F=0.
\]

This is a productive separation: “harmonic” identifies a recurring role—a
selected minimal/balanced lift—while the defect being killed varies by
semantic species.

Whether spherical completeness can be removed remains the paper's Question
6.24, not a campaign theorem.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m harmonic_metric_regime_controls
```

All 13 checks pass. Archive SHA-256:
`d08239dfa12fbb55f524ac0f0b6b87bf5e8a024f72e947b856b4f502a3444980`.
Report digest:
`08bd5768a84345f23c38c466c704c13e2c15178f67697f955fb930bbb4d1c6ae`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
