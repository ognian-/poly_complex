# Work 897 — Kernel and cokernel losses cancel through one boundary map

Status: complete. Date: 2026-09-03.

The campaign charter is
[proof-geometry-kahler-campaign.md](proof-geometry-kahler-campaign.md).  The
first mathematical implementation is
[apoly/balanced_finite_map_cancellation.py](apoly/balanced_finite_map_cancellation.py),
with evidence in
[evidence/balanced-finite-map-cancellation-v1.json](evidence/balanced-finite-map-cancellation-v1.json).

## Balanced cancellation theorem

For composable finite maps `q:X->Y` and `p:Y->Z`, freely linearized over any
field, the standard kernel--cokernel sequence contains

\[
\ker k[p]\xrightarrow{\delta}\operatorname{coker}k[q].
\]

Writing `C=rank(delta)`, Theory 58's ambiguity and void dimensions satisfy

\[
\boxed{A(pq)=A(q)+A(p)-C,\qquad
V(pq)=V(q)+V(p)-C.}
\]

The earlier signed receipt `rho=A-V` is additive because the same `C`
cancels from both sides.  It can therefore vanish while both ambiguity and
void remain nonzero.  This is the precise warning needed for proof
compression and conjectural bijections: an Euler shadow cannot certify
existence or uniqueness separately.

The connecting rank splits over fibres of `p`.  If a `p`-fibre has `m`
elements missed by `q`, its contribution is `m` when another element of the
fibre is hit, and `m-1` when the whole fibre is missed.

## Finite evidence

All 133,300 composable pairs with nonempty set sizes at most four are checked.
The connecting rank is independently computed over `F_2`, `F_3`, and `F_5`
in 399,900 panels.  Exactly 86,060 pairs have positive cancellation rank; all
balanced formulas and rank bounds pass.

This is a general finite-map theorem with a bounded exhaustive regression,
not a claim about arbitrary weighted or nonlinear observers.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m balanced_finite_map_cancellation
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
