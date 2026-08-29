# Work 392 — Symbolic Higher-Residue Families

Status: complete. Date: 2026-08-29.

The higher-residue construction is no longer an `E6` table.  For

```text
f = x^a+y^b+lambda*x^r*y^s
```

the two inverse partials have closed coefficient schemas:

```text
[lambda^n] 1/f_x
  = (1/a)(-r/a)^n x^(-(a-1)+n(r-a)) y^(ns),

[lambda^n] 1/f_y
  = (1/b)(-s/b)^n x^(nr) y^(-(b-1)+n(s-b)).
```

Composed with the Kim–Kim `Phi` recursion, these formulas construct any
requested `(lambda,u)` coefficient by a finite exact calculation.  This
defines the entire formal pairing coefficientwise over `Q[[lambda,u]]`; it
does not materialize an infinite matrix or assert analytic convergence.

Five bounded families validate the schema: four semiquasihomogeneous germs
and the marginal quartic family.  Every leading matrix is the expected
perfect Fermat residue form, and every retained coefficient satisfies parity
symmetry.  The generic `E6` instance exactly reproduces Work 386.

The primary stress window reaches `(lambda^24,u^5)`, retains higher terms
through `u^4`, and remains sparse after the Čech residue selection.  It is a
demand-driven finite observation of an all-order constructor, not an expanded
completion.

Five guards remain active.  Marginal families retain their discriminant;
lower-weight perturbations do not inherit constant type; nonisolated leading
parts do not get finite matrices; bad characteristic forks before dividing by
`a,b,r,s`; and formal coefficients do not imply global analytic continuation.
Frozen reports were trusted without replay.

```text
report  Coh_poly/work392-symbolic-higher-residue-families/v1
digest  05bf89718eaa04887a5f2610e6daeca888e2154336d10d6cd1df63493bab1880
source  2775604f3977f0a05a3b2ed6c05c4d0b5175f8f47eb9a2ca46973abb28642cd1
```

> **Freeze evidence, not ontology.**
