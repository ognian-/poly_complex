# Theory281 Hodge — independent chamber, period and current review

Advisory independent review by the solid-lane author. Verdict: accept the
guarded chamber/current basis and corner-intersection reduction together
with `theory281-hodge-clarification.md`, pending main adjudication.
`automatic_promotions=0`. No value of the two remaining intersection
numbers, product trace, or Chow class was established by this review.

## Actual cycle and orientation

The defining positive level set is a compact smooth four-manifold with
corners. On every nonempty coordinate face its restricted defining
gradient is nonzero: a positive coordinate remains on level one, and its
derivative is positive. Thus no singular chamber locus is hidden at an
axis or corner. The prescribed phases give `a^2=-A^2` and
`(b^4-d^4)^2=-(B^4+D^4)^2`, so the entire chamber maps into the actual X.
The orientation specified by `dB dD dQ dH` for A>0 extends as an
orientation of the positive level hypersurface, even though those four
coordinates are not regular coordinates at A=0.

Each of the five closing automorphisms fixes its own coordinate-zero
facet pointwise. Applying the product of differences to the boundary
therefore kills every facet as a parametrized chain, with its induced
orientation. Corner intersections do not create an additional boundary.
An equivariant finite triangulation of these compact semialgebraic sets
exists; no triangulation matrix is pretended to have been executed.

The full diagonal phase group has 4,096 elements, and its actual K
stabilizer has 512. The inherited inverse-stability of e is essential:
Poincare duality sends `g_* Gamma` to `(g^-1)^*PD(Gamma)`. Thus the
same rational group-algebra projector in homology gives the inherited
compact-support e-summand, rather than its wrong-variance replacement.
Commutation with the q rotation is literal for these diagonal maps.

## Direct period reconstruction

The smoothness of X makes the residue form globally regular; the a-chart
formula is merely a coordinate expression. Its determinant character,
including the sign of the a flip, is exactly
`4A+rB+sD+jQ+kH`. For the two stated modes, the stabilizer congruence
reduces this to `4(B+D)=0 mod 8`. Tau acts by -1; rho_q acts by i and
-i. These are eigenforms on the actual variety, not just abstract labels.

The Jacobian sign is worth making explicit. After `x=B^4,y=D^4`, use
`v=x/(x+y)` BEFORE `z=(x+y)^2` in the coordinate orientation. Then

`B=z^(1/8)v^(1/4), D=z^(1/8)(1-v)^(1/4)`

has positive `(v,z)` Jacobian `BD/[32 z v(1-v)]`. With
`Q=w^(1/8), H=u^(1/8)`, multiplication by the monomial and `1/(2iA)`
gives the positive real density times `1/(4096 i)`:

`z^((r+s)/8-1) v^(r/4-1)(1-v)^(s/4-1)`
`* w^(j/8-1) u^(k/8-1) (1-z-w-u)^(-1/2)`.

The v integral is the printed beta integral. The remaining simplex has
four positive Dirichlet parameters, with denominator arguments 7/4 and
9/4 for the two modes. This independently recovers both the coefficient
and its sign. All boundary exponents exceed -1, justifying integrability.
Changing to the coordinate order `(z,v,w,u)` without its minus sign would
be wrong; the published formula agrees with the positive order above.

The five closing factors multiply to 8 for each mode. Exact character
sums over the projected chain likewise give `(8,8i)` and `(8,-8i)`.
Thus the determinant normalized by the two nonzero chamber integrals is
`-128i`, equivalently `-2i P_+ P_-` in the author's notation. Positivity
of the real gamma factors proves nonvanishing; no numerical approximation
is needed. With the inherited rank-two eH^4 input, this proves both the
form basis and independence of the two rational compact cycles.

## Currents, integrality and remaining trace

On a real eight-manifold, integration over a compact four-cycle is a
compactly supported current of degree four, acting on degree-four forms.
Its differential is zero by the chain boundary calculation. Poincare
duality therefore gives actual compact-support cohomology classes in the
correct e-summand; their rational structure comes from the rational chains,
not the transcendental periods. Existence of smooth representatives by
current regularization does not amount to having executed one.

The intersection of the integral Borel--Moore class of K with a compact
integral four-cycle is an integer on this oriented X. Because cl(K) is
e-invariant and e is adjoint under the pairing, the rational projector
coefficients disappear in these particular pairings. The same argument
applies after rho_q because it commutes with e. Hence both n_j are indeed
integers in the specified Betti normalization, without claiming the
projected cycles form an integral lattice basis. Ambient residue periods
cannot supply their values.

For every raw or projected chamber, `2(Q+H)-B-D` is even. The phase of
`k=(1+i)i^ell` adds an odd eighth-root exponent. Thus the actual equation
`q^2 h^2=kbd` has no solution with both amplitudes nonzero and forces
`QH=BD=0`. On H>0, the two surviving arcs satisfy the printed equations:
on D=0 one has a=+iA, and on B=0 one has a=-iA. Their A value is
`1-H^8` and their surviving eighth power is `H^8(1-H^8)`.
At H=0 the full finite normalization, not a residual equation alone,
forces b=d=0 and yields the actual T arc. The q=0 endpoints and A1
endpoint are retained. These intersections are nontransverse and
positive-dimensional; neither interior point-counting nor a formal
pullback of integration currents evaluates the intersection number.

The product-open trace continues to use the proper map into U and the
finite proper normalization into X, with the inherited degree-four
factor. It gives `Tr_P=4n_j` on legitimate lifts, not a new computed trace.
The smooth tubular primitive formula is correct for closed alpha with
`i^*alpha=d beta`; the homotopy formula supplies
`alpha=d(pi^*beta+K alpha)` near the divisor. This is a conditional recipe,
not a supplied compact primitive or an MHS splitting.

I flagged one omitted projector in the original Section5 wording:
Theory280 proves `eH_c^4(D')=0`, not unprojected vanishing. The author
preserved the frozen proof and added `theory281-hodge-clarification.md`,
which explicitly requires projected representatives and primitives and
identifies the ambiguity as `eH_c^3(D')`. This append-only correction is
included in the review pins and resolves the scope issue.

## Independent finite receipt

The review script imports no author module. It reconstructs coefficients
by a direct group-membership formula, rather than the author's successive
difference/convolution implementation, and uses exact rational arithmetic
in `Q[zeta]/(zeta^4+1)`, with no numerical gamma or complex arithmetic.
It finds 32 raw terms and 2,048 terms in each projected cycle (1,024
coefficients of each sign, magnitude 1/256), proves the four chosen
generators generate all 512 stabilizer elements, checks all 15 chain/facet
cancellations and the anti-eigenrelation, checks both exact period-character
sums, 16,512 corner phase conditions and 12 arc/endpoint identities.

The first frozen review run passed. Script, design and receipt are
`theory281-hodge-review.py`, `theory281-hodge-review-design.json`, and
`theory281-hodge-review.json`. Execution used the absolute audited Python
through `glibc-local-run`, bytecode disabled. Evidence was installed with
`apply_patch`; no author evidence was overwritten. There was no historical
experiment replay, mirror source change, atlas mutation, topology execution,
regularization, U-lift computation, intersection calculation or Chow test.
