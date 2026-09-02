# Work 784 — Minimal linear residual completion

Status: complete. Date: 2026-09-02.

[apoly/minimal_linear_residual_completion.py](apoly/minimal_linear_residual_completion.py)
implements and checks the campaign's central completion construction. Evidence
is frozen in
[evidence/minimal-linear-residual-completion-v1.json](evidence/minimal-linear-residual-completion-v1.json).

## The completion theorem

Let `p,q : V → W` be finite-dimensional linear maps and let

\[
\delta=q-p.
\]

Exact Gaussian elimination constructs the rank factorization

\[
\delta=CR,
\qquad
V\xrightarrow{R}\mathbb Q^r\xrightarrow{C}W,
\qquad r=\operatorname{rank}\delta.
\]

The route `p` can then be lifted to

\[
\widehat p(v)=(p(v),R(v))\in W\oplus\mathbb Q^r,
\]

and the recovery map `(w,u) ↦ w+C(u)` returns `q` exactly. No completion
through a smaller vector space can exist, since `rank(AB)≤dim R` for every
factorization through `R`. Thus the image/coimage of the route defect is the
minimal linear residual object, up to the usual change of residual basis.

All 138 shape/rank/seed panels pass for source and target dimensions one
through four and defect ranks zero through four. Zero defects add no state.

## A new contextual consequence

Postcomposition sends the defect to `hδ`, so its rank can only decrease. In
four of six exact panels the outside context hides part or all of the
residual; the identity context retains it. Therefore:

\[
\boxed{\text{minimal residual size is relative to the outside observer.}}
\]

This is the linear analogue of Work 783's relational example where an
outside context merges a symmetric difference. It also explains why a
globally fixed residual payload may be safe but nonminimal after folding or
observation.

Four controls reject a sub-rank completion, a raw target-space residual
advertised as minimal, extra state for a zero defect, and nonparallel input
maps.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import minimal_linear_residual_completion as m; print(m.self_check())'
```

All 15 checks pass. Archive SHA-256:
`b3cea2807808cedec20b516dcd9c3a2d25a447098311f4ed06a0839e39ff590b`.
Report digest:
`8805f255d243ba28c3684d651c9d0d73ee3a10894f79e604a82574a5a76699f2`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
