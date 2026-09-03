# Work 969 — factor orbits and Catalan transport descend nonabelianly

Status: complete. Date: 2026-09-03.

The exact finite adapter is
[apoly/nonabelian_factor_catalan_descent.py](apoly/nonabelian_factor_catalan_descent.py),
with frozen evidence in
[evidence/nonabelian-factor-Catalan-descent-v1.json](evidence/nonabelian-factor-Catalan-descent-v1.json).

## Result

The regular `S3` torsor has action-groupoid nerve counts

\[
  6,36,216,1296
\]

through degree three.  Its transition function satisfies the ordered
nonabelian Cech identity on all 216 triples.  Reversing the two transition
factors fails on explicit triples, so the cocycle is not an abelian label.

The same action simultaneously describes ordered factor strata:

| roots | orbit | stabilizer |
|---|---:|---:|
| distinct | 6 | 1 |
| one double root | 3 | 2 |
| triple root | 1 | 6 |

Every orbit has one symmetric coefficient image.  Thus collision strata are
not torsors: their action groupoids retain inertia erased by the orbit set.

Integer Catalan convolution commutes with the full `S3` action and with the
Reynolds projector.  It therefore restricts exactly to descended invariant
data.  The rational regular-module cochain complex has `H1=0`; a trivial
`F2` coefficient control has `H1` of dimension one, represented by the sign
character.  Averaging and positive-degree vanishing are consequently typed
by the coefficient ring.

This constructs the finite nonabelian algebraic adapter needed by the unified
framework.  It does not construct a nonsplit perfectoid `S3` cover or prove a
new completed-solid descent theorem; those remain separate realization and
effectivity obligations.

> **Freeze evidence, not ontology.**
