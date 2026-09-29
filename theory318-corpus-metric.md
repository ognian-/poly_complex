# Theory318 — exact-source metric intake and guarded method transfer

Fresh source/attacker packet after blindness. The agent's blind packet was
frozen at SHA-256 `6b42dcd61f1229b47fc0fded79f128c9b4c76409313c1ee62767933885119637`;
source intake was released only after the separate strict four-client
packet `theory318-blind-rdic.md` was frozen at
`49fa96433ebc380926d3532648dde98ab914037850ed6949eca328c0db49f001`.
Baseline `bd5b584933c11071ea4db19db7654c45ce461434`.
`automatic_promotions=0`; this is advisory, not an atlas promotion.

Read-only pinned source:
`../poly-assist/sources/arxiv/2609.22077v1/source/paperThomson__2_.tex`,
SHA-256 `d4bc3e53c12f0163e220e91bfc78ff8c9153d4d9f4ef6b0169a03d2adc636414`.
The mathematical sections below were read directly, not through the derived
summary. No mirror file was changed, redownloaded or managed. The source's
companion executable/Lean repository is not in this mirror and was not
retrieved or run; source-reported formal authority remains source-reported.

## 1. Degree-twelve minorants are only the first inequality

Source anchors `eq:phi`, `eq:hermite`, `lem:minorant` (lines 822--946).
For fixed exponent s>=0 and distinct interior antiprism nodes A,B,C,D,
the normalized potential is `((2-2t)^(-s/2)-1)/s`, with logarithmic limit
`-log(2-2t)/2`. The degree-at-most-12 interpolant matches five derivatives
of orders 0 through 4 at -1 and value/first derivative at each of the four
nodes. These are 13 conditions. A kernel polynomial would have 13 zeros
with multiplicity and degree at most 12, proving uniqueness.

The order-13 remainder has factors `(t+1)^5 prod_alpha(t-alpha)^2` and
a positive derivative. Therefore the potential dominates the interpolant
on [-1,1), strictly away from {-1,A,B,C,D}. This establishes a pairwise
minorant and its equality set, not the global configuration minimum.
Collision/infinite-energy handling and chordal rather than geodesic distance
remain part of the receiver. No such derivative-sign interpolation is used
or claimed for the ruler: its energy is already polynomial and has an exact
quotient SOS instead.

## 2. Three-point positivity has an actual spherical realization

Anchors `lem:moment`, `eq:counting`, `prop:certificate` (lines 952--1046).
The recurrence starts Q0=1,Q1=t-uv and uses
`Qk=2(t-uv)Q(k-1)-(1-u^2)(1-v^2)Q(k-2)`. For a fixed base vertex x,
choose an orthonormal frame of its real two-dimensional orthogonal plane
and write projected vertices as complex numbers zeta_y. Then Qk is the
real inner product of the real/imaginary parts of `zeta_y^k,zeta_z^k`.
Summing the unsymmetrized matrices over y,z gives two outer products;
relabeling all ordered triples justifies symmetrization. Hence the actual
configuration moment matrices are PSD. Repeated indices are retained.

The certificate combines their trace pairings with symmetrized polynomial
squares weighted by 1 or 1-u^2. The correction terms in Rk restore repeated
indices: distinct-triple summation gives `Psi Rk=6 Mk`. Each pair contributes
36 times among three positions of 336 distinct ordered triples, yielding
`12(E_H-e)` as the nonnegative certificate sum.

Transfer guard: one must supply a target realization of any proposed
moment matrices and the exact counting identity. Merely naming a Gram
matrix or observing scalar nonnegativity does not import this sphere
three-point theorem. The ruler receiver supplies no point configuration
with these Qk moments; this mechanism is deliberately deferred there.

## 3. Exact repair, dependent rows, and positivity reserve

Anchors `eq:target-dependencies`, `eq:coulomb-correction-bounds`, `lem:pd`
(lines 1234--1363). Logarithmic identities are checked componentwise in
`1,log2,log dA,log dC,log dD` over Q(sqrt2,sqrt58); no independence of the
logs is required. This is a useful coefficient-versus-transcendental guard.

The Coulomb coefficient map has 102 rows and 192 coefficient coordinates.
Two exact row dependencies express value and family-derivative vanishing;
a third row is identically zero. Removing these gives a selected 99x99
matrix M. The certified estimates are

    ||I-C0 M||_infinity <= 1/2,
    ||C0||_infinity <= 2^16, ||r||_infinity <= 2^-55.

The first estimate proves invertibility; the exact correction is
`z=M^-1 r`, with norm at most 2^-38. Restoring omitted rows uses both
dependencies and the crucial guard a1!=1/3. Positivity of all nine blocks
is checked throughout the whole correction box, not merely at the original
approximation. Rational preconditioners P prove positivity from
`||PBP^t-I||_infinity<1/2`, with outward dyadic arithmetic. A coefficient
residual by itself is neither a proof of an identity nor a positivity bound.

Native transfer in `theory318-ruler.md`: the exact binary-quadratic
coefficient map has explicit right inverse, so no approximate inverse or
dependent-row assumption is needed. The checker computes and repairs every
coefficient error and proves `B >= (mu-eta)I` from exact Sylvester checks
and a correction row-norm eta<mu. Example retained reserve is 999/500.
This is a strict receiver-local implementation of repair plus margin;
it is not a call to the source's 99x99 producer. Reopening conditions:
changed polynomial support, target coefficient ring, noninjective Gram
coordinates, or newly dependent rows require a new correction contract.

## 4. Equality is a reconstruction problem, not just a zero certificate

Anchors `prop:moment-unique`, `prop:gram-unique`, `cap:coulomb`
(lines 1048--1163,1199--1231). The logarithmic route uses a one-dimensional
kernel of the zeroth moment block. Zeroth-coordinate normalization fixes
all vertex moment vectors; the four-node Vandermonde system gives neighbor
counts 2,1,2,2. Positive definite square terms forbid three of the A,A,*
triangles, forcing two four-cycles with B diagonals. Their Gram matrices
reconstruct actual squares, and zero centroid plus cross-node restrictions
fixes the relative pi/4 twist. This is much stronger than permitted edge
labels or a bound with an unexamined equality set.

The Coulomb route instead requires all 64 possible triple Gram determinants
nonzero. For a fourth vertex, its three inner products b must satisfy
`b^t G^-1 b=1`; clearing det G gives the explicit extension polynomial.
The source data classify 4096 cases as 105 realized candidate extensions
and 3991 separated nonzeros. Invertibility gives an actual orthogonal map
and the eight distinct images exhaust the candidate. We did not rerun that
finite table; these numbers and the table's validity are source-scoped.

Native transfer: repaired jet positivity fixes exactly one transverse
correction; the universal local energy bound and the actual two linear
circle constraints force p=(1,0,1), then reconstruct both marked points,
their separation and positive circle radii. Native equality is tested
directly, not inferred from the source's moment or Gram tables.

## 5. Transverse rigidity and the completely-monotone hostile

Anchors `lem:rigidity`, `eq:slice`, `eq:linear-loss`, `eq:tail-hessian`
(lines 1400--1686). At the packing antiprism the 16 contact differentials
have precisely the three rotation directions in their common kernel and
a strictly positive stress. Fourier-mode calculation proves the kernel,
rather than assuming it from symmetry. On a 13-dimensional rotation-free
slice the linear forms span the dual; their positive dependence forces a
negative minimum in every nonzero direction. Compactness gives linear
distance loss. The packing uniqueness theorem localizes every global
minimizer; energy sublevels shrink this to an O(1/s) neighborhood. Only
then does a uniform Hessian bound prove strict convexity there and promote
the stationary antiprism to the unique global minimizer for large s.
Source dependence on the packing/uniqueness theorem is retained.

Native comparison: the ruler's zero mode is NOT a symmetry orbit; its
second-order obstruction is nonzero. Quotienting it away as a rotation
would discard the entire quartic phenomenon. We prove a native all-points
local modulus by the exact identity (2), not by asserting the sphere's
packing localization. The second stop (-1,0,-1) explicitly forbids the
positive global quartic bound around p.

The CM hostile is especially informative (`prop:cm-counterexample`,
`lem:cm-variation`, `lem:cm-slow`, `lem:cm-fast`, lines 1690--1976).
For n=10000, a*=5/18, d*=13/9, the source sets

    g(t)=1/(n+t), h(t)=(d*/t)^n,
    lambda=-G_g'(a*)/G_h'(a*), f=g+lambda h.

Exact inequalities give lambda>0 and strict complete monotonicity.
Family strict convexity makes a* the unique antiprism family minimum.
But the explicit eight-point deformation has first derivative zero and
second derivative 4Q(f)<0. In detail, for L=G'(a*) and S=Q+L, the bounds
`n^3 S(g)<-4`, `|n^3 L(g)|<22`, `|S(h)/L(h)|<1/10` imply negativity.
One perturbed configuration then beats EVERY antiprism. The source does
not identify the new global minimizer. Positivity of the potential or
all its signed derivatives does not imply stability in transverse shape
directions. Native hostile: at (2,0,1), the X=2,Y=0 family has a strict
local s-minimum while the full gradient is (14,2,0), preventing the weaker
family-stationarity shortcut before even reaching a Hessian test.

## 6. Precise source formal scope and bounded outcome

Anchors `rem:all s`, `subsec:lean-source`, lines 1659--1686,2258--2270.
The paper reports kernel-checked proofs for logarithmic energy, Coulomb
energy, eventual sufficiently-large Riesz exponents, and the first CM
counterexample. `Showcase.lean` has four intentional sorry placeholders;
the proof entry point is `Showcase_WithProofs.lean`, with dependencies
reported as propext, Classical.choice, Quot.sound. For the first two
theorems Lean reportedly checks the finite certificates rather than
assuming Python output. The companion all-s>=0 computer-assisted extension
is explicitly not included in that completed Lean scope. The four other
CM variations are not the displayed formalized example.

This campaign has read these source claims, not independently rebuilt the
source proof repository. Its own Theory318Metric Lean file is separately
checked and covers only the native quartic jet algebra. Transferred:
exact repair with a retained margin, equality reconstruction, independent
transverse controls and local/global authority separation. Deferred:
sphere-specific three-point kernels, degree-12 minorants, packing
localization and any universal ruler solver. Those are genuinely missing
receiver constructions, not unsuccessful bounded searches proving absence.
