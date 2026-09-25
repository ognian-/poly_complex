# Theory269 — independent upper-unbounded solid review

Advisory independent review of `theory269-solid.md`, SHA-256
`bf808ab7366176ada0f4112433919fc5b4b13959c55d3fe4ca0426eadd2bc456`.
The blind packet was frozen before source intake. This reviewer freshly
read the full 163-line mirrored `general_solid.tex`, pinned at
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`,
and inspected the inherited proofs only where they supply necessary inputs.
No corpus mutation, source-math edit, or authoritative atlas/grammar edit
was made. `automatic_promotions = 0`.

## Verdict

No mathematical correction required. The lower-escape criterion, exact
Roos obstruction, growing nilpotent family, and persistent-block hostile
are valid under the recorded fixed-receiver/source guards. These are
distinct statements: no arbitrary product-exchange theorem, explicit
nonzero outer defect, or perfectoid realization follows.

## Lower-escaping sums, products, and the two-sided guard

For every r, lower escape permits removal of one finite initial head with
all tail terms in cohomological degrees at least r. Filtered-colimit
exactness puts the tail coproduct there; closure of the nonnegative part
under limits puts the tail product there. The finite head comparison is
an equivalence. Thus the cone of the canonical full comparison belongs
to degrees at least r-1 for every r. Separation of the standard t-structure
annihilates that cone. This is object-level reasoning; no use of Gamma's
conservativity or of product preservation by iota occurs.

Tensor preserves coproducts, so applying this separately to N_k and LN_k
gives the canonical product comparison. The two guards are essential as
stated. For the supplied C[-k], they follow from its degree k and the
specific bound `E[-k] in [k-1,k+1]`. The bound on E follows from its actual
three-term Roos model and source t-exact products. It is not a uniform
Tor-amplitude theorem for tensoring arbitrary objects with E. The source
compact-coefficient/common-upper-bound lemma is not applied to this new
positive-growing family.

## Roos orientation and the actual induced shift

For the product comparison beta:LP->Q, its shifted-bond naturality square
induces s_F on the stable cofiber F. Taking vertical cofibers of the two
Roos fiber sequences gives `O -> F --(1-s_F)--> F`, hence the claimed fiber
formula. The long exact cohomology sequence places the cokernel in degree
q-1 and the kernel in degree q, exactly as written. Nondegeneracy justifies
the cohomological equivalence test.

The E-local/t-invertible claims retain their maps: E-local objects are
closed under limits, and every dualizable K_n carries beta to its canonical
equivalence. Therefore K_n tensor F vanishes. This does not turn a nonzero
F into a nonzero O: the induced endomorphism `1-s_F` must still fail to be
invertible. The formula is not an implementation of an arbitrary solid
object decision procedure.

## Growing nilpotence, derived limits, and naturality

Each finite stage is canonically a product of its coordinates, padded by
zeros before their birth. Limits commute with that product. After removing
a finite prefix, coordinate k consists of a constant C[-k] summand with
identity bonds and a U^(k+1)[-k] summand with the actual matrix J_(k+1).
Its Roos shift has the literal power `S_k^(k+1)=0`, so its inverse is the
finite sum through `S_k^k`. This kills the derived limit, including lim1.
The same integer-matrix relation holds after L and D.

Canonical projections identify the surviving limit with the positive-shift
C family, so alpha is the already proved comparison, not an unnamed
isomorphism between equal-looking objects. Every stage still contains a
nonzero V summand. For each proposed uniform exponent N, coordinate k=N
has a nonzero J_(N+1)^N, proving that the disappearance has no global
nilpotence bound. A product map may use a separate finite formula in each
coordinate; no infinite geometric-series convergence is assumed.

Replacing one block's bonds by identities retains that actual U coordinate
and its nonzero V defect. Finite exactness keeps alpha invertible, while
theta fails. All t-power reductions kill V, so even the full reduction
family cannot decide that failure. Nonzeroness of V is inherited from a
failed image under Gamma; this direction does not need conservativity.

## Validation and remaining debt

The reviewer ran `python -m unittest test_theory269_solid.py -v` in `apoly`:
all 11 tests passed. Code inspection confirms exact rational arithmetic,
both inverse orientations, the identity-bond hostile on periodic rather
than terminally truncated time, and explicit rejection of unsupported
family inference. The finite arithmetic validates its stated finite
shadows only; the all-index conclusions rest on the arguments above.

The strongest residual is an explicit native F with noninvertible induced
`1-s_F`, or a genuinely broader independently proved vanishing guard.
Failure of the old upper-bound test alone proves neither. All standing
condensed-perfectoid hard obligations remain open; this packet supplies
review evidence, not automatic promotion or Lean verification.
