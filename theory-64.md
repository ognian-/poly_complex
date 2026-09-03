# Theory 64 — Nonlinear incidence complexes and solid harmonic comparison

Status: scoped synthesis through Work 1002. Date: 2026-09-03.

## 1. The new common object

Theory 63 supplied an operadic carrier with typed residual fibres.  Theory 64
adds a source-native nonlinear differential sitting inside those fibres.

Let `Q` be a finite oriented quiver, let

\[
B:C^0(Q;\mathbb R)\longrightarrow C^1(Q;\mathbb R)
\]

be its incidence map, and let `f_a` be weak ramps.  Write

\[
u=Bx+c,
\qquad
g_a=f'_a,
\qquad
y=g(u).
\tag{64.1}
\]

The resulting **harmonic comparison packet** is

\[
\mathscr H_Q=
(C^0,C^1,B,x,u,y,\theta,\rho,S,H,G,\Gamma),
\tag{64.2}
\]

where

\[
\rho(y)=[g^{-1}(y)-c]\in C^1/\operatorname{im}B
\tag{64.3}
\]

is the integrability residual, `S` is the nonlinear potential, `H` is its
guarded Hessian, `G` is a gauge-fixed Green inverse, and `Γ` retains source,
regularity, positivity, coefficient, branch, descent, and authority guards.

This packet is the first object in the project for which object-per-dimension
is not only representational:

| relative degree | native datum | equation |
|---:|---|---|
| 0 | vertex log norms `x` | common rescaling is gauge |
| 1 | edge strain `u` and positive current `y` | `u=Bx+c`, `y=g(u)` |
| relative 1 | quotient class `ρ(y)` | realizability by vertex data |
| 2 | cycle tests `z in ker(B^T)` | `z·(g^{-1}(y)-c)=0` |
| dual 0 | vertex divergence | `B^T y=θ` |

The attachment dimension is relative to the chosen incidence presentation;
it is not a claim that every semantic object has one universal absolute cell
dimension.

## 2. Nonlinear flow–cycle factorization

For every source weak ramp, `g_a=f'_a` is a continuous strictly increasing
bijection from the real line to the positive reals.  Hence a positive edge
flow `y` comes from a metric class exactly when

\[
g^{-1}(y)-c\in\operatorname{im}B.
\tag{64.4}
\]

In finite real incidence spaces this is equivalent to

\[
z\cdot(g^{-1}(y)-c)=0
\quad\text{for every }z\in\ker B^T.
\tag{64.5}
\]

Meanwhile the rank-one Kähler critical equation is

\[
B^Ty=\theta.
\tag{64.6}
\]

Therefore source harmonicity factors into two differently typed problems:

\[
\boxed{
\text{positive local divergence}
\quad+\quad
\text{vanishing global cycle residual}.}
\tag{64.7}
\]

This is not a factorization of the source category itself.  It is an exact
factorization of the paper's rank-one potential equation.

### Tree theorem

On a connected tree, `ker(B^T)` on edge flows is zero.  A feasible divergence
therefore determines a unique edge flow.  If it is positive, inverse ramps
reconstruct a unique vertex metric modulo common rescaling.  No Hessian,
spherical completeness, or analytic branch choice is required.

### Cycle theorem

On a graph with cycles, adding `z in ker(B^T)` preserves divergence.  It need
not preserve (64.5).  Thus a cycle 2-cell is precisely where the information
lost by the local balance observer reappears.  Positive flow alone is not a
source harmonic metric.

## 3. Exact nonlinear refinement fold

For a strictly convex weak ramp `f`, subdivide one edge into `s` serial edges
and put

\[
f_s(v)=\frac1s f(sv).
\tag{64.8}
\]

For a prescribed total strain `λ`, Jensen's inequality gives

\[
\inf_{v_1+\cdots+v_s=\lambda}
\sum_{i=1}^s f_s(v_i)=f(\lambda),
\tag{64.9}
\]

with the unique minimizer `v_i=λ/s`.  At that point

\[
f_s'(\lambda/s)=f'(\lambda),
\tag{64.10}
\]

so currents and endpoint divergence are unchanged.  Refinement is nested:

\[
(f_s)_t=f_{st}.
\tag{64.11}
\]

This is an infimal-convolution fold.  It acts on a virtual indexed family, so
factorial refinement can stay symbolic rather than materializing every edge.

The argument scaling in (64.8) is load-bearing.  Replacing it by `f(v)/s`
does not reproduce the coarse potential.

## 4. Tangent theorem: the Green fold is the derivative of the nonlinear fold

At a point where every ramp is `C^2`, the source potential has

\[
\nabla S=B^Ty-\theta,
\qquad
\operatorname{Hess}S
=B^T\operatorname{diag}(f''_a(u_a))B.
\tag{64.12}
\]

If the weights are positive and the underlying graph is connected, the
kernel consists exactly of common rescaling.  Gauge fixing makes the Hessian
invertible and its inverse is the harmonic Green operator.

Differentiating the refined ramp gives

\[
f_s''(\lambda/s)=s f''(\lambda).
\tag{64.13}
\]

The refined path is therefore a serial network of conductances `s f''`.
Schur elimination of its internal vertices gives the coarse conductance
exactly.  Consequently

\[
\boxed{
\text{nonlinear infimal fold}
\xrightarrow{\text{tangent at a }C^2\text{ point}}
\text{Green--Schur fold}.}
\tag{64.14}
\]

This is the campaign's strongest unification.  The poly incidence matrix,
the Kähler source potential, the fold, the metric Hessian, and the Green path
sum are stages of one construction.

The `C^2` guard cannot be deleted: the source definition assumes only `C^1`
weak ramps.

## 5. Three metrics under refinement

For one edge of conductance `q` subdivided into `s` edges of conductance
`sq`, the raw coordinate gap is

\[
\lambda_1(s)=2sq\left(1-\cos\frac{\pi}{s+1}\right)=O(s^{-1}).
\tag{64.15}
\]

There is no uniform Euclidean-coordinate coercivity.  With materialized cell
volume `1/s`, however, the generalized gap is `s λ_1(s)` and satisfies

\[
s\lambda_1(s)\ge q.
\tag{64.16}
\]

The endpoint Schur observer has the constant gap `2q`.  Thus three views must
be retained:

| view | preserved information | residual |
|---|---|---|
| raw materialized coordinates | every fine mode | low gap and growing condition number |
| cell-volume metric | continuum-scaled low modes | high-frequency stiffness |
| endpoint Schur fold | exact coarse response | eliminated interior modes |

Uniform continuous-time contraction follows in the volume metric.  A
fixed-step discrete method still needs folding or multiscale
preconditioning; the low gap does not control the high eigenvalue.

## 6. Cofiber before metric realization

The campaign identifies a recurring conservative pattern:

\[
\text{presentation}
\longrightarrow
\text{effective observer}
\quad+\quad
\text{cofiber/residual}.
\tag{64.17}
\]

It appears in four distinct forms.

1. A singular conditioning matrix has a canonical image quotient even when
   its raw Gram block cannot be inverted.  Choosing any basis `W` of its
   image gives the basis-independent projector

   \[
   I-W(W^TW)^{-1}W^T.
   \]

2. The cycle integrability residual is the class (64.3) modulo
   `im B`.
3. A group action has the kernel and cokernel of the norm
   `M_G -> M^G`; metric Reynolds splitting needs division by the group order.
4. A refined Green coordinate can acquire a forbidden denominator even when
   its folded restriction remains integral.

These instantiate one **cofiber-first grammar**, not one already-constructed
universal residual object.  Natural maps between the Gram, cycle, and action
cofibers remain three explicit open horns.

The integral control `2Z subset Z` is decisive: its quotient is `Z/2`, while
rational orthogonal projection sees zero residual.  Coefficient change can
erase information.

## 7. Stabilizers, minimizers, and descent

For a transitive permutation module `R[G/H]`, the group norm on the rank-one
orbit quotient/invariant modules is multiplication by `|H|`.  Over
`Z/p^k`, its kernel and cokernel both have size

\[
\gcd(|H|,p^k).
\tag{64.18}
\]

Hence the local Tate boundary is a stabilizer or inertia locus, not merely
the regime `p divides |G|`.  Free orbits have no norm residual even when an
ambient Reynolds projector is unavailable.

A second mechanism bypasses averaging.  If a group preserves a functional
with a unique minimizer, the minimizer is fixed because each translate is
another minimizer.  No inverse of `|G|` is used.  But uniqueness modulo a
gauge group fixes only the class.  The obstruction to a fixed lift lies in
`H^1(G,A)`.

The affine sign control `T(x)=1-x` has no integral fixed point, while it fixes
`1/2` after inverting two.  Thus the following are separate:

\[
\text{fixed minimizer class},
\quad
\text{fixed lift},
\quad
\text{coherent descent datum},
\quad
\text{effective descent}.
\tag{64.19}
\]

## 8. ComparisonNerves from additive to perfectoid

For a finite nonempty label set `I` and an object `A` of any additive
category, the augmented split ComparisonNerve

\[
C_n=A^{I^{n+1}}\longrightarrow A
\tag{64.20}
\]

contracts by prepending a fixed label.  Its maps use finite biproduct matrices
with entries `0,+1,-1`; an admitted coefficient endomorphism commutes with
the label contraction.  This realizes the split construction in abelian,
condensed, solid, and derived additive settings.  Split contraction is not a
proof of nonsplit descent.

The campaign also supplies an actual nonsplit finite-etale perfectoid cover:
a nonsplit `C2` torsor times a split regular `S3` torsor.  Its action-groupoid
bar construction retains noncommutative middle faces.  The construction is
not advertised as a connected nonabelian field extension.

For the chosen perfectoid field, integer-linear row-finite maps commute with
Witt truncation, group action, and

\[
A_{\inf}\xrightarrow{\theta}\mathcal O_K.
\tag{64.21}
\]

This transports division-free norms and integral convolution.  It does not
make `1/3` integral or identify tilt addition with untilt addition.

Witt truncation and harmonic refinement enter honest comparison cones.  With
the split Cech axis, the total differential is

\[
d=d_{\check C}+(-1)^q d_W+(-1)^{q+w}d_R,
\qquad d^2=0.
\tag{64.22}
\]

Contracting the split Cech direction leaves the Witt and refinement
residuals visible.

Finally, in the sourced completed-solid setting, hyperdescent transports an
operator only after it is a natural morphism of the coefficient sheaf.  It
does not manufacture a denominator map, a Reynolds projector, or a
Mittag--Leffler interchange.

## 9. Bounded source theorem for Kähler Question 6.24

Let `K` be any non-Archimedean field, `Q` a finite strongly connected quiver,
`E_i=K` at every vertex, every arrow map nonzero, and `theta=0`.  A nonzero
subrepresentation has an arrow-closed nonempty support.  Strong connectivity
forces that support to contain every vertex, so the representation is simple
and hence stable in this sector.

For arbitrary source weak ramps, the rank-one potential is strictly convex
modulo common rescaling.  Along a nonconstant ray, strong connectivity
supplies a positively growing arrow difference; the same holds in the
opposite ray direction.  Superlinear growth at positive infinity and the
weak-ramp lower boundary make the potential coercive.  It therefore has a
unique critical point and a harmonic norm already over `K`.

Thus spherical completeness is unnecessary in this thin,
strongly-connected, theta-zero sector.  This is a bounded affirmative answer
to Question 6.24, not a removal of spherical completeness from the general
higher-rank theorem.  All 29 audited global source obligations remain open.

## 10. What reflection actually discovered

The anonymous corpus contains 80 rows in ten balanced families and forty
withheld semantic mutations.  Blind search saw only opaque coordinates and
guards.  It emitted twenty review requests, eighteen cross-family, retained
three derivations for each, rejected four universalizations from the data,
and made zero promotions.

After meanings were restored, clean-room reconstruction promoted fifteen
scoped results and two source-backed adapters.  Three requests remain open:

1. a natural residual-Gram-to-cycle-cofiber map;
2. a boundary-preserving operadic-overlap-to-cycle map; and
3. a natural residual-Gram-to-action-cofiber map.

All forty attacks were rejected.  Seventeen Lean theorems formalize the
algebraic spine without claiming the analytic or completed-solid source
theorems.

The important reflective success is not the score.  Search made the chain

\[
\text{nonlinear refinement}
\to\text{tangent Hessian}
\to\text{Green fold}
\to\text{cycle residual}
\tag{64.23}
\]

visible across anonymous families.  Independent mathematics made it
admissible.

## 11. Scoped unified theorem

> **Nonlinear incidence–solid comparison theorem.** In the finite rank-one
> weak-ramp sector, the source Kähler critical equation is the conjunction of
> positive divergence and vanishing cycle-cofiber residual.  Serial ramp
> subdivision is an exact nested infimal-convolution fold.  At `C^2` points
> its tangent is the weighted-incidence Hessian and its Schur fold is the
> coarse Green response.  Raw, cell-volume, and endpoint metrics retain
> complementary refinement information.  Singular metric conditioning,
> cycle integrability, action norms, and denominator failure obey a common
> cofiber-first grammar, although no universal comparison map among all four
> is asserted.  Unique invariant minimizers descend as fixed classes without
> averaging, with an `H^1` residual for fixed lifts.  Split additive
> ComparisonNerves, signed Cech--Witt--refinement cones, a controlled
> nonsplit perfectoid action groupoid, and sourced completed-solid
> hyperdescent transport already-admitted integral operators while retaining
> Tate, denominator, and derived-limit residuals.  In the thin strongly
> connected theta-zero sector this constructs a harmonic norm without
> spherical completeness.

Every clause carries its own source, regularity, positivity, coefficient,
descent, and authority guard.  The theorem is a scoped conjunction of proved
relations, not an ontological identification of all lineages.

## 12. Consequences by lineage

### Poly complex

The incidence matrix is now a computational differential.  The source
gradient is its adjoint applied to nonlinear edge currents; its linearization
is the weighted poly-complex Laplacian.  Polynomial state sums remain one
sector, but the geometry now also carries systems of nonlinear equations and
their quotient Hessians.

### Fold

The fold gains a nonlinear parent.  Infimal convolution preserves the source
potential and current; differentiation produces the established Schur/Green
fold; cell-volume metrics explain which coercivity survives materialization.

### Factorization

The source equation factors into local positive balance and global nonlinear
cycle relations.  For exponential ramps, inverse-ramp sums become product
relations.  Factorization is therefore both algebraic decomposition and
integrability of edge data.

### Object-per-dimension

This lineage gains its strongest result so far: degrees zero, one, and two
carry vertex potentials, edge currents, and cycle equations with a theorem
relating them.  Relative dimension records exactly where local information
fails to glue.

### EML

Weak ramps and their inverses can be represented by elementary-function
macros, so EML can refine the nonlinear edge law and its jets.  This remains
a candidate adapter until domains, complex branches, and numerical
realizations are supplied.  EML is not needed for the rank-one theorem.

### ETP

The cycle residual supplies a compelling target for rank-skipping relation
cells, but no native ETP constructor has yet been mapped to it.  ETP gains a
sharper open horn, not a promoted equivalence.

### Work2

The signed comparison cube and the degree-0/1/2 incidence packet explain what
a genuinely parented higher history could carry.  No new Work2 history is
manufactured; provenance and actual parentage remain required.

### Condensed mathematics and perfectoids

The bridge is now operational for additive integral operators and source
hyperdescent.  Stabilizer Tate classes, forbidden denominators, and
non-Mittag--Leffler towers survive as independent residuals.  This is useful
machinery for a future condensed perfectoid geometry, but not yet such a
global theory.

## 13. Remaining frontier

The high-value open problems are now maps rather than analogies:

1. construct the three retained cofiber comparison maps or prove sharp
   obstructions to them;
2. extend the nonlinear incidence packet from rank one to higher-rank norm
   buildings and the paper's `Core` functor;
3. globalize nonlinear refinement through presentation changes, not only
   serial edge subdivision;
4. build source harmonic paths from compatible refined minimizers;
5. decide which spherical completions admit an effective approximation or
   descent replacement;
6. solidify the nonlinear solution sheaf while retaining cycle and
   denominator residuals;
7. give EML macros branch-aware analytic semantics and map native ETP cells
   into the relative cycle layer; and
8. use the reflective grammar to search these maps while preserving every
   failed guard and alternative proof path.

These are reopening data.  None is frozen as a dead ontology.

> **Freeze evidence, not ontology.**
