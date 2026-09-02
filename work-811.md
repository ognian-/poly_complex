# Work 811 — One cyclotomic residual joins five lineages

Status: complete. Date: 2026-09-02.

[apoly/cyclotomic_attachment_geometry.py](apoly/cyclotomic_attachment_geometry.py)
constructs a fresh degree-`k` attachment family and follows its exactness
residual through polynomial, factorization, local-system, dimensional, fold,
and metric presentations. Canonical evidence is in
[evidence/cyclotomic-attachment-geometry-v1.json](evidence/cyclotomic-attachment-geometry-v1.json).

## The object-per-dimension chain exposes the common residual

For a circle character `z`, the degree-two, degree-one, and degree-zero
objects carry

\[
C_2\xrightarrow{1+z+\cdots+z^{k-1}}C_1
\xrightarrow{z-1}C_0.
\]

Their composite is

\[
\boxed{z^k-1}.
\]

Consequently the same expression is simultaneously:

- the obstruction to a genuine chain complex;
- the higher-cell holonomy-extension gate;
- a polynomial with cyclotomic strata;
- the Fox factorization `(z-1)S_k(z)`;
- a unit-circle metric potential after taking squared norm.

On the exact locus, the trivial character gives Betti dimensions `(1,0,0)`;
a nontrivial extending character gives `(0,0,1)`. Off the exact locus no
homology is assigned. This makes the dimension objects operational: the two
factors are adjacent boundary maps, not merely labels on one scalar formula.

## Factorization and fold structure

For degrees one through twenty-four the probe verifies

\[
x^k-1=\prod_{d\mid k}\Phi_d(x),
\]

and 552 modulus/degree panels recover exactly `gcd(k,N)` extending `mu_N`
characters. A character lies in the `Phi_d` stratum precisely when its order
is `d`, so factorization explains the jump locus rather than merely counting
it.

All 144 nested panels also verify

\[
x^{ab}-1=(x^a-1)(1+x^a+\cdots+x^{a(b-1)}),
\]

which presents degree-`ab` attachment as a relative/nested factorization
rather than an expanded collection of scalar rewrites.

## Metric is informative but deliberately non-faithful

The squared residual

\[
E_k(\theta)=|e^{ik\theta}-1|^2=2-2\cos(k\theta)
\]

has Hessian `2k^2` at every exact root. It supplies a useful stiffness scale,
but roots in different cyclotomic strata collide metrically. The factor label
separates what Hessian and homology can both miss. Conversely, a stationary
maximum and a tiny positive near-root energy show that critical or near-zero
does not mean exact.

This is the sought cross-lineage bridge: not a declaration that five subjects
are identical, but one recoverable residual with several typed, differently
faithful factorizations.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import cyclotomic_attachment_geometry as m; print(m.self_check())'
```

Archive SHA-256:
`ab69b2c72f15ed2bd4e862bc83111ac4953453637672ba226cdf47980113a3c2`.
Report digest:
`00dd5f5d548899813f726f5226bf551fce9f5c4610814e1ed5ce688ff7d5cb2b`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
