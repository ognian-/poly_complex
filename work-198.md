# Work 198 — factor observables and the COPY-defect factorization

Status: complete.

Date: 2026-08-28.

Sixth work of the Interacting Semantic Carrier Atlas campaign.

## 1. Outcome

Work 198 decorates the polynomial/native panel with selected prime
valuations, Newton/Minkowski data, sampled tropical profiles, and exact
factor signatures.  The observables are useful but deliberately incomplete.

The strongest interaction is an exact factorization of representation error.
For the fresh-occurrence distributivity polynomial

\[
p_f=x_Ly+x_Rz
\tag{198.1}
\]

and COPY defect \(\delta=x_R-x_L\),

\[
\boxed{
p_f-x_L(y+z)=\delta z,
\qquad
p_f-x_R(y+z)=-\delta y.
}
\tag{198.2}
\]

Thus both invalid projections fail through the same occurrence defect.  COPY
sets \(\delta=0\), making both errors vanish.  This binds factorization,
fresh occurrence semantics, COPY, and contraction in one exact law.

## 2. The selected observables

For \(f\in\mathbb Z[x,y,z]\), Work 198 records:

* the support and Newton vertices;
* \((\operatorname{ord}_x,\operatorname{ord}_y,
  \operatorname{ord}_z,v_2(\operatorname{content}))\);
* exact factor content and irreducible signature;
* a trivial-valuation tropical profile on 27 weights; and
* a coefficient-\(2\)-adic tropical profile on the same weights.

For

\[
p=x(y+z)=xy+xz,
\tag{198.3}
\]

the Newton polytope is the segment with endpoints

\[
(1,1,0),\qquad(1,0,1),
\tag{198.4}
\]

and the selected valuation is \((1,0,0,0)\).  Both detect divisibility by
\(x\).  The quotient

\[
\mathbb Z[x,y,z]/(x)\cong\mathbb Z[y,z]
\tag{198.5}
\]

is a domain, so \(x\) is prime in the declared ring.  The support criterion
“every exponent has positive \(x\)-coordinate” agrees with
\(\operatorname{ord}_x>0\) on all six panel polynomials.

## 3. Minkowski factor signals

The product rule for positive Newton semantics is witnessed exactly:

\[
\operatorname{Newt}(x(y+z))
=\operatorname{Newt}(x)+\operatorname{Newt}(y+z).
\tag{198.6}
\]

The left summand is the point \((1,0,0)\), visibly detecting the monomial
factor \(x\).  A second exact certificate verifies

\[
\operatorname{Newt}((x+y)(x+2y))
=\operatorname{Newt}(x+y)+\operatorname{Newt}(x+2y).
\tag{198.7}
\]

These are positive factor witnesses, not unique-decomposition theorems for
polytopes.

## 4. Two load-bearing collisions

First,

\[
x(y+z)\qquad\text{and}\qquad x(y+3z)
\tag{198.8}
\]

have the same Newton polytope, selected valuations, trivial tropical profile,
and sampled \(2\)-adic tropical profile.  Their linear factors differ.

Second,

\[
r=x^2+3xy+2y^2=(x+y)(x+2y)
\tag{198.9}
\]

and

\[
s=x^2+xy+y^2
\tag{198.10}
\]

have the same support, Newton segment, selected valuations, and trivial
tropical profile; \(r\) is reducible over \(\mathbb Z\), while \(s\) is
irreducible.  The coefficient-sensitive \(2\)-adic sample distinguishes this
pair, showing both the value and the limitation of refining the observable.

Consequently none of the chosen Newton, valuation, or tropical readings is
promoted to a complete factor invariant.

## 5. Factor data on the native carrier

The Work-195 patch carries \(p(x)=x\).  Its exact factor signature is
\(((x,1))\), its selected valuation is \((1,0,0,0)\), and its Newton polytope
is the point \((1,0,0)\).  The decoration agrees on all five native vertices,
six native edges, and two native faces with no failure.

This is the first factor observable literally attached to the non-Boolean
native carrier.  All occurrence and face tokens remain; no new “factor cell”
is inferred from the label.

## 6. COPY defect over integers and over \(\mathbb F_3\)

Equation (198.2) holds symbolically in
\(\mathbb Z[x_L,x_R,y,z]\).  Over the Work-151 \(\mathbb F_3\) calibration,
the 81 fresh assignments split evenly:

| \(\delta\) | assignments |
|---:|---:|
| 0 | 27 |
| 1 | 27 |
| 2 | 27 |

The two naive projections each fail 36 times.  Every failure has
\(\delta\ne0\), while the diagonal has zero failures.  This recovers the
Work-151 census and explains it algebraically: the errors are multiples of
the COPY defect.

Five contraction plans are therefore classified:

| plan | result |
|---|---|
| explicit COPY | exact common four-port semantics |
| fresh pullback along \(\delta=0\) | exact after guard |
| retain \(\delta\) | exact, but at a richer five-port type |
| discard \(x_R\) | rejected, 36 mismatches |
| discard \(x_L\) | rejected, 36 mismatches |

No single plan is declared ontologically preferred; interface and cost data
will matter in Work 200.

## 7. Same semantics, different factor syntax

Work 151's factored, distributed-shared, diagonal-fresh, and explicit-COPY
views have the same 27-point boundary support and three exact tensor
comparisons.  Only one view presents \(x(y+z)\) syntactically as a product;
the others present \(xy+xz\) or relation gates.

Exact polynomial factorization recovers the same factors after semantic
evaluation, but syntax alone does not.  Conversely, equivalence of the four
common-interface views does not create a raw fresh adapter: the fifth view
still needs \(\delta=0\) or a richer boundary.

## 8. Consequence for the unified direction

Three previously separate ideas now meet:

```text
factor/prime x
    -> Newton and valuation observables
    -> native non-Boolean carrier at p=x;

fresh occurrence split
    -> COPY defect delta
    -> factored semantic error delta*z or -delta*y;

representation choice
    -> contraction plan with an explicit guard/interface.
```

The COPY-defect law is especially promising because it turns representation
loss into a factorized obstruction rather than a binary mismatch count.

## 9. Verification

The gate rebuilds six exact polynomials, their supports, hulls, valuations,
factor lists, and tropical samples; verifies both Minkowski certificates and
both collisions; attaches the native factor data; reconstructs all 81 COPY
assignments; and reads only Work 151's pinned report surface.  Eleven focused
mutations are rejected.

The report identifier is

```text
Coh_poly/work198-factor-observable-probe/v1
```

with digest

```text
8ea68b9aeba039e6df38b0c4706c85cdff2b87177227d6f03a079abf8a5338e7
```

Work 199 asks whether EML sharing, factor occurrence forgetting, and one HDAG
fold admit chain maps whose cones measure the corresponding losses.
