# Theory345: named geometric constructors and guarded source interfaces

Baseline: `098a568df5635a33613ebea6368ca7bc76ac10b4`. This is a bounded
receiver-local contribution, not an atlas admission or campaign closure.
`automatic_promotions = 0`. Root performs the sole publication/integration.

The implementation is [apoly/theory345_geometric.py](apoly/theory345_geometric.py);
the executable hostiles are
[tests/test_theory345_geometric.py](tests/test_theory345_geometric.py).
The construction inputs are actual named maps, cycle coordinates on named
varieties, and product forms. No input containing only numerical invariants,
an asserted smoothness flag, a Hodge label, or a purported global theorem
is admitted as a geometric realization.

## Personally read primary-source pins

All sources were read from the read-only mirror
`../poly-assist/sources/arxiv/`. No download, mirror mutation, or derived
corpus summary supplied mathematical authority. The source files and the
archive bytes below are checked by the new slice's tests. Paper identities
and versions are the mirror's pinned metadata; this contribution does not
independently certify the remote arXiv listing.

| Pin | Relevant source personally read | SHA-256 |
| --- | --- | --- |
| [Iwasaki, 2609.39309v1](https://arxiv.org/abs/2609.39309v1), archive | `2609.39309v1/source.tar` | `0758c379b55d1a799c2b28ce571a80e50313c1b1618953f98016de288c0c8fa8` |
| Cox resolution and proof | `source/3general_resolution.tex`, lines1–236; theorem `thm:two-term-resolution-N`, matrix and unramified-locus remarks | `3654a19d234e6c5300f24127023bc90967b16fa96fffd7d45f359a4b7e02b4c0` |
| Minors and conditional class formula | `source/5jumping_loci.tex`, lines45–154; `def:cohomology-jump-loci`, `prop:cohomology-jump-class` and proof | `469f30b53d38d856302e4628573abc8969186b33d565acbbb603f5b489eb41ba` |
| [Fu–Huang–Li, 2609.38801v1](https://arxiv.org/abs/2609.38801v1), archive | `2609.38801v1/source.tar` | `1a1bb0b373c39ac533e4c61ef7a9eb5e3391c30d63b326010e2cddc7c7a60428` |
| Motive specialization and proof | `source/main.tex`, lines2104–2139; `lem: specialization of motives` | `0006aa05519d8d31ac01d454f5716303491296d3d872e959371a1418bf561229` |
| [Fu–Li–Zhang–Zhang, 2609.40238v1](https://arxiv.org/abs/2609.40238v1), archive | `2609.40238v1/source.tar` | `de10bf3915f95fea544feff3a14f04c3d6b8d35e6b0d307bd68e8f784b0f3a9e` |
| Connected component and branch proof/control | `source/main.tex`, lines3170–3254 and3498–3535; `thm:component`, negative-square and polynomial-branch examples | `7d3605f99cc3001f786b2e5b7ad315cb1b2edc534bc20b9da88b0b2095837763` |

Source-scoped observations, not executable global bindings:

- The toric resolution is over an algebraically closed field of arbitrary
  characteristic, for smooth projective toric targets and honest unramified
  maps of the fixed class. It uses the class modulo the field characteristic
  to choose the Euler-cone source bundle. The proof uses the differential,
  not a presumed characteristic-zero Jacobian presentation.
- The source cohomology jumps are minors of an actual relative cohomology
  map. The displayed Porteous expression represents the actual fundamental
  class only with its nonempty, pure expected-codimension hypothesis. A
  numerical expected class cannot manufacture a cycle or a normal family.
- The specialization lemma assumes actual smooth proper spaces over a DVR,
  smooth projective generic and special fibres, and an already supplied
  generic-fibre motive embedding. Its proof specializes algebraic
  correspondences and their split relation through intersection, pullback,
  and pushforward. It does not construct arbitrary Hodge lifts.
- The Kähler component result and its proof retain the component containing
  χ and the relevant subvariety/mixed positivity conditions. A positive top
  intersection alone does not choose that component; even a Kähler class
  need not select a different polynomial's distinguished derivative branch.

The global toric-family theorem, the supersingular irreducible-symplectic
claims and lifting hypotheses elsewhere in the motive paper, and the
general nonlinear Hessian existence theorem are not promoted or implemented
by these finite pilots.

## 1. Cox/Euler conic: characteristic changes the source, not this normal line

Let k have any characteristic and let

`f:P1 -> P2, [s:t] |-> [s²:st:t²]`.

On s≠0, with u=t/s, the map has affine coordinates `(u,u²)` and
derivative `(1,2u)`. On t≠0, v=s/t gives `(v²,v)` and derivative
`(2v,1)`. Thus df is injective at every point, including characteristic
two. These two global chart proofs are stronger than testing k-rational
points. An invertible target transformation G changes neither immersion
nor normal bundle; the native constructor accepts and inverts the actual
3×3 matrix G over Q or the specified prime field, then base-changes to its
algebraic closure.

Here Pic(P2) has rank1 and β=2. Put `F=O(2)^3`. The Euler cone gives

`O -> O ⊕ O(1)^2 -> F`,

with first map `(2,-s,-t)` and second map `(f,∂sf,∂tf)`. The identity
`2f=s∂sf+t∂tf` makes the composite zero; the first map is a subbundle
injection because s,t have no common zero. Its cokernel E is as follows.

If char(k)≠2, the constant2 can be cancelled and `E=O(1)^2`.
In the identity target basis the resulting map is

```
Psi = [2s  0 ]
      [ t  s ]
      [ 0  2t].
```

Its maximal minors are `2s²,4st,2t²`. Their common vanishing locus on
P1 is empty; Ψ is a rank2 subbundle injection everywhere.

If char(k)=2, β̄=0. The quotient of O(1)^2 by the source Euler line
is O(2), so `E=O ⊕ O(2)`. The Jacobian descends through
`(a,b) -> ta-sb`; its descended column is `(0,1,0)`. Thus

```
Psi = [s²  0]
      [st  1]
      [t²  0].
```

Its maximal minors are `s²,0,-t²` (minus equals plus in characteristic
two). They again have no common projective zero. The source degree changes
from `(1,1)` to `(0,2)`, but the locally free rank1 quotient has degree
`3·2-2=4`, hence it is O(4).

There is also an explicit quotient map
`q:F -> O(4)` with row `(t²,-2st,s²)`. It annihilates the displayed
Ψ in both branches. Its entries have no common zero, so it is a
surjection; its rank2 kernel equals the image of Ψ fibrewise. For Gf,
the row is `qG⁻¹`, and the native constructor checks its composition with
the actual transformed Ψ. The transformed maximal minors are related by
the invertible exterior-square matrix ∧²G; its returned inverse recovers
the displayed base minors, preserving the basepoint-free ideal.

Useful independent geometric route: the image is the smooth conic
`x0x2-x1²=0`; its gradient `(x2,-2x1,x0)` never vanishes on it, also
in characteristic two. The Veronese map is an isomorphism onto this conic
(the two charts give inverse local coordinates). The conic is a smooth
Cartier divisor, so its normal line is `O_P2(2)|conic`, whose pullback is
O_P1(4). This route does not infer a splitting from a sample of ranks.

Hostile: in positive characteristic p, the honest Frobenius-precomposed
map `[s^(2p):s^p t^p:t^(2p)]` has all partial derivatives zero. It is not
unramified and is rejected; no normal-bundle conclusion is emitted from
this input. Singular target transformations are also rejected. The written
proof covers arbitrary characteristic; the executable exact-arithmetic
slice supports characteristic0 or primes≤101 as an explicit resource bound.

## 2. Actual determinantal schemes, without a fabricated normal-family binding

The `rank-minors` mode constructs an actual morphism of trivial bundles
`O_A1² -> O_A1^m`, for m=2 or3, from a supplied polynomial matrix over
Q or Fp, with entry degree≤2. It requires generic rank2 and computes every
maximal minor. Over k[z], their monic gcd generates the scheme ideal:
the receiver returns both the quotients of all minors by the gcd and
polynomial Bézout coefficients reconstructing the gcd from those minors.
This is a scheme calculation, retaining multiplicity, not a finite-point
sampling claim. Its nonempty geometric support has pure codimension1;
a unit ideal is the empty scheme. A nonconstant polynomial has geometric
zeros even if it has no prime-field rational zero.

For `diag(1,z)`, the rank-drop scheme is `(z)` and the expected
codimension `(2-1)(2-1)=1` is realized. For the three-row map

```
[1  0]
[0  z]
[0  0],
```

the minor ideal is still `(z)`, but the expected codimension
`(2-1)(3-1)=2` is not realized. This is a genuine excess-dimension
hostile, not an assertion that all determinants have expected dimension.
`diag(1,z²)` retains the double-point scheme, length2.

These maps are not silently identified with a relative normal-bundle
cohomology map. The returned cokernel-dimension jump is merely that of the
supplied bundle matrix. An actual toric family and a verified cohomology
map binding would be new necessary inputs. No fundamental cycle is
automatically emitted, even in the expected-codimension example. The
source-scoped Porteous theorem remains separate from this admitted minor
scheme constructor and from any missing ambient Chow/Chern-class data.

## 3. Constant smooth proper DVR geometry and supplied rational cycles

Use the named DVR `R=k[[pi]]`, k=Q or Fp, generic field k((pi)) and
residue field k. This is an actual equal-characteristic DVR model, not
mixed-characteristic lifting data. Set `Y=P1_R` and `X=Y×_R Y`.
Relative projective lines are smooth and projective over R; their product
is therefore smooth and proper. The generic and special fibres are
actual projective surfaces P1×P1. Their section divisors are
`V={∞}×P1`, `H=P1×{∞}`, and `P=V·H=(∞,∞)`.

Successive projective-bundle formulas give

`CH*(X_w)_Q = Q[V,H]/(V²,H²)`, with `deg(VH)=1`,

for either fibre w. One can see the relations directly by moving a point
on a P1 factor to a distinct point, so two divisors from that same factor
are rationally equivalent and disjoint. The two section fibres meet in
one rational point, proving the mixed degree. The product-cell basis
`1,V,H,P` accounts for all Chow classes in these fibres.

For X×X, another two projective-line factors give the six codimension2
product cycles, in source-first/target-second order:

`1×P, V×V, V×H, H×V, H×H, P×1`.

These are genuine algebraic cycles, with rational coefficients. They
are not arbitrary matrices presented as algebraic correspondences. Every
coordinate extends as the corresponding relative section/product cycle
over R. Its generic-fibre closure intersects the special fibre in exactly
the same named section/product with multiplicity1. Consequently the
specialization coordinate map is the identity on this six-cycle basis.

Composition is calculated as an actual cycle operation. For left
`A×B` and right `C×D`, pullback to X³, intersection in the middle factor,
and pushforward give

`(A×B) o (C×D) = deg(D·A) (C×B)`

when the middle intersection is a zero-cycle; otherwise its pushforward
in the required codimension vanishes. The receiver implements precisely
this product-cycle contraction, not an assumption that cohomology matrices
determine correspondences on an arbitrary variety. Its six-cycle algebra
is complete here by the projective-bundle basis.

The diagonal is the product of the two P1 diagonals, with class

`Delta = P×1 + H×V + V×H + 1×P`.

The four displayed terms are orthogonal idempotents π0,πV,πH,π4:
`V²=H²=0`, `deg(VH)=1` verify each composition. Their sum is the
actual diagonal, not merely its action on a vector space. These give
the four Tate summands of the cellular surface motive, with two middle
Tate summands. Since X=Y², this ambient motive is already in the tensor
subcategory generated by h(Y).

The input projector p and inclusion α/retraction β are rational linear
combinations of the six actual cycles. The receiver requires

`p²=p, alpha p=alpha, p beta=beta, beta alpha=p`.

They specify a split embedding of the supplied summand (X,p) into h(X).
All four cycle identities persist under the explicit specialization map.
The default p is

`p = (1/2)(V+H)×(V+H)`.

Because `deg((V+H)²)=2`, it is idempotent and projects onto the
middle line spanned by V+H. α=β=p supplies the split relation. More
generally α=2p and β=p/2 work. Coefficients remain Q even when
the residue characteristic is2; confusing rational Chow coefficients
with residue-field coefficients would falsely reject this projector.
Non-idempotent cycles, missing split identities and wrong summand
bindings are rejected.

Scope: an actual constant-family specialization of supplied algebraic
projectors and split correspondences, with a named tensor ambient
geometry. This does not produce mixed-characteristic liftings, Hodge
cycle lifts, motives of arbitrary surfaces, or any supersingular
irreducible-symplectic Tate statement. The source's general specialization
lemma is cited as source-scoped motivation and has not become an
unconstrained executable theorem.

## 4. Actual degree-two map, graph, and rational push–pull splitting

Over the same DVR family, construct

`f:([s:t],[u:v]) |-> ([s²:t²],[u:v])`.

On each target first-factor affine chart the algebra is
`R[z,y] -> R[x,y]`, `z -> x²`. The source algebra is
`R[z,y][x]/(x²-z)`, free on1,x. These target charts cover X, so f
is finite flat of degree2, not an unspecified map assigned a degree.
It is branched at0 and∞ for characteristic≠2, and inseparable in
characteristic2. Unramifiedness is false and is unnecessary for this
finite-flat push–pull construction.

In X_source×X_target, the graph is the complete intersection of

`S t² - T s²=0`, of divisor class `2V_source+V_target`, and
`U v - W u=0`, of class `H_source+H_target`.

(The second target pair is denoted [U:W] to avoid colliding with the
divisor name V.) The first equation solves for the target coordinate
on either affine chart, even in characteristic2; together the equations
are the actual graph, isomorphic to the smooth source. Thus the graph
cycle is computed by multiplying these two divisor classes:

`Gamma_f = P_target + 2 V_source H_target + H_source V_target + 2 P_source`.

This is `[1,0,2,1,0,2]` in the six-cycle basis. Transposition gives
`[2,0,1,2,0,1]`. The correspondence action on `1,V,H,P` is

`f* = diag(1,2,1,2)`, `f_* = diag(2,1,2,1)`.

The product-cycle composition itself verifies

`Gamma_f o transpose(Gamma_f) = 2 Delta`.

Therefore `f_* f* = 2 id` on Chow groups and, more strongly, as this
explicit Chow correspondence. `(1/2)Gamma_f` is a genuine rational
retraction for the transpose-graph inclusion. The receiver also checks
pullback multiplicativity and the projection formula on all ring basis
pairs. All graph equations and cycles extend over R and have the same
reductions; the split correspondence identity specializes unchanged.
Characteristic2 is deliberately accepted here, with its inseparability
retained: a guard needed for the Cox normal bundle must not be transplanted
to proper finite-flat Chow transfer.

## 5. Exact Kähler cone on P1×P1, with a constructed representative

Here the geometric field is C, and rational coefficients are a finite
exact slice of real (1,1)-classes. Let V,H be the normalized pullbacks of
the Fubini–Study class from the first and second P1 factors; each has
integral1 on its own factor. Set `alpha=aV+bH`, `chi=V+H`.
The actual closed product form is

`omega_alpha = a pr1*omega_FS + b pr2*omega_FS`.

Relative to the product Kähler form χ, its two Hermitian eigenvalues
are the constants a,b. It is positive definite exactly when a,b>0.
This gives an explicit representative, not a general analytic existence
claim inferred from intersection numbers.

The cup ring gives

`integral alpha² = 2ab`, `integral alpha chi = a+b`,
`alpha·V=b`, `alpha·H=a`.

Necessity of a,b>0 also follows by integrating any hypothetical positive
representative on the two actual fibre curves. Sufficiency is the product
form above. Every effective irreducible curve has nonnegative bidegrees
c,d, not both zero, and intersection `ad+bc>0` in this component.
The segment `(1-t)alpha+t chi`, `0≤t≤1`, has both coefficients positive
and explicitly joins alpha to χ. It is the positive component of
`2ab>0`; the other component has a,b<0. Within this two-dimensional
slice, `2ab>0` and `a+b>0` together are equivalent to a,b>0.

Hostile `alpha=-chi` has positive square2 but mixed intersection−2 and
negative intersections on both fibre curves. Zero coefficients are
boundary, not strict positivity; opposite signs have negative square.
The public positive-cone receiver rejects all of these. The low-level
diagnostic constructor retains their formulas and curve obstructions,
without claiming to construct a positive form. Floats, noncanonical
rational strings, complex coefficients, changed source pins, top-only
branches and claimed global/Hessian/formal authority are rejected.

This slice constructs no nonlinear Hessian solution and says nothing
about an arbitrary compact Kähler manifold or a different polynomial's
distinguished branch. No deep Lean theorem is claimed.

## Verification and residuals

The new test file has23 tests, including168 GL3(F2) presentations,
actual minor Bézout witnesses, the length2 nonreduced scheme, a polynomial
with geometric roots but no F3 root, excess expected codimension, the
six-cycle correspondence composition/action identities, actual split
projectors, graph degree2 identities in characteristic0,2,3,5, exact
product-form branches, packet detachment and the seven primary-source
byte pins. Finite field point tests supplement the global chart/minor
proof; they do not replace it.

The documented Sage/glibc wrapper failed before interpreter startup with
a mount-namespace error during this role. No repair or mount-management
attempt followed. The standard-library-only new slice was successfully
executed with:

```
env PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 \
  PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly \
  python3 /home/ogi-agent/github/poly_complex/tests/test_theory345_geometric.py
```

This is new-slice verification only, not the campaign full-validation
receipt. Source pin/claim adjudication, independent review, integration,
publication, benchmark/corpus/policy lanes, and campaign closure remain
root-owned. No atlas, grammar, search-current, manual, commit, or goal was
changed by this author role.
