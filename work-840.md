# Work 840 — Relation identities have their own off-shell residual

Status: complete. Date: 2026-09-02.

[apoly/crossed_secondary_residual.py](apoly/crossed_secondary_residual.py)
constructs an exact nonabelian secondary residual. Canonical evidence is in
[evidence/crossed-secondary-residual-v1.json](evidence/crossed-secondary-residual-v1.json).

## A transported equality, not another relator equation

For the based identity candidate

\[
\Sigma=A({}^{w}B)^{-1},
\]

its boundary under a representation is

\[
\boxed{
\mathcal R_2(\Sigma)
=\rho(r_A)\bigl(\rho(w)\rho(r_B)\rho(w)^{-1}\bigr)^{-1}.}
\]

Thus the second residual vanishes precisely when the two relator holonomies
agree after based transport.  It can vanish away from the first exact locus:
among all 216 `S3` triples `(r_A,r_B,w)`, 36 have zero secondary residual and
30 of those still have nontrivial individual relator holonomy.  First
exactness implies secondary closure, but the converse fails.

The transport is essential; the naïve unwhiskered comparison disagrees on a
nonempty family, and abelian parity has false zeros.  A Peiffer word behaves
differently again: its boundary vanishes in all 36 pairs by the structural
action law.  Candidate closure, Peiffer triviality, survival beyond Peiffer,
and actual higher-cell attachment remain four separate gates.

This is the first genuinely nonabelian off-shell interpretation of
`Omega2` in the new campaign.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m crossed_secondary_residual
```

All 14 checks pass. Archive SHA-256:
`002d6ec076e7df8e8b0556dfe7eb51cddd0d13daf8bed80f5ef024814e667b02`.
Report digest:
`3fef9973b73c3e3b44fbb3f912a5706e352aee87731e7f2892f0e631734fbd04`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
