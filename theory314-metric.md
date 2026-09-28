# Theory314 — exact integral boundary energy is a quadratic quasipolynomial

This extends the named Theory313 positive integral pencil, not arbitrary
quadratic integer programming. Keep the same physical lattice Z^3 and

    A = [[48,-16,16],[-16,20,-10],[16,-10,25]],
    G = [[8,-4,2],[-4,4,-2],[2,-2,3]].

For a primitive integral covector b define

    E_b(n) = min { x^t A x : x in Z^3, b^t x=n }.

We construct the entire function, with every minimizer, for four actual
ports b=(4,-2,1), e1, e2 and e3. The coefficient is Z for states/boundaries;
continuous minimizers and corrections live in Q. No CW realization is used.

## 1. Uniform reduction, not extrapolation

Put v=A^-1 b/(b^t A^-1 b) and alpha=1/(b^t A^-1 b). Then b^t v=1 and

    x^t A x = alpha n^2 + (x-nv)^t A(x-nv)

on the boundary fibre. Cross terms vanish because Av=alpha b. Let p be the
smallest positive integer with pv integral. Translation by pv is a bijection
between the integer fibres for n and n+p, preserving the correction term.
Thus

    E_b(n) = alpha n^2 + c_b(n mod p).                 (1)

Strict positivity implies c_b(n)=0 exactly when nv is integral. Consequently
the correction's minimal positive period is p: any period sends the zero at
0 to another zero, forcing divisibility by p. This gives a general proof of
the periodicity, not a pattern guessed from sample boundaries.

For the coupled port,

    v=(15,-11,-6)/76, alpha=50/19, p=76.

The old boundary-one result is E(1)=25; the correction is425/19. At boundary
76 the correction is zero and the unique minimizer is(15,-11,-6). Negative
boundaries have negated minimizers and the same energy. The integer optimum
therefore has arithmetic structure invisible in the continuous response.

## 2. Completeness of every residue computation

All four chosen ports have a coordinate b_k=+/-1. Solve the boundary equation
for x_k; the two other integer coordinates y parameterize the WHOLE fibre.
Let B be the resulting integral basis of ker(b^t) and H=B^t A B. On that
fibre the correction is

    (y-y_star)^t H(y-y_star).

Rounding each coordinate of y_star to a nearest integer gives an upper bound

    U=trace(H)/4 + |H_12|/2.

For a positive two-by-two H, lambda_min(H)>=det(H)/trace(H)=L>0. Any
minimizer lies within Euclidean radius sqrt(U/L) of y_star. Enumerating the
integer coordinates in the enclosing certified square is therefore complete.
The implementation uses exact fractions and an integer square-root bound.
It enumerates only p residue fibres and translates all other answers by pv.
All ties, rather than one preferred minimizer, are retained.

For the coupled port H=[[320,-144],[-144,80]], U=172 and L=304/25.
This is a proof-bounded enumeration, not an unproved finite-box search.

## 3. Port choice changes arithmetic without changing visible mode count

| Integral covector | Continuous minimizer v | Exact correction period |
|---|---|---|
| (4,-2,1) | (15,-11,-6)/76 |76|
| e1 | (1,3/5,-2/5) |5|
| e2 | (15/59,1,14/59) |59|
| e3 | (-5/22,7/22,1) |22|

Each port sees three spectral modes of the SAME mass-self-adjoint operator:
its exact response b^t(A-zG)^-1 b has a cubic reduced denominator. Yet the
four integer correction periods differ. Spectral visibility count alone
does not determine integral reconstruction or optimal energy. Actual response
functions also differ; this is not an isospectral-port counterexample.

The inherited staged Schur calculations remain valid on their legal pivot
domains, with an order failure at z=10 that is not a full spectral pole.
No new staged-domain theorem is inferred from (1). The same embedded
nonsplit Z/4 lattice is retained; its abstract order4 does not predict the
new periods76,5,59,22. The energy metric and boundary covector both matter.

## 4. Authority and intended execution

`apoly/theory314_metric.py` supplies exact finite residue certificates and
the all-integer constructor `minimum`. The proof above supplies its unbounded
boundary quantifier. Tests inspect every residue witness, period translations,
negative symmetry, large integer boundaries and noninteger/Boolean hostiles.
No source theorem is needed for the finite argument; the predecessor pencil
is an actual input, not a replay target. This is not a generic integer
optimizer, optimal port-selection algorithm or geometric realization theorem.

The prospective operational question was frozen before implementation in
`theory314-prospective-question.json`. Its two-stage adapter must retain
the boundary, port, physical lattice and receiver; a response-only output
cannot be cast into the complete integer-fibre certificate.

The active computation receipt is `theory314-metric-v2.json`; the early v1
receipt is retained. Version2 removes an unnecessary bounded float division
from the integer coordinate reconstruction; mathematical values are unchanged.
