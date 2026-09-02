# Work 783 — Residuals as typed cocycles

Status: complete. Date: 2026-09-02.

[apoly/typed_residual_signatures.py](apoly/typed_residual_signatures.py)
defines eight residual families and tests their native comparison and
composition laws. Evidence is frozen in
[evidence/typed-residual-signatures-v1.json](evidence/typed-residual-signatures-v1.json).

## A common law, with two genuinely different forms

For parallel linear maps, write `δ(f',f)=f'-f`. Then residuals of composites
obey the exact twisted cocycle identity

\[
\delta(g'f',gf)=g'\delta(f',f)+\delta(g',g)f.
\]

All 256 rational matrix panels pass. Plain addition of the two residuals has
counterexamples because the surrounding maps transport them.

For group-valued transport, write `Δ(f',f)=f'f^{-1}`. The corresponding law
is nonabelian:

\[
\Delta(g'f',gf)
=\operatorname{Ad}_{g'}\!\bigl(\Delta(f',f)\bigr)
 \Delta(g',g).
\]

All 256 noncommutative matrix panels and 256 permutation panels pass. Naive
unordered multiplication fails. This is a stronger organizing principle than
calling every discrepancy a scalar: residual composition is cocyclic, but
its coefficient action matters.

## Why the remaining families stay typed

A relation symmetric difference can disappear after a many-to-one outside
context or survive after a separating context. Two monomial presentations
can normalize to the same ideal even when their generator lists differ.
Metric compatibility is the vanishing of `TᵀGT-G`, not of transport
holonomy. A chain residual is the actual composite `d²`. These operations
cannot be interchanged.

The familiar scalar collision is retained: a three-cycle plus a fixed point
and a double transposition have the same cycle defect but different orders.
The type checker rejects attempts to combine residuals with different kinds
or coefficients.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import typed_residual_signatures as m; print(m.self_check())'
```

All 17 checks pass. Archive SHA-256:
`122e9881462f568c4a7b113b461e5297dcf224a394afc7765a9a066546812cd7`.
Report digest:
`d7a3a2ec2beb42218f88f844e9e24a27f9db84da765921a2e2489f3a5230df1e`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
