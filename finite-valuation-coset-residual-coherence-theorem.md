# Finite addressed valuation--coset residual coherence theorem

Status: proved at Work 2251. Date: 2026-09-09.

## Definitions

Let \(W\) be the finite polynomial-coordinate window of Work 2219.  Its
rank-\(r\) vertices are rational affine classes of extendable coordinate
prefixes, and its simplices are witnessed nested flags.

Let \(A_f^+\) be a finite rational chart of an ordered logarithmic apartment
with polynomial-coordinate address \(f\), normalized by a base coordinate.
For each nonnegative ratio coordinate define

\[
q(r)=\min(1,r),\qquad e(r)=\max(0,r-1).
\]

Let \(\nu_{f,\alpha}\) be the monomial valuation in the addressed coordinate
system.  Let \(\mathcal G\) be the finite action groupoid of apartment and
coset representatives.  Let \(\mathcal P\) contain the exact relation disk
\(B\circ A=C\circ B\).

## Theorem

On the declared finite carriers:

1. **Ranked incidence.**  Every admitted type-\((1,3)\) incidence in \(W\)
   factors through type two, and its type-two witnesses are retained.

2. **Valuation layer.**  Monomial valuation is multiplicative and satisfies
   the ultrametric sum inequality.  Strict cancellation is measured by a
   nonnegative leading-coefficient residual.

3. **Addressed reconstruction.**  For a fixed \(f\) and base coordinate,
   \((q(r),e(r))\) uniquely reconstructs the projective logarithmic weight.
   It preserves the coordinate path metric and the product \(\ell^1\)
   metric.

4. **No address-free extension.**  There is no reconstruction from only
   (retained coset face, clipped weight, metric excess) on the union of the
   standard and \((x+y^2,y)\) apartments: the two inputs agree on those data
   and disagree on \(\nu(x)\).

5. **Groupoid completion.**  Adding apartment transition and stabilizer/
   fibre address separates that counterexample.  For a nested finite quotient
   \(X\to X/N\to X/G\), residual transporters compose and reconstruct direct
   transport when \(N\triangleleft G\); a nonnormal intermediate subgroup can
   make the second action undefined.

6. **Relative geometric coherence.**  The corrected curvature on the typed
   relation fan is \(K+\partial j\), satisfies Stokes on every subpatch, and
   leaves total angle defect unchanged.  The verified tame factorization
   loop is filled by an ETP 2-cell whose multiplicative boundary is identity.

7. **Search covariance.**  Degree reduction, logarithmic distance, and
   curvature admissibility are legitimate ranking features, but confer no
   semantic authority.  Alternate proof paths and hostile fibres remain part
   of the relation complex.

## Proof

Clause 1 is the exact relational identity
\(I_{13}=I_{12}\circ I_{23}\) from Work 2223.  Clause 2 follows from exponent
addition in products and the support maximum in sums, with Work 2224's strict
cancellation witness.  Clause 3 is the coordinate identity
\(r=\min(1,r)+\max(0,r-1)\), followed by zero-sum normalization; monotonicity
gives the path-metric formula.  Clause 4 is Work 2230's pair of valuations,
where \(x\) has values \(-1\) and \(-2\).  Clause 5 is the exact
\(S_3\supset A_3\) transporter decomposition and its nonnormal hostile
control.  Clause 6 is the incidence-boundary audit over all 128 fan
subpatches together with sparse polynomial verification of the relation
disk.  Clause 7 is an authority rule, certified by retention of all 516
ranked recipes before independent reconstruction.  \(\square\)

## Scope

This theorem is finite, rational, chartwise, and relative.  It does not
prove that Lamy's global projection is a homotopy equivalence, that valuation
complexes in arbitrary dimension are CAT(0) or buildings, that the displayed
residual is globally canonical, or that every project lineage inhabits this
carrier.  Those statements remain frontier questions.

