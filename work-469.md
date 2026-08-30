# Work 469 — the tiered rectangular history theorem

Status: complete. Date: 2026-08-30.

## Outcome

The `A=RS`, `B=SR` discovery extends well beyond the Work 463 integer
fixture, but only through three carefully separated tiers.

Let `R` be `m x n` and `S` be `n x m`.

### Tier 1 — arbitrary semirings and free histories

Closed alternating histories contributing to

\[
\operatorname{tr}((RS)^k)
\quad\text{and}\quad
\operatorname{tr}((SR)^k)
\]

are in bijection by moving the initial `R` or `S` interface across the cyclic
base point.  Their words are cyclic rotations, not literal equal words.

For the symbolic `2 x 3` panel, periods one through three have respectively

~~~text
6, 36, 216
~~~

histories on each side.  The free noncommutative trace polynomials differ
literally in every period but agree exactly after quotienting words by cyclic
rotation.

### Tier 2 — commutative semirings or cyclic traces

If weights commute, cyclic rotation preserves the product.  Therefore

\[
\boxed{
\operatorname{tr}((RS)^k)=\operatorname{tr}((SR)^k),\qquad k\ge1.}
\]

The same conclusion holds for noncommutative coefficients after applying a
trace functional satisfying `tau(ab)=tau(ba)`, or in the additive cyclic
quotient by commutators.

The executable exhausts all 4,096 pairs of binary `2 x 3` and `3 x 2`
matrices.  For natural, Boolean, and tropical arithmetic it checks periods
one through four:

~~~text
49,152 exact trace identities, 0 failures.
~~~

### Tier 3 — commutative rings

Over a commutative ring, the Sylvester identity gives

\[
\boxed{
\det(I_m-tRS)=\det(I_n-tSR).}
\]

Hence finite determinant-defined zeta denominators agree.  All 4,096 binary
rectangular pairs satisfy the independently calculated polynomial identity.

Determinants are not promoted to arbitrary semirings merely because their
trace tier exists.

## Noncommutative boundary

For

\[
r=E_{12},\qquad s=E_{21},
\]

one has

\[
rs=E_{11}\ne E_{22}=sr.
\]

Thus raw noncommutative `1 x 1` matrix traces need not agree.  Applying the
ordinary inner matrix trace sends both to `1`, exhibiting exactly how a
cyclic trace repairs the comparison.

The earned presentation theorem is consequently about cyclic histories,
commutative evaluations, or explicitly cyclic trace targets—not about
untyped equality of `RS` and `SR`.

~~~text
report  Coh_poly/work469-rectangular-history-presentation/v1
digest  3c7d916536692368faf2b3d386a36cdd000a7efb1800ecaf62b62f031ce45502
~~~

> **Freeze evidence, not ontology.**
