# Residual Segal fibration atlas

Status: Theory 63 operational interface. Date: 2026-09-03.

This atlas answers a practical question: given a proposed relation, which
carrier, fibre, map, guard, and residual must be supplied before it can enter
the unified framework?

## 1. Packet selector

Use the smallest packet that conservatively supports the claim.

| coordinate | carries | never inferred from |
|---|---|---|
| base `B` | trees, triangulations, paths, declared cell boundaries | equal counts |
| value `Z` | polynomial, Catalan, EML, tensor, or other semantic output | proof incidence |
| proof `Pi` | constructor, parent, address trace, orientation, derivation | equal endpoints |
| phase `phi` | braid action, local system, winding, cyclotomic clock | unit metric norm |
| metric `G` | covariance, Gram, Hessian, Dirichlet response | scalar value |
| factor `F` | labelled lift, orbit, action, stabilizer, discriminant | total product alone |
| descent `D` | action groupoid, Čech direction, refinement, pro-stage | formal cover shape |
| connection `nabla` | independently supplied edge transport | endpoint difference alone |
| curvature `Omega` | face holonomy or comparison residual | nonzero edge variation |
| guards `Gamma` | domain, positivity, coefficient, branch, authority | a similar formula |

When an observer forgets one of these coordinates, retain either its whole
kernel pair or a sufficient typed residual.

## 2. Carrier selector

| requested structure | available carrier | status |
|---|---|---|
| parenthesization objects | planar full binary trees | all arities |
| polygonal objects | convex polygon triangulations | all arities |
| elementary comparison | tree rotation / diagonal flip | incidence isomorphism |
| substitution | tree graft / boundary-edge polygon insertion | operadic theorem |
| path composition | strings of actual arrows | structural Segal through degree 3 |
| independent substitutions | fixed-slot Cartesian rotation chart | induced product chart |
| seam-changing substitution | transverse collar arrow | retained residual |
| semantic comparison | lineage-specific lift | never supplied by carrier alone |

The recursive base-triangle map is the canonical tree–triangulation adapter.
Do not replace it by an arbitrary Catalan-cardinality bijection.

## 3. Operadic product/collar selector

For a fixed graft slot, classify a rotation by its address.

| address class | effect | representation |
|---|---|---|
| wholly inside inserted subtree | inner coordinate step | product-chart edge |
| wholly in outer context | outer coordinate step | product-chart edge |
| one inner and one outer | commuting square | interchange cell |
| crosses marked subtree seam | destroys chosen factor chart | collar residual |

This gives a local factorization test. An optimization or proof rewrite may
commute through the chart interior. A seam-crossing rewrite must either be
carried explicitly or matched in an overlapping chart; it cannot be erased as
“another product move.”

## 4. Segal and filler selector

Ask these questions separately.

1. Are the listed arrows actually composable?
2. Does their string define a structural simplex?
3. Is there a declared semantic transport on every edge?
4. Is the face holonomy trivial in the relevant coefficient category?
5. Is there a native proof cell filling that boundary?
6. Is there a coherence cell comparing alternative fillers?

| evidence | earns | does not earn |
|---|---|---|
| edge string | path simplex | semantic equality |
| zero endpoint difference | equal observed values | proof arrow |
| zero face holonomy | flat supplied transport | filler |
| same coarse boundary shape | common base role | constructor |
| native constructor | one oriented filler | inverse or higher coherence |

## 5. Lineage-section selector

| lineage | native section currently earned | principal residual |
|---|---|---|
| polynomial | associative horizontal value section | proof/presentation fibre |
| Catalan | associative horizontal operator section | coefficients/phase/descent |
| EML | non-horizontal value and jet section on guarded domains | branch local system and independent transport |
| Work2 global archive | provenance-rich degree 0–1 directed section | absent composable histories |
| Work2 parented event | actual degrees 0–3 simplex | event-specific scope |
| ETP | two native oriented degree-2 lifts | three open horns |
| factorization | orbit/action-groupoid section | labels, inertia, ramification |
| metric | positive covariance/Schur/harmonic section | vertical residual |

## 6. Connection selector

For a binary operation `mu`, the tree-evaluation section is horizontal on all
rotations for all inputs exactly when `mu` is associative.

Use the following classification.

| section | edge variation | face curvature | filler status |
|---|---:|---:|---|
| associative poly/Catalan | zero | zero | algebraic equality available |
| raw EML with `dF` connection | often nonzero | zero | branch/proof filler not supplied |
| independently perturbed transport | nonzero | possibly nonzero | separate request |
| nonabelian commutator panel | abelian shadow may vanish | group curvature may survive | typed group filler required |
| ETP supplied constructor | directed boundary transport | constructor-specific | filled only for named cell |

Do not call `dF` curvature. Exact edge differences telescope around every
closed face.

## 7. Residual-Gram selector

Given columns split as retained `X` and nuisance `Z`, first verify that `Z` has
full column rank or replace the inverse by an explicitly justified quotient.
Then

\[
P_Z=Z(Z^TZ)^{-1}Z^T,
\qquad
\operatorname{Schur}_Z\operatorname{Gram}[X\ Z]
=\operatorname{Gram}((I-P_Z)X).
\]

| substitution for `Z` | retained `X` | resulting object | extra guard |
|---|---|---|---|
| observer indicators | centered features | within-fibre covariance | positive nonempty fibres |
| interior incidence columns | boundary incidence columns | Dirichlet-to-Neumann metric | invertible interior Laplacian |
| constant vector | regular representation | Reynolds fixed-part projector | group order invertible |

These substitutions share algebra, not semantics. Record which variables are
eliminated and which observer role is effective. In the conditional-covariance
adapter, the Schur result is the **vertical** term, while covariance of group
means is the observer-effective term.

## 8. Nested metric selector

For deterministic positive observer folds `X -> Y -> Z`, retain

\[
R_{X/Z}=R_{X/Y}+R_{E[X|Y]/Z}.
\]

For graph shells, retain the corresponding completed-square energies. A
valid stage must provide:

- a nested subspace or observer factorization;
- positivity of the residual quadratic form;
- exact reconstruction of the source metric; and
- a singular-chart policy when indicator or interior columns lose rank.

Signed weights, oscillatory phases, and nonnested observers require different
interfaces.

## 9. Smooth and stratified selector

| situation | correct object |
|---|---|
| positive finite exponential-family interior | smooth quotient by constant-pairing kernel |
| covariance rank on the interior | affine support dimension |
| limiting maximizer support | boundary rank stratum |
| vanished observer class | singular indicator presentation / quotient gauge |
| rectangular rank loss | maximal-minor ideal |
| regular codimension-one rank loss | possible ramification divisor |

Finite smooth charts do not globalize themselves to manifolds, diffeological
spaces, or categorical Kähler objects. Supply transition maps and the target
source semantics.

## 10. Factorization selector

| root/factor behavior | object to retain |
|---|---|
| individually fixed factors | labelled descended list |
| factors permuted by descent | orbit plus semilinear action/cocycle |
| repeated roots | action groupoid with stabilizer/inertia |
| quotient to coefficients | symmetric observer and presentation fibre |
| characteristic-zero ramification | Fitting ideal generated by Vandermonde |
| branch support only | discriminant equation |
| metric detection | pullback Gram determinant |

The Vandermonde has multiplicity one as ramification data. Its square appears
as both pulled discriminant and metric determinant. Stabilizer counts alone do
not construct the divisor.

## 11. Multidegree selector

Keep the coordinate vector

\[
(d_{\rm attach},d_N,d_{\check C},d_{\rm refine},d_{\rm pro})
\]

until a totalization law is supplied.

| interaction | required law |
|---|---|
| two square-zero axes | Koszul sign |
| cubic amplitude with Čech/refinement | chosen order and `q` clocks |
| inverse tower with totalization | derived-limit/convergence receipt |
| relative proof attachment | native boundary signature |
| rank skip | direct constructor, not iterated-boundary fiction |

For the current braided tricomplex, `CA=qAC`, `RA=qAR`, and `RC=qCR` imply
`(A+C+R)^3=0`. The unclocked total is a rejected control.

## 12. Action, norm, and Reynolds selector

Separate three claims.

1. A coordinatewise operator commutes with a permutation action.
2. An integer-linear operator commutes with the integral norm sum
   `sum_g g`.
3. A Reynolds projector splits invariants by dividing by `|G|`.

The first two are integral. The third is coefficient-sensitive. Likewise,
nonabelian Čech transition factors retain their order; reversing them is not a
cosmetic change.

## 13. Witt selector

For an integer-linear operator on Witt vectors, use repeated Witt addition
and integer scalar multiplication. Do not substitute:

- Teichmüller multiplication by a coefficient;
- coordinatewise addition of Witt coordinates; or
- ghost-coordinate equality over a torsion base.

The current `W_3(Z)` Catalan lift is additive, truncation-compatible, and
`S3`-equivariant. It is not a perfectoid comparison theorem or a prismatic
construction.

## 14. Path and dynamics selector

| weights | composition | admissible conclusion |
|---|---|---|
| positive transfer weights | matrix product / path sum | Perron or Doeblin after proof |
| unit cyclotomic phases | oscillatory path partition | holonomy and cancellation |
| additive actions | list sum | action gluing |
| graph adjacency with killing | Green series | harmonic response after contraction |

Support equality and unit edge norms do not identify positive and oscillatory
path integrals. A finite transfer theorem does not supply a continuum measure.

## 15. Harmonic selector

For a finite graph boundary/interior split, use the exact square completion

\[
E(f)=E_{\rm boundary}(b)+E_{\rm residual}(f-h).
\]

It supplies existence/uniqueness in the positive finite model, nested shell
elimination, and a Green path expansion when the killed transfer contracts.
To compare with a source harmonic-path theorem, additionally construct:

1. a map from graph functions to the source path object;
2. compatibility of the norms;
3. a uniform limiting theorem;
4. additive descent on that norm space; and
5. the source harmonic equation.

Without these maps, call the result a finite Dirichlet analogue.

## 16. Reflection selector

The admissible loop is

\[
\text{typed frozen evidence}
\to\text{anonymous visibility}
\to\text{semantic restoration}
\to\text{independent reconstruction}
\to\text{withheld attacks}
\to\text{scoped ingestion}.
\]

Retain all derivation paths. Ranking may allocate attention but never proof
authority. A candidate enters the atlas only after a fresh construction or a
source-backed theorem with matching hypotheses.

## 17. Current open horns

| frontier | missing decisive map |
|---|---|
| Work2 × ETP | native weak comparison/composition beyond the supplied parented event |
| ETP coherence | constructors for the short/long, square, triangle, and degree-3 horns |
| EML branch geometry | germ/local-system transport and analytic continuation |
| residual-Gram globalization | quotient/pseudoinverse law in sheaf, Hilbert-module, or solid settings |
| operadic collar | gluing/coherence of overlapping product charts |
| factor ramification | wild/derived cotangent and inertia comparison |
| Witt/perfectoid | chosen tilt comparison and effectivity theorem |
| source Kähler path | common norm space and ramp-function harmonic identification |
| continuum path integral | measure, convergence, and approximation certificate |

These are reopening data, not frozen ontological failures.

## 18. Compact decision procedure

Before asserting a new relation, record:

1. the base objects and actual incidence map;
2. the typed fibre coordinates being compared;
3. the object, arrow, and cell maps of the adapter;
4. coefficient, domain, positivity, branch, and authority guards;
5. the observer and what it forgets;
6. a reconstructive residual or an explicit quotient;
7. one control that fails when a load-bearing guard is removed;
8. whether the claim is finite, all-arity, analytic, sourced, or formal; and
9. the proof path, retained alongside alternative derivations.

The guiding invariant is:

\[
\boxed{
\text{base composition} + \text{typed fibre meaning}
+ \text{retained residual} = \text{conservative comparison}.}
\]

See [Theory 63](theory-63.md) for the theorem, the
[campaign charter](residual-segal-fibration-campaign.md) for preregistered
controls, and [theorem ledger 63](theorem-ledger-63.json) for claim-level
authority.

> **Freeze evidence, not ontology.**
