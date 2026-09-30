# Theory331 — independent geometry and Work2 challenge

Baseline `0a9383c1ad20cd315671ee4c04470e5b1becb870`. Root requested this
read-only review after the completion lane. The reviewer is the reused
completion specialist, independent of the root-written geometry/Work2
proofs, not a fresh blind sentinel. Root alone repaired and publishes its
owned files. This record freezes the review and a read-only independent
Sage reconstruction; `automatic_promotions=0`.

## Inputs and exact scheme attack

`theory331-geometry-work2-review.json:input_sha256` pins the final reviewed
proofs, root backends, CAS receipt, tests, the actual inherited cubic,
the shared literal checker, and necessary Theory330 mathematical inputs.
`apoly/theory331_geometry_challenge.py` checks these fixed hashes before
execution. Changed inputs reject with ValueError; re-review, not automatic
repinning, is required. The script prints JSON only and never installs
receipts, downloads sources or edits reviewed files.

Starting independently from the actual rational cubic F and the three
literal minors, Sage reconstructs J, L, I, F0 and Q, with
`F=F0+x5Q` and `F0 in J`. It proves the following **scheme ideal** equalities,
not merely equality of degrees or class coordinates:

```text
(q1,q2)       = J intersect (x0,x1),
(J,F)        = (J,x5) intersect (J,Q),
(q1,q2,F)    = (J,F) intersect ((x0,x1),F),
(F,x0,q2)    = (F,x0,x1) intersect (F,x0,x3).
```

Independent Hilbert polynomial calculations give projective dimensions
and degrees `Sigma:(3,3), S:(2,3), U:(2,6), V:(2,3), Z:(2,12)`.
Each of the six rational functions has affine-cone dimension triple
`(carrier,numerator cut,denominator cut)=(4,3,3)`. This includes the three
coordinate pencils, not only the first three functions checked by the
root CAS. Hence no numerator or denominator vanishes identically on a
fundamental three-cycle component. Common supports S intersect U,
V intersect Sigma intersect X, and Z01 intersect Z03 each have affine-cone
dimension2, so no unintended shared surface component is being counted.

The middle W0 rational function warrants special care. Literally
`q2|x0=0=-x1*x3`, so `q2/(x1*x3)=-1` on every integral carrier component.
Its normalized principal divisor is0. Its expression
`WqH0-Z01-Z03` records the actual reducible **cut**, not a nonzero divisor
of the constant function. The fourth ideal equality above and exact Hilbert
inclusion-exclusion prove this scheme-union support decomposition; Z01,Z03
have cone dimension3 and common support dimension2. Cutting fundamental
carriers preserves their scheme multiplicities. At a generic point of a
surface component, only its containing carrier branch contributes; the
codimension-two overlaps do not create an extra surface coefficient.
This argument does not require the entire W0 carrier to be irreducible.

For each carrier, interpreting principal divisors on the normalization of
each integral component, weighted by its fundamental multiplicity and
pushed forward, is the correct integral convention. Proper numerator and
denominator cuts identify these divisors with the stated Cartier-cut
cycles. Exact six-divisor addition gives S+U+V-Z01-3Z02; the actual ideals
identify V=Z01, so the sum is S+U-3Z02. This is integral rational-equivalence
bookkeeping, not inference from rational cycle-class injectivity. The Gram
matrix has rank2 and kills (-3,1,1), matching the same relation and showing
that the new effective residual surface is not a new Hodge direction.

## Work2 mathematical attack and repaired executable counterexample

The integer chain change `w=e1, v=e2-e1` has determinant1 and preserves
`e1 wedge e2=w wedge v`. Direct Sage reconstruction transforms
`d1=(z-1,z-1)` and `d2=(-(z-1),z-1)^T` to `(z-1,0)` and `(0,z-1)^T`.
Thus the specified Koszul DGA decomposition and the exterior Tor generator
have the stated signs. The actual map `(s,t)->(s-t,t)` identifies the cover
with a connected cylinder. Deck z translates s; it acts trivially on its
ordinary H0,H1. The dual basis is alpha+beta,beta, pulling back to globally
exact ds and integral-period dt. Its determinant is1, so the original
oriented cup product is preserved before the cylinder kills degree2.
No generic cap naturality or Kummer-specialization theorem is needed.

The review found and reproduced a genuine bounded-service defect. The
allowed integral Laurent cycle

`p=-1000-1000z+1000z^2+1000z^3`

has augmentation0 and native filler
`q=1000+2000z+1000z^2`, since `(z-1)q=p`. Originally the service reparsed
this valid q through the **input** coefficient bound1000 and raised
ValueError. Root repaired it by retaining input bound1000 and using output
bound32000. That enlarged bound is proved, not guessed: each coefficient
of `(p-p(1))/(z-1)` is a partial sum of at most32 entered coefficients,
each of absolute value at most1000. Output exponents remain -16..15 and
there are at most32 terms, so the other input shape bounds also suffice.
The independent script reconstructs the repaired filler over integral
Laurent polynomials and verifies the exact boundary identity.

Equality-only fixed-field guards also originally accepted deck
`[True,1]`, retention integer1, and analogous geometry retention1. Root
repaired these with literal JSON checking and strict serialized fixed
values. The final review probes bool, float and tuple deck lookalikes,
integer retention, and tuple minors: all reject with ValueError. No
reviewed root files were edited by this reviewer. Final targeted Sage
runs pass all11 geometry tests and all15 Work2 tests; these include root's
regressions for the repair. The companion receipt records those actual
runs, while its own script reruns the exact mathematical and rejection
checks rather than invoking the whole test runner.

## Authority and limits

Within the pinned actual receiver no remaining mathematical falsifier was
found. The review adds exact scheme intersections, all six proper-cut
dimension guards, reducible-cut multiplicity bookkeeping and a real
service counterexample/repair. It does not prove smoothness or
irreducibility of U, enumerate every normalization component, emit a
topological five-chain, exhaust the Hodge target, or certify generic cover
specialization. Exact Sage arithmetic is not a kernel-checked algebraic
geometry proof. These companions form one reviewed mathematical family,
not independent training examples or a fresh blind role. Root integration
remains the sole authority boundary.
