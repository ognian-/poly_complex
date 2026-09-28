# Theory306 — independent family and deformation review

Advisory skeptical review by the corpus/boundary agent; no reviewed file was
edited and no atlas promotion occurred. `automatic_promotions=0`.

Verdict: the native component intersection and marked-ruler obstruction
arguments are mathematically coherent in their stated scope. No blocking
correction was found. Two wording clarifications below would reduce ambiguity.

## Reviewed byte pins

| Input | SHA256 |
|---|---|
| theory306-family.md | df5fdfd0c6e421745e33e004bee0f154e6eb8cdbbb53d8d9453633350614dd0c |
| theory306-family.json | 34864cb3fb12088ef19d2c918e2f7f8c031fc46fe2bf6aab9d36f8339c5c9433 |
| theory306-deformation.md | 1bc16a3aa200a26d15454c8bcc85f67e330b43cab8c9329502a2fa177aad425c |
| theory306-deformation.json | d35404c4df6fbde6cf0a01fac029467c88bfcb4aa2e5b927e70a601f8b8f17e3 |
| apoly/theory306_family.py | 8123e8faccb6b9a6b158e37c60620cf992ad5dcdc225a26299b30595f2c162ee |
| apoly/test_theory306_family.py | f5c256e319e7d353a9e34873b0da9dcc5b482690a97135ca5365d49ca15ebb0d |
| apoly/theory306_deformation.py | c623f1e364249fd99e3bf74c67867f371ba6d444d4aa48eab0b35773c85ebfc2 |
| apoly/test_theory306_deformation.py | 0b101a0f7e1bfac7893fb82f1aeb233949a947369456bd3f43a9b7bc6c9f414b |
| theory305-family.md | 72796f1a14848f87a0c5c345832168bbc6dd3494100a39d788ec91087f4180fc |

## Component geometry and excess bundle

The inherited invariant-domain proof applies to all eight linear factors:
eliminating the linear equation leaves the same domain D with one free
variable. Their pairwise scheme-theoretic intersection adds both final
coordinates, hence is S. Primality and distinctness give multiplicity one,
and the ambient `(2,2,4)` complete-intersection class inside X is `16h^3`.
This verifies the actual Chow relation rather than just a numerical one.

At a point of Z, write `F=sum f_i g_i`. If all cofactors vanished there,
the differential of F would vanish. Smooth X rules that out, independently
of whether Z is smooth. The unit cofactor permits an invertible change of
regular sequence replacing one f_i by F. Thus Z is regularly embedded in
X, and its normal bundle is indeed the kernel of the surjective ambient
normal map to `O_Z(8)`.

For the cross-intersection, `N_(S/Z_lambda)=O_S(1)`. The map into the
ambient normal of Z_mu has zero q1,q2,H coordinates and **constant**
nonzero coefficient `(lambda-mu)` in the final normal coordinate.
Its image lies in `N_(Z_mu/X)|S`, since the final F cofactor is the product
of seven linear factors and vanishes on S. The image is an ambient direct
summand, so the quotient of that kernel by the image is locally free of
rank two. This pays the excess-intersection hypotheses on singular S.

Clarity suggestion: the draft says this normal coordinate is
`(lambda-mu)*x_(2,3)`. That is the equation restricted to Z_lambda;
the induced normal-bundle map on S has multiplier `(lambda-mu)`, not a
vanishing scalar x_(2,3). The subsequent proof uses the correct subbundle
interpretation, so this is wording, not a changed intersection result.

The normal and excess Chern polynomials yield respectively `c3=-124` and
`c2=20`. Multiplying by the degree 16 gives `-1984` and `320`. I checked the
independent consistency tests: summing the four-component Gram gives
`-4096`; eight-component row sums are 256, compatible with `sum Z=16h^3`;
the primitive correction subtracts 32 from every Gram entry. The four
component residual against `C/4` has square `-1728`, and the two-dimensional
old span is nondegenerate, so the rational nonmembership conclusion follows.

For the eight-component lattice, the Gram eigenvalues are 256 and -2304
(multiplicity seven). The relation gives the unique rational coordinates
of h^3, each 1/16; therefore the index is exactly 16, not merely a divisor
of 16. Any seven primitive classes form the scaled A7-dual basis with
Gram `-2304I7+288J7`, whose absolute determinant is `288*2304^6`.
The integral splitting with h^3 follows from `Z_i=2h^3+z_i`, not from a
rational orthogonal projection alone. Ambient saturation remains unproved,
as correctly stated.

## Native deformation and the actual second-order obstruction

For `G=L(X,Y)F` and the displayed S, `SG=0` is an exact polynomial identity.
At a zero, `J=L(p)J0`; differentiating the identity twice along a tangent
v leaves `S(p)D²G(v,v)=0` because both G(p) and Jv vanish. The coefficient
of t² in `G(p+tv+t²w)` is exactly `Jw+r(v)`. Thus the obstruction lies in
the claimed `ker S/im J`, with no missing factor of two.

At the specified stop, the displayed Jacobian has rank two, S has rank one,
and `v=(0,1,1)` spans its kernel. Direct substitution on the straight path
gives `(t²,-t²,t²)` in the first three constraints; the redundant fourth
has quadratic coefficient one. Pairing with `(3,1,2,0)` gives four and
annihilates the full Jacobian. Consequently no C2 solution curve with that
nonzero initial velocity exists: its half-acceleration would supply w.
The statement does not improperly rule out every flat-velocity path merely
from the finite-jet obstruction; isolation is inherited separately.

Projection to the first three coordinates identifies `ker S` with R3,
so the redundant relation does not manufacture a new obstruction class.
The degree-two cohomology is zero, not a new hidden geometric invariant.
Likewise `W=Q^tQ+(I-P)` is positive definite: on im L the first term is
positive and on its orthogonal complement the second is identity.
`L^t W L=I` proves the metric transport. Unit weights need not be preserved.

Clarity suggestion: "constraint Hessian has a zero mode" should read
"least-squares constraint-energy Hessian has a zero mode" if that is the
intended Hessian. Individual constraint Hessians are different matrices.
The formulas and executable client use the correct `J^tWJ` object.

## Exact checks and honest execution notes

Five family tests and seven deformation tests pass in the audited Python
environment. Successful commands used absolute test-file paths; the
deformation run additionally set
`PYTHONPATH=/home/ogi-agent/github/poly_complex:/home/ogi-agent/github/poly_complex/apoly`.
The runner was `/home/ogi-agent/.local/bin/glibc-local-run` with interpreter
`/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python`.

Two preliminary invocation errors were environmental: the wrapper did not
retain the expected import working directory, then the package root was
missing for `apoly.theory300_native`. No mathematical test failed. Correcting
the explicit paths yielded the 5+7 passes above. These checks cover exact
arithmetic and guards, not machine proofs of regular embeddings or geometry.
