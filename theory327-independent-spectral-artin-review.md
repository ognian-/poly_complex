# Theory327 independent review — spectral, trace, and Artin receivers

Fresh cross-assigned review after the Hodge/relative packet froze. Advisory
only; `automatic_promotions=0`. I read the three full new proofs, their two
implementations and exact test suites, the inherited Theory326 spectral
domain/energy inputs, and the primary-source passages listed below. I did
not edit those artifacts or the source mirror. This review concentrates on
infinite-domain and variance/shift claims, not agreement of finite ranks.

## 1. Pinned reviewed artifacts

| Artifact | SHA256 |
|---|---|
| `theory327-spectral.md` | `1367739e20fd1658b0d855f74021439fb8da311614e2d5700f0f15805b18e736` |
| `theory327-trace.md` | `19af39444c6dc63f9dbbc0c882d8464cb38f75285dae901c1f4dddae6a3d5b58` |
| `theory327-artin-tower.md` | `97aa6aee9f222d4c3d21899e6358491bfe4c66816ed8ce8baf1c7543b09065d4` |
| `apoly/history/theory327_spectral-v1.py` (initial reviewed bytes, preserved) | `63facdc20bdb92edf31dc3d8639d97f41e9732a9b4b83f83971411be280e57c1` |
| `apoly/theory327_spectral.py` (current corrected binding) | `df0deaf8dc0f6fd93e983e0cb67c33d775d2a551e51bd7e20d2d6162a95d93b2` |
| `apoly/test_theory327_spectral.py` (current) | `11e5b3b35c40ede70f4cf25101fef279fddc0e953b59cef5df85e8c961a1d8e1` |
| `theory327-spectral-evidence-v2.json` | `a40d164353cdde38fff7d234582218716fee151db2788873dd5b573c284e4cff` |
| `theory327-spectral-correction.json` | `a7646304a1f14b841d01eca9059ea09885cb6bb4617f16197048502bcc2924b2` |
| `apoly/theory327_artin.py` | `5121897a6d92328edd63349c3dfa90a730737d77ea80ec9642a81f7f36c23062` |

Verdict: the scoped analytic and derived claims survive this review. I found
no further mathematical correction required after the root's explicit
literal-annulus binding correction reviewed in Section7. They are not formal analytic
proofs or standing benchmark discharges, and the explicit guards below are
essential to that verdict.

## 2. Spectral cluster jets and internal gap

The bounded perturbations into L2 suffice for the common selfadjoint domain;
they need not preserve the operator domain. Resolvent differentiation is
legitimate on a local contour separating the rank-two cluster from its
exterior spectrum. Internal multiplicities do not invalidate it. The mixed
Hessian's exterior denominators are at least gamma; bounded operators and
finite-rank P give absolute convergence by Hilbert–Schmidt Cauchy–Schwarz.
Replacing both directional perturbations by their real linear combination
proves negative semidefiniteness of the full Hessian, not a sign for every
off-diagonal entry.

I reconstructed the second projector blocks from differentiated
`P^2=P` and `[H,P]=0`. The negative P/P block, positive Q/Q block and the
Sylvester off-diagonal formula have the displayed signs. The total HS bound
16 is conservative: the diagonal contribution is at most 8 times
`||Z||||W||/gamma^2`, and the paired off-diagonal contribution is at most
another 8. No hidden internal spectral denominator is introduced.

For the avoided crossing, the Q0 block is positive at every relevant low
spectral parameter because it is at least `Delta-2|e|`, where Delta is the
**uncoupled** exterior gap. Schur inertia therefore supplies both compressed
eigenvalue lower bounds with the same delta correction. The internal-gap
estimate subtracts it only once, using the lower bound for lambda2 and the
Ritz upper bound for lambda1. The overlap estimate uses actual ground-state
excited masses relative to scalar trials, not a Ritz matrix as the spectrum.
Its uniformity uses the whole a-window's variance and mean bounds.

The floor `|e|>=1/8` is indispensable for the displayed positive uniform
gap. At floor zero the exact uncoupled crossing remains available, and the
port returns zero. Failure of the Schur estimate outside its certified box
is not a closing-gap theorem. The separate positivity-improving argument
gives only qualitative ground simplicity at fixed nonzero coupling, not
the implemented numerical constant.

## 3. Cubic correction on the infinite domain

The coercive linearization acts on the actual operator domain. Its added
vector-cubic derivative is a bounded positive semidefinite multiplication.
The estimate `C=3/delta` follows from energy, not sampled eigenvalues:

`||u'||_2^2 <= ||g||_2 ||u||_2+(|b|+|e|)||u||_2^2
             <=9||g||_2^2/delta^2`.

Both components vanish at zero, giving the Euclidean-vector infinity bound.
The inverse is consequently defined on every L-infinity right-hand side
through its L2 realization and maps into the actual domain. The fixed-point
map, not the unbounded differential operator itself, is defined on the
whole complete norm ball.

I checked the vector nonlinearity expansion and its whole-ball bound:
the two quadratic pieces contribute `3*kappa*(a+b)` and the cubic piece
is bounded by `(a^2+ab+b^2)<=1.5*R*(a+b)` for a,b<=R. The correction
bound and iteration error are therefore for an actual-domain semilinear
solution. They do not imply global uniqueness or a Kähler–Einstein metric.
The source's invariant H5/H3 geometric norms and constants remain separate.

## 4. Equivariant noncyclic logarithmic receiver

The left deck action commutes with the right-translation cellular bonds;
this genuinely changes the receiver from the old noncommuting diagonal
action. The pulled-back local system has full-cover holonomies rx^n,ry^n,
so the twist is geometrically compatible with the cover. The commuting
normal coordinate operators yield the claimed degree Laplacians.

For the gapped branch, the derivative estimates prove the quadrature rate
on centered cells. A coefficient family approaching criticality must retain
the displayed delta-dependent bound; weak spectral convergence alone is
not used to justify a logarithmic limit.

For the critical branch I independently checked the radial estimates and
shell accounting. Noncentral squares have distance at least k/(2n) and
variation at most 10/k. At most 8k cells per shell give the stated
`40/n+40/n^2` term. For n>=5 the central square and containing radius-1/n
disk lie in the region where `-log(16rho^2)` is nonnegative; integrating
that majorant gives the displayed `pi/n^2*(2log n-log16+1)` bound. Thus
the singular logarithm is controlled, not simply omitted.

The reduced finite determinant is normalized by n^2, not n^2-1. Its finite
kernel has positive normalized trace while the diffuse single Fourier zero
has trace zero. The ordinary finite determinant is zero at criticality and
cannot satisfy the reduced convergence assertion. The cofactor identity is
valid for the connected torus Laplacian, including its parallel edges at
n=2 and the separately handled empty nonzero product at n=1. No building,
rigidity, solid exchange or perfectoid conclusion is obtained.

## 5. Artin variance, shifts, and actual limit exchange

The fixed Koszul complex has `K^{-r}`. Complementing the oriented 2b
cochain indices gives `K[-2b]`; the perverse [b] shift makes `C=K[-b]`.
Hence Tor r belongs to perverse degree `b-r` and ordinary degree `2b-r`.
The limiting module M is in perverse degree **+b**, while the pullback
colimit is in degree **-b**. These endpoints must not be exchanged.

The native S_n local system is the regular representation of the actual
multiplication cover. Its quotient sends a sheet basis vector to its
reduced sheet, which is trace/fibre-sum, not replication. Projection-formula
comparison and cellular naturality therefore supply strict variance-correct
derived bonds. The explicit positive-Tor representatives are killed by
the quotient because `ell*m-1>=m`; Tor0 survives as a transverse quotient.
The field/transverse-linear cycle section is correctly not promoted to an
S_n-linear splitting. For b>0,m>1, x1 kills its H0 class but does not kill
the chosen representative1 in the finite-free degree-zero term.

The inverse-limit exchange has a sufficient native hypothesis: **one fixed
bounded finite-free complex** C over S. The quotient tower is degreewise
surjective, its ideals are cofinal with maximal-ideal powers, and C's finite
sums/differential commute with the limit. Equivalently the perfect tensor
functor is dualizable and preserves derived limits. This does not depend
on inferring a theorem from finite-dimensional rank growth. The independent
cohomological route has zero positive-Tor images and a surjective surviving
system, so no lim1 was silently discarded.

Pullback multiplies ordinary H^j by ell^j and replicates transverse component
functions; trace multiplies complementary degree by ell^(2b-j) and sums
components. Their Poincaré transpose relation fixes both variance and shift.
Dualizing the discrete locally constant function colimit gives the compact
completed group-ring inverse limit; conversely the **continuous** dual of
that compact limit returns the discrete functions. No arbitrary algebraic
dual/continuous dual identification or ordinary-to-solid product embedding
is used. The D(S) perfect-complex exchange is distinct from Theory271's
solid receiver and from unprovided ComparisonNerve/perfectoid realization.

## 6. Source and execution receipts

I read the complete mirrored `MASTER/PERTURB.tex` of `2609.32655v1`;
SHA256 `199e005a4832af47e5f2b6fdeef6bf9b6ed21ae4c5a6996620cc2d32cafda74d`.
Its Banach theorem's receiver and ball hypotheses are intact in the review;
the computer-assisted KE data were not independently audited.

I read `2609.35404v1` metadata and `source/main.tex` lines438–650 and
683–767: coefficient conventions, trace/pullback duality, completed group
algebra, `lem:finite-level`, `lem:FM-finiteness`, and `lem:tower-vanishing`.
Raw SHA256 `81028ad89623c6eaf9038fa93f10d1b384a2808b507579e0bf6aca94c6d1157d`;
archive `b8c5104619371758c5200ea330905842429f71bea96f44b74cffcbef1994b14a`.
The mirror directory omits the v1 suffix; its metadata pins v1. General
étale finiteness and universal vanishing remain source-scoped. The native
coordinate proof supplies the narrower comparison reviewed here.

Fresh relevant executions: `python apoly/test_theory327_spectral.py -v`
initially passed 11 tests; `python apoly/test_theory327_artin.py -v` passed 5 tests.
These are exact companions, not analytic verification. No old suite was
replayed or mirror artifact written. No concrete correction was requested.
Main-agent promotion, source normalization boundaries, and broad hard-gate
status remain outside this advisory review's authority.

## 7. Root correction received during review: literal annulus binding

After the initial mathematics review, the root identified and corrected an
operational omission: the requested positive coupling floor previously
certified an annulus without rejecting a supplied **current operator point**
outside that annulus. The analytic annular theorem and its formulas were
unchanged. The original code/test bytes and original evidence are preserved;
the correction receipt and new evidence version are separately pinned above.

I inspected the new guard: after prior native request validation and the
floor/radius check, `abs(F(req["coupling"])) < e0` rejects. Thus both signs
of coupling use the correct magnitude, the actual input point must belong
to the certified annulus, and a zero floor still returns no positive uniform
internal-gap certificate. This is a real guard correction, not retrospective
proof authority for an earlier outside-annulus packet.

I read the new hostile test and current v2 receipt's file/packet bindings,
and reran the current spectral suite: **12 tests pass**. The unchanged Artin
suite remains at 5 passing tests. Current proof documents retain their
initial hashes, while current spectral code/tests and v2 receipt have the
new hashes above. No further correction was needed in this review. The
earlier historical execution is retained as an execution receipt, not the
current runtime's final validation.
