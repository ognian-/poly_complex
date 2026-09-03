# Reflective solid harmonic comparison atlas

Status: Theory 64 operational interface. Date: 2026-09-03.

This atlas selects the smallest typed construction needed to test a proposed
relation among incidence geometry, nonlinear harmonic equations, folds,
metrics, factorization, ComparisonNerves, and coefficient descent.

## 1. Harmonic packet selector

For a finite oriented quiver start with

\[
x\xmapsto{B}Bx+c=u\xmapsto{f'}y,
\qquad B^Ty=\theta.
\]

Retain these fields separately.

| field | type | conservative residual |
|---|---|---|
| `x` | vertex log norms | constants on each connected component |
| `u` | edge strains | class modulo `im B` |
| `y` | positive edge currents | cycle circulation in `ker B^T` |
| `theta` | vertex divergence | componentwise total-sum condition |
| `f` | source weak ramps | domain and regularity guard |
| `H` | Hessian at a `C2` point | kernel/gauge and metric choice |
| `G` | gauge-fixed Green inverse | denominator and coefficient guard |

Do not replace the source definition of a harmonic norm by the scalar graph
equation outside the rank-one potential sector.

## 2. Relative-dimension selector

| question | correct relative cell |
|---|---|
| can edge data come from vertices? | quotient class in `C1/im B` |
| does local balance determine the flow? | kernel of `B^T` |
| what tests the quotient class? | cycle 2-cells in `ker B^T` |
| what is gauge? | degree-0 constants |
| what changes after refinement? | comparison cone, not another boundary differential |

On a tree the cycle layer is zero.  On a cyclic graph, adding a circulation
preserves divergence but can change inverse-ramp holonomy.  This is the
canonical control against promoting local balance to global integrability.

## 3. Weak-ramp factorization selector

Given a positive candidate current `y`:

1. check `B^T y = theta`;
2. compute `u = (f')^{-1}(y)-c`;
3. test whether `u in im B`;
4. equivalently, test `z dot u = 0` for every cycle `z in ker B^T`;
5. only then reconstruct `x`, modulo componentwise constants.

| carrier | simplification |
|---|---|
| connected tree | divergence is injective on edge flows; no cycle test |
| connected graph | one independent equation per cycle-space dimension |
| disconnected graph | repeat per component and retain several gauges |
| exponential ramp | additive inverse-ramp holonomy exponentiates to a product relation |

## 4. Nonlinear refinement selector

For `s` serial pieces use

\[
f_s(v)=f(sv)/s.
\]

Check all four layers:

| layer | required equality or guard |
|---|---|
| total strain | `sum_i v_i = lambda` |
| energy | internal infimum equals `f(lambda)` |
| current | `f_s'(lambda/s)=f'(lambda)` |
| nesting | `(f_s)_t=f_(st)` |

Strict convexity makes equal increments the unique minimizer.  Merely summing
unminimized refined energies is not an exact fold.  The control `f(v)/s`
without argument scaling fails.

## 5. Tangent/Green selector

Ask whether a `C2` point has actually been supplied.  If so, put

\[
W=\operatorname{diag}(f''_a(u_a)),
\qquad H=B^TWB.
\]

| condition | conclusion |
|---|---|
| `W > 0`, connected graph | `ker H` is the constant gauge |
| gauge fixed | the Green inverse exists |
| serial subdivision by `s` | fine conductance is `sW` |
| internal Schur elimination | coarse Hessian is recovered |
| only `C1` source ramp | no Hessian conclusion |

This is the nonlinear-to-linear adapter.  Do not infer global coercivity or a
source harmonic path from a local inverse Hessian.

## 6. Refinement metric selector

Keep three metrics rather than asking whether “the metric” is preserved.

| metric | low-mode behavior | high-mode behavior |
|---|---|---|
| raw coordinate | gap decays as `O(1/s)` | condition number grows |
| cell volume `1/s` | generalized gap is uniformly positive | stiffness still grows |
| endpoint Schur | gap is exactly coarse | interior modes forgotten |

A claim about continuous semigroup contraction uses the cell-volume gap.  A
claim about fixed-step iteration must additionally control the largest
eigenvalue or use a multiscale fold.

## 7. Cofiber-first selector

Use a quotient/cofiber before choosing an orthogonal or averaging
realization.

| situation | canonical object | conditional realization |
|---|---|---|
| singular nuisance columns | cokernel/image quotient | residual Gram after a nondegenerate image basis |
| inverse-ramp edge datum | `C1/im B` | cycle-orthogonal tests over a field |
| finite group action | norm kernel/cokernel | Reynolds projector when group order is a unit |
| forbidden Green denominator | coefficient cofiber/localization boundary | integral map only when denominator is a unit |
| operadic product chart | seam collar | product coordinates inside the chart |

The shared grammar does not itself construct maps between these residuals.
The Gram-to-cycle, collar-to-cycle, and Gram-to-action comparisons remain
open requests.

## 8. Singular residual-Gram selector

For a possibly redundant matrix `Z`:

1. compute its image;
2. choose any full-rank basis `W` of that image;
3. form `R=I-W(W^T W)^(-1)W^T` only under the declared pairing guard;
4. use `X^T R X` on the retained variables;
5. verify independence under a basis change of `W`.

Over a general module the cofiber remains canonical while an orthogonal
complement may not exist.  The inclusion `2Z subset Z` is the minimal warning:
its integral quotient is nonzero and its rational residual projection is
zero.

## 9. Action and stabilizer selector

For each transitive orbit `G/H`, compute the norm locally:

\[
[e_H]\longmapsto |H|\sum_{gH} e_{gH}.
\]

| test | consequence |
|---|---|
| `|H|` is a coefficient unit | orbitwise Tate residual vanishes |
| free orbit `H=1` | norm is an isomorphism even at a bad ambient prime |
| `|G|` is a unit | Reynolds averaging is available globally |
| `|G|` is not a unit | no Reynolds conclusion; inspect each stabilizer |

Stabilizer/inertia strata connect factorization and descent.  Ambient group
order is only a danger signal.

## 10. Unique-minimizer selector

If `S(gx)=S(x)` and `S` has a unique minimizer `m`, then `gm=m` by
uniqueness.  This needs no average.

Then ask three further questions separately:

1. is uniqueness on the object or only modulo gauge?
2. does the fixed class have a fixed lift?
3. is that lift equipped with coherent descent data?

For a gauge torsor, record the `H1(G,A)` lift obstruction.  The affine sign
action `x -> 1-x` has no integral fixed lift but fixes `1/2` after inverting
two.

## 11. ComparisonNerve selector

| situation | available construction | missing implication |
|---|---|---|
| finite split labels in an additive category | extra-degeneracy contraction | arbitrary nonsplit descent |
| actual torsor | action-groupoid bar nerve | global section |
| nonabelian action | ordered middle faces | commutative reordering |
| completed-solid `v`-hypercover | sourced effective totalization | local averaging formula |
| inverse tower | levelwise comparison | `Rlim` interchange without ML/uniformity |

An operator crosses the nerve only when it is already a natural coefficient
morphism.

## 12. Cech–Witt–refinement selector

Witt truncation and refinement are maps, so place each in a two-term
comparison cone.  With Cech degree `q` and Witt-cone degree `w`, use

\[
d=d_C+(-1)^q d_W+(-1)^{q+w}d_R.
\]

The signs are mandatory.  A Cech contraction removes only the split descent
axis.  It leaves the Witt tail, refinement tail, Tate residual, denominator
cofiber, and possible `lim1` untouched.

## 13. Perfectoid and solid selector

| proposed map | current status |
|---|---|
| integer row-finite map on `A_inf` families | additive, truncation- and theta-natural |
| division-free group norm | admitted integrally |
| denominator prime to `p` | admitted as a unit |
| denominator divisible by `p` | requires localization; retain cofiber |
| Teichmueller representative | multiplicative, not an additive bridge |
| completed-solid hyperdescent | imported under the cited source hypotheses |

Do not infer condensed from solid, solid from completed-solid, an additive
tilt equivalence from Teichmueller representatives, or operator admission
from effectivity.

## 14. Source Kähler selector

Before using the source vocabulary distinguish:

- weak ramp;
- metrized representation;
- `Core` and its semistability;
- harmonic norm;
- rank-one Kähler potential;
- harmonic path and asymptotic filtration.

The incidence packet is exact for the rank-one potential in Example 6.25.
It is not the definition of a general source harmonic norm.

The bounded Question 6.24 theorem requires all of:

1. one-dimensional vertex spaces;
2. every arrow nonzero;
3. finite strongly connected quiver;
4. `theta=0`; and
5. arbitrary source weak ramps.

It does not remove spherical completeness in higher rank or close any of the
29 global audited obligations.

## 15. Cross-lineage selector

| lineage | strongest current relation | authority |
|---|---|---|
| poly | `B`, `B^T`, and `B^TWB` are the nonlinear differential, divergence, and tangent metric | scoped theorem |
| fold | infimal convolution differentiates to Schur/Green elimination | scoped theorem |
| factorization | harmonicity splits into positive balance and cycle relations | scoped theorem |
| object-per-dimension | vertex/edge/cycle cells carry an exact source equation | scoped theorem |
| condensed/solid | split additive nerve and sourced natural-operator descent | adapter theorem |
| perfectoid | actual controlled torsor plus `A_inf` integer-linear bridge | scoped/source-backed adapter |
| EML | possible weak-ramp macro and jet refinement | candidate adapter |
| ETP | possible native cell for the cycle residual | open constructor request |
| Work2 | possible provenance-bearing realization of comparison cubes | requires an actual parented history |

## 16. Reflective search selector

The admissible loop is

\[
\text{frozen typed evidence}
\to\text{anonymous corpus}
\to\text{multi-view ranking}
\to\text{semantic restoration}
\to\text{independent reconstruction}
\to\text{attack suite}
\to\text{scoped ingestion}.
\]

Use signature, relative-degree, coefficient, refinement, metric, selector,
and totalization views together.  Preserve all derivation addresses and all
rejected universalizations.  A homological sieve requests the first missing
relative cell; it never proves that cell exists.

## 17. Current open maps

| open map | decisive evidence needed |
|---|---|
| residual Gram -> cycle cofiber | natural chain/quotient comparison preserving coefficients |
| operadic collar -> nonlinear cycle cell | boundary-preserving map and overlap coherence |
| residual Gram -> action cofiber | functorial action-compatible pairing |
| rank one -> higher-rank norm building | source-native `Core` and gauge comparison |
| serial refinement -> presentation independence | common source object and relation-ideal descent |
| finite minimizers -> harmonic path | uniform compactness/coercivity and source path identification |
| finite extensions -> spherical completion | effective approximation/descent theorem |
| nonlinear packet -> completed solid solution sheaf | continuity, effectivity, and residual transport |
| EML -> branch-aware ramp implementation | domain sheaf and monodromy certificate |
| ETP -> cycle integrability | native constructor and semantic boundary proof |

These entries are reopening conditions, not permanent rejections.

## 18. Compact decision procedure

Before accepting a proposed relation, record:

1. the source and target objects;
2. their incidence maps and relative degrees;
3. the coefficient category;
4. whether the map is local, quotient, metric, or descent data;
5. the first residual that it forgets;
6. the domain, regularity, positivity, and branch guards;
7. refinement/coarsening naturality;
8. whether a source theorem is imported or reproved;
9. at least one nearby negative control; and
10. the exact authority: candidate, finite witness, scoped theorem, adapter,
    or source theorem.

Then freeze the evidence and leave unsupported ontology open.
