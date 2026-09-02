# Theory 52 — Smooth weighted observer lattices and typed transport groupoids

Status: promoted with explicit finite, formal, and open clauses.

Date: 2026-09-02.

> **Freeze evidence, not ontology.**

## 1. Executive statement

Theory 51 gave the global relation program a finite geometric inside–outside
chart. Theory 52 equips that chart with smooth families, first and second
jets, metrics, rank-loss data, and transport around ambiguity cycles. The
result is not one new scalar invariant and not a declaration that the global
relation complex is a manifold. It is a typed observer lattice:

\[
\boxed{
\mathcal O(K)=
\bigl(
  \text{relation},\text{plots},\text{local sections},\text{jets},
  \text{metric},\text{rank ideal},\text{cycles},\text{transport}
\bigr),}
\tag{52.1}
\]

whose arrows record both retained data and a named residual. Seven exact
collisions prove that its branches cannot be replaced by a linear sequence of
forgetful maps.

The new common interface is transport along paths. For a parameter,
ambiguity, or continuation base `B`, a lineage supplies a typed representation

\[
\boxed{\rho:\Pi_1(B)\longrightarrow\mathcal C.}
\tag{52.2}
\]

Here `C` depends on the observer. Catalan coefficient jets use invertible
rational linear maps, smooth connections use general linear maps, root sheets
use permutations, and logarithmic/discriminant winding uses the additive
integers. An ETP 2-cell can impose a path relation only when the selected
representation sends its boundary to the identity.

The coefficient category is essential. The common path-groupoid interface
does not identify linear holonomy, sheet monodromy, additive winding, metric
transport, or homology.

## 2. Weighted Catalan semantics

Let

\[
A_x(n)=\binom{2n+x}{n},
\qquad
C_n=\frac1{n+1}\binom{2n}{n}.
\]

The reconstructed identity from arXiv:2608.29354 is

\[
\sum_{k=0}^{n}A_x(k)C_{n-k}=A_{x+1}(n).
\tag{52.3}
\]

Exact rational checks cover 130 values and first/second derivatives, 81
half-integer bridges, and 60 harmonic derivative rows. A second
implementation verifies (52.3) as a coefficient-polynomial identity through
`n=12` and differentiates it through fourth order.

If `L_C` denotes convolution by the Catalan series, then

\[
L_CA_x=A_{x+1},
\qquad
D_x^rL_CA_x=L_CD_x^rA_x=D_x^rA_{x+1}.
\tag{52.4}
\]

On each finite coefficient truncation, `L_C` is lower triangular with unit
diagonal. It is therefore invertible, and

\[
\rho_C(m)=L_C^m,
\qquad
\rho_C(m+n)=\rho_C(m)\rho_C(n),
\quad m,n\in\mathbb Z,
\tag{52.5}
\]

is a discrete flat connection over the integer parameter lattice. The
all-orders derivative statement is formal once (52.3) and
parameter-independence of `C` are given; it is not an extrapolation from four
sampled jets.

For a finite derivation fiber, weighted inside evaluation is

\[
Z_b(\theta)=\sum_{\pi\in\operatorname{Parse}(b)}w_\theta(\pi).
\tag{52.6}
\]

Inside recursion and outside sensitivity reproduce the value, gradient, and
Hessian of the brute-force state sum through the nonagon. For positive
weights,

\[
\nabla\log Z=\mathbb E[s],
\qquad
\nabla^2\log Z=\mathbb E[H_{\log w}]
  +\operatorname{Cov}(s).
\tag{52.7}
\]

For signed weights this remains an algebraic logarithmic-derivative formula,
not a probability identity.

Outside transport is the dual `L_C^T`. It is not generally `L_C^{-1}`. For a
metric quadratic loss it reconstructs both first and second variations, while

\[
L_C^{\mathsf T}GL_C-G
\tag{52.8}
\]

may be nonzero. Flat transport and metric compatibility are separate.

## 3. Generated plots, sheaves, and topological shadows

A finite generated diffeology supplies declared rational affine plots and is
closed under constants, affine smooth reparameterization, products, and the
tested compatible locality operations. A quotient plot is admitted only with
a local lift. Six plots outside nonsurjective images are rejected.

Plot sheaves separately carry values, branches, and jets. Compatible local
sections glue uniquely in the finite covers; branch mismatch is retained as a
descent obstruction. The finite comparison adapters

\[
\widetilde C:\operatorname{Sh}(D(X))\to\operatorname{Sh}_{\rm plot}(X),
\qquad
\widetilde D:\operatorname{Sh}_{\rm plot}(X)
  \to\operatorname{Sh}(D(X))
\tag{52.9}
\]

satisfy the tested unit/counit triangles in the value sector. Two jet sheaves
with the same values have the same topological value shadow, proving that the
comparison is not an identification of sheaf theories.

The generated plots define a finite `D`-topology. Its specialization-order
nerve recovers the expected bounded homology: paths are contractible, a
polygon cycle has one first-homology generator, a figure eight has two, and a
filling kills the corresponding cycle. This is a topological search shadow,
not the smooth realization itself.

## 4. Fold descent and infinitesimal observers

For a fold `q:X→Y`, a semantic map `F:X→Z` descends precisely when it is
constant on the kernel pair:

\[
F(x)=F(x')\quad\text{whenever}\quad q(x)=q(x').
\tag{52.10}
\]

If `F=g∘q`, differentiation gives

\[
\ker J_q\subseteq\ker J_F.
\tag{52.11}
\]

The converse is false without global hypotheses. The exact control
`q(x,y)=x`, `F(x,y)=x+y^2` satisfies the tangent condition at the origin but
is not constant on a fiber. Tangent data is a necessary local observer, not a
replacement for kernel-pair descent.

For a surjective linear fold with source metric `G`, the induced quotient
metric and orthogonal right inverse are

\[
Q=(qG^{-1}q^{\mathsf T})^{-1},
\qquad
S=G^{-1}q^{\mathsf T}Q.
\tag{52.12}
\]

They satisfy

\[
q\,\operatorname{grad}_G(g\circ q)
=\operatorname{grad}_Q g.
\tag{52.13}
\]

Using an arbitrary target metric leaves the exact residual

\[
\bigl(qG^{-1}q^{\mathsf T}-H^{-1}\bigr)dg.
\tag{52.14}
\]

Changing the right inverse by a vertical section leaves positive kernel
energy, agreeing with Theory 51's metric fold law.

## 5. Second jets, Hessians, and connections

Second jets compose without auxiliary geometry:

\[
H_{g\circ f}
=J_f^{\mathsf T}H_gJ_f
\sum_a(\partial_ag)H_{f_a}.
\tag{52.15}
\]

All 96 multivariate panels require the second term. For a nonlinear fold this
is precisely the residual hidden by the naive tensorial formula.

A raw coordinate Hessian is not intrinsic away from critical points. In one
dimension, under `y=φ(x)`, the connection coefficient

\[
\Gamma_x=\frac{\phi''}{\phi'}
\]

repairs the transformation:

\[
(f\circ\phi)''-\Gamma_x(f\circ\phi)'
=f''(\phi)(\phi')^2.
\tag{52.16}
\]

At a critical point the correction vanishes and the ordinary Hessian becomes
tensorial. Thus the intrinsic unadorned object is the second jet; a Hessian
requires a connection or a critical-point restriction.

## 6. Intrinsic rank loss and ramification

For an equidimensional map, the Jacobian determinant is a section of

\[
\det(TY)\otimes\det(TX)^\vee.
\tag{52.17}
\]

Under independent frame changes it scales by the two determinant factors,
while its zero locus is unchanged. A ramification divisor requires a nonzero,
nonunit section together with the appropriate regularity and codimension-one
gate. The identically zero determinant and a unit determinant are not
divisors of the advertised kind.

For unequal dimensions, the intrinsic rank-loss object is the ideal of
maximal minors. The Morse function `x²+y²` has critical ideal `(x,y)` of
codimension two despite a nondegenerate Hessian. Conversely, `x²+y²` is a
height-one polynomial divisor although its real zero set is a point. Neither
Morse nondegeneracy nor real-locus dimension replaces the algebraic gate.

For the pure root cover `z↦z^d`,

\[
\operatorname{ord}_0(dp)=d-1,
\qquad
\operatorname{ord}_0\operatorname{Disc}(t^d-x)=d-1.
\tag{52.18}
\]

This links the factorization/discriminant and branch-cover observers, but does
not identify them with monodromy.

## 7. Associahedral connections and holonomy

Let each edge of an ambiguity link carry an invertible transport `T_e`.
Potential transports

\[
T_{uv}=P_vP_u^{-1}
\]

telescope around square, pentagon, and figure-eight generators. A gauge
change gives

\[
\operatorname{Hol}(\gamma)
\longmapsto
A_{v_0}\operatorname{Hol}(\gamma)A_{v_0}^{-1}.
\tag{52.19}
\]

The conjugacy class is therefore the basepoint-independent residual.
Nineteen flat edges also preserve their transported metrics.

A one-edge defect leaves the same vertices, incidences, and endpoints but has
nonidentity holonomy and nonzero metric defect. Hence

\[
\boxed{\text{endpoint equality}\not\Rightarrow\text{flat filling}.}
\tag{52.20}
\]

A relative fold that collapses the link must either prove identity holonomy
or retain the conjugacy-class residual. `H_1` supplies independent cycle
probes but does not determine the transport on them.

The Catalan relation gives a concrete flat associahedral example:

\[
(A_x*C)*C=A_x*(C*C)=A_{x+2}.
\tag{52.21}
\]

Its outside dual remains metric-sensitive as described by (52.8).

## 8. Why the path-groupoid representation must stay typed

Over the punctured base of a root cover there are at least two distinct
representations:

\[
\rho_{\rm sheet}:\mathbb Z\to S_d,
\quad 1\mapsto(1\;2\;\cdots\;d),
\tag{52.22}
\]

and

\[
\rho_{\rm wind}:\mathbb Z\to\mathbb Z,
\quad n\mapsto n(d-1).
\tag{52.23}
\]

The first has order `d`; the second records discriminant winding. Passing
from additive residue to its ordinary exponential kills every integral
winding. Passing from a permutation to its cycle defect is also lossy: cycle
defect is not additive, and a 3-cycle with a fixed sheet and a double
transposition have equal defect two but different conjugacy classes.

An ETP filling is therefore representation-relative. The generator loop of a
root cover is nontrivial in `S_d`, while its `d`-fold loop is trivial. A
Catalan rebracketing loop is trivial in its rational linear representation.
There is no universal scalar holonomy test spanning these cases.

Object-per-dimension gains a concrete relative interpretation:

\[
\boxed{
\text{rank 0: fibers/objects},\quad
\text{rank 1: transports},\quad
\text{rank 2: path relations, flatness witnesses, or curvature residuals}.}
\tag{52.24}
\]

This supplements, rather than replaces, the relative/Koszul double complex of
Theory 51.

## 9. The observer lattice and its collisions

The integrated chart has 25 observer nodes and 25 gated adapters spanning
thirteen lineages. It supports weighted-smooth, plot-topological,
fold-differential, rank-factorization, coherence, and analytic-branch routes.
The following shadows are provably insufficient on their own:

| common shadow | data that can still differ |
|---|---|
| value at a point | first jet |
| D-topological value sheaf | plot-jet sheaf |
| covector | metric gradient |
| second jet | connection-dependent Hessian |
| ambiguity endpoints | holonomy |
| real zero set | algebraic ideal/codimension |
| `H₁` rank | flat versus curved representation |

This motivates the **residual-complete adapter rule**: within the admitted
chart, every lossy arrow names the fiber, kernel, branch, metric defect,
connection choice, ideal, or holonomy it forgets. “Complete” qualifies the
adapter declaration, not the global ontology.

## 10. Reflective discovery

A candidate-blind fixture separated 36 opaque feature packets from a sealed
twelve-item review oracle. Topology alone was captured by high-support flat
and failed-gate decoys. Residual enrichment surfaced both intended frontier
families. The perfect fixture score is not a generalization estimate.

The sieve promoted nothing. A separate implementation reconstructed every
candidate, discovered the typed path-groupoid statement, and supplied the
permutation and metric near-misses. A standard-library clean room then pinned
45 artifacts, independently rebuilt 55 Catalan Taylor panels, twenty metric
panels, seven root covers, five homology shadows, and thirteen attacks.

\[
\boxed{\text{reflection ranks visibility; reconstruction establishes truth}.}
\tag{52.25}
\]

## 11. Consequences for the lineages

- **Poly complex:** parameterized coefficient polynomials now carry exact
  higher jets and furnish a normal-form witness for weighted identities.
- **ETP:** a higher cell is not only a boundary link; it is relative to every
  coefficient representation whose coherence it claims.
- **EML:** logarithmic branch integers and root-sheet permutations become
  explicit transport objects rather than principal-branch side conditions.
- **Fold:** relative folding now retains path transport or its residual in
  addition to kernel pairs, graph spans, and metric excess.
- **Factorization:** maximal-minor ideals and discriminants connect algebraic
  presentation loss to ramification without pretending to determine
  monodromy.
- **Object-per-dimension:** values, transports, and coherence/curvature occupy
  tested relative ranks zero through two, alongside the existing
  relative/Koszul grading.
- **Work2 topology:** `H₁` and path groupoids become active indices for typed
  local systems and higher-cell attachment tests.
- **Metrics:** gradients, Hessians, isometry defects, and holonomy now form a
  coherent but connection-dependent observer branch.
- **Associahedra:** Catalan weights and their jets provide an exact flat
  connection on the existing square/pentagon ambiguity geometry.
- **Sheaf/branch line:** plots, local lifts, gluing, and monodromy now meet at
  a finite executable interface.
- **Positive/amplituhedron line:** determinant-line and connection machinery
  is available for future residue transport, but no new amplituhedron theorem
  is claimed here.

## 12. Formal boundary

The Lean spine contains 23 theorems in nine groups, compiling under Lean
4.33.0 with warnings as errors and no proof escapes. It formalizes fibre
descent, second jets, metric formulas, determinant covariance, potential
holonomy, representation-relative filling, all-iterate jet naturality,
outside duality controls, and additive residue.

It does not formalize finite Catalan enumeration, arbitrary diffeological
spaces, analytic continuation, general monodromy classification, or global
relation-complex completeness.

## 13. Explicit frontier

1. Extend finite generated plots and sheaves to the genuine diffeological and
   topological sites, keeping unit/counit corrections explicit.
2. Determine the analytic continuation and singular parameter geometry of
   the Catalan jet connection beyond coefficient truncations.
3. Build covariant second-jet and metric transport for nonlinear quotient
   folds, including curvature and vertical residuals.
4. Relate ramification ideals, discriminant winding, inertia, and monodromy by
   a typed comparison theorem rather than a scalar collapse.
5. Upgrade representation-relative ETP filling to a 2-functor or
   local-system-enriched polygraphic theory.
6. Develop Hodge/curvature observers for the global relation chart and test
   which metric defects survive relative folding.
7. Extend object-per-dimension to differential forms, Stokes integration, and
   differential-algebraic systems on general cellular ring diagrams.
8. Connect factorization fibers and algebraic branch local systems, possibly
   through normalization, nearby cycles, or constructible sheaves.
9. Apply the new smooth transport to positive presentation fibers and genuine
   amplituhedron residue correspondences.
10. Test the homological/observer sieve on unknown corpora with preregistered
    ranking rules and independent mathematical adjudication.
11. Compare virtual typed charts with e-graphs and polyhedral compilers on
    real optimization workloads.
12. Determine whether the global relation complex is best modeled as a
    stratified/diffeological stack of typed representations rather than one
    space.

These are reopening hooks, not negative verdicts.

## 14. Evidence boundary

Theory 52 is supported by Works 758–774, seventeen frozen evidence archives,
291 passing checks, a standard-library clean-room reconstruction, thirteen
adversarial controls, and a 23-theorem Lean spine. Every enumeration and
smooth/diffeological claim is bounded exactly as stated. No historical Work
was replayed during the campaign.
