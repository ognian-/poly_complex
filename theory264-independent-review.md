# Theory264 independent mathematical review

Reviewer role: skeptical receiver-local reader of the Hodge/plane and Fisher
work, distinct from their implementing/main agent. The reviewer authored the
AC receiver and therefore does **not** claim independent review of that lane.
No source/atlas/grammar authority was promoted by this review.

## Plane-cover construction

The node substitutions, both blowup charts, transition `AB=1`, exceptional
multiplicity two, and involution signs were reconstructed from the displayed
equations. In particular `R=w²k` has multiplicity two on the new exceptional
curve and one on the strict branch. For each fixed `W=lambda`, the relation
between `beta^4=-t/2` and epsilon leaves four source node pairs, each mapping
with degree one to the bridge. The three componentwise degree totals are
therefore eight; replacing the scheme fibre by reduced support gives the
incorrect bridge degree four.

One genuine gap in the initial presentation was found and repaired. The
finite-a node chart does not cover the tail point `q=0` (`a=infinity`). The
reviewer independently derived, for `w=Rq`, `U=R⁴v`, `v²=q⁸-1`,

```
xi=q²/d,
nu=(t v + R⁴(2-q⁸))/d⁴,
d⁴=2R⁴v-t.
```

Here d is a unit near the central tail; these formulas are regular at q=0.
They satisfy `nu²=R⁸xi⁸-t xi⁴-1`. The main author added this explicit chart,
its cleared polynomial identity, and a test in the existing five-test suite.
The reviewer then ran all five tests successfully. The node charts cover
q=infinity, so the previously omitted finite-tail patch now closes the
stated gluing argument. This is a substantive repair, not a mere wording
change or a proof inferred from unit-test agreement.

Given this proper global extension, generic finiteness and nonconstant
images of every central component rule out positive-dimensional fibres.
Thus the map is proper quasi-finite and finite. At the resulting finite
map between regular surfaces, the source is Cohen–Macaulay and the target
regular, with zero-dimensional fibres; miracle flatness supplies local
freeness. Generic rank fixes degree eight. Product base change preserves
finite local freeness and gives degree64 even on the scheme central fibre.
Flat pullback/localization followed by proper push therefore multiplies the
inherited nonzero rational Chow boundary by64. Nilpotent structure matters
for the pullback multiplicities even though integral cycle supports are
reduced. No replacement by a flat map of reduced fibres is justified.

The involution `(y,w)->(-y,-w)` gives `(a,V)->(-a,V)`, fixes `k=a/w`, and
sends `(z,A,W)->(-z,-A,W)`, as required. Reciprocal j is a quotient map;
no unsupported lift to a plane-cover automorphism is used. The remaining
octic join/nonvanishing and global cycle debts are appropriately retained.

## Fisher construction

The score of the marginal is the conditional mean feature minus the global
mean. Total covariance gives the claimed coarse form and PSD loss. Strictly
positive masses make the loss kernel precisely the annihilator of all
within-fibre feature differences; this also proves the weight-independent
rank statement. For a restricted parameter map, the same argument applies
to transformed features. Fibre-constant transformed features make the
conditional laws parameter-independent; covariance data alone do not
reconstruct those laws.

Nested statistics give additive residual matrices, with the intermediate
score evaluated at the same parameter. Arbitrary rank additivity does not
follow and is explicitly rejected. For the leaf-tree product law, forgotten
independent blocks do have additive ranks: categorical blocks contribute
u-1, and the complete-core tree matroid contributes binomial(u,2)-1 when
nontrivial (the deterministic small cases contribute zero). The n=5 full
rank6 and loss rank2 after forgetting one three-way attachment agree.

The source-scoped n=4 Plücker pilot was also checked independently by the
tree-factor formula: x=(1,4,9,25) gives edge normalizer
`4*9*25*(4+9+25)^2`; dividing by `product(x)=900` gives1444.
Fixing the first vertex to be a leaf leaves the three remaining degree
coordinates with one affine sum constraint, hence vertex-log rank two.
Phase/sign loss and the supplied-source-chart restriction remain essential.

## Authority and limits

This review supplies a separate reconstruction of the stated local arguments
and one repaired missing chart. The polynomial checks do not themselves
prove properness, global flatness, higher-Chow functoriality, or a general
geometric realization theorem. AC checks are author self-review, not an
independent reconstruction. No whole-lineage blindness, full-conjecture
completion, or automatic promotion is claimed.
